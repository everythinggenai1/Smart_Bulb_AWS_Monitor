#!/usr/bin/env python3
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import boto3
import asyncio
import calendar
from datetime import datetime, timedelta
import time
from config.config import *
from utils.light_controller import LightController

def get_budget():
    client = boto3.client('budgets', region_name=AWS_REGION)
    account_id = boto3.client('sts').get_caller_identity()['Account']
    budgets = client.describe_budgets(AccountId=account_id)
    return float(budgets['Budgets'][0]['BudgetLimit']['Amount'])

def get_current_bill():
    today = datetime.now()
    month_start = today.replace(day=1)
    last_day = calendar.monthrange(today.year, today.month)[1]
    month_end = today.replace(day=last_day) + timedelta(days=1)
    
    client = boto3.client('ce', region_name=AWS_REGION)
    response = client.get_cost_and_usage(
        TimePeriod={'Start': month_start.strftime('%Y-%m-%d'), 'End': month_end.strftime('%Y-%m-%d')},
        Granularity='MONTHLY',
        Metrics=['BlendedCost']
    )
    return float(response['ResultsByTime'][0]['Total']['BlendedCost']['Amount'])

async def monitor():
    print("Starting AWS Billing Monitor - checking every 30 minutes")
    light = LightController(LIGHT_IP)
    over_budget = False
    
    while True:
        try:
            budget = get_budget()
            bill = get_current_bill()
            percent = (bill / budget) * 100
            
            if percent >= BUDGET_THRESHOLD_CRITICAL:
                if not over_budget:
                    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Bill: ${bill:.2f} | Budget: ${budget:.2f} | {percent:.1f}% | RED (BLINKING)")
                    over_budget = True
                await light.blink_red(CHECK_INTERVAL)
            else:
                over_budget = False
                if percent < BUDGET_THRESHOLD_WARNING:
                    await light.set_green()
                    color = "GREEN"
                else:
                    await light.set_yellow()
                    color = "YELLOW"
                
                print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Bill: ${bill:.2f} | Budget: ${budget:.2f} | {percent:.1f}% | {color}")
                await asyncio.sleep(CHECK_INTERVAL)
                
        except Exception as e:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Error: {e}")
            print("Check if bulb is powered on and IP address is correct")
            await asyncio.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    asyncio.run(monitor())
