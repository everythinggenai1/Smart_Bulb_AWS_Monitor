#!/usr/bin/env python3
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import boto3
import asyncio
from datetime import datetime, timedelta, UTC
from pywizlight import wizlight, PilotBuilder
from config.config import LIGHT_IP, AWS_REGION

# Set your EC2 instance ID here or pass as environment variable
EC2_INSTANCE_ID = os.getenv('EC2_INSTANCE_ID', 'i-xxxxxxxxxxxxxxxxx')

async def monitor():
    cloudwatch = boto3.client('cloudwatch', region_name=AWS_REGION)
    bulb = wizlight(LIGHT_IP)
    
    print(f"Starting CPU Monitor for instance: {EC2_INSTANCE_ID}")
    
    while True:
        try:
            response = cloudwatch.get_metric_statistics(
                Namespace='AWS/EC2',
                MetricName='CPUUtilization',
                Dimensions=[{'Name': 'InstanceId', 'Value': EC2_INSTANCE_ID}],
                StartTime=datetime.now(UTC) - timedelta(minutes=2),
                EndTime=datetime.now(UTC),
                Period=60,
                Statistics=['Maximum']
            )
            
            cpu = response['Datapoints'][-1]['Maximum'] if response['Datapoints'] else 0
            cpu_normalized = min(100, max(0, cpu)) / 100.0
            hue = 120 * (1 - cpu_normalized)
            
            h = hue / 60.0
            c = 255
            x = int(c * (1 - abs((h % 2) - 1)))
            
            if 0 <= h < 1:
                r, g, b = c, 0, 0
            elif 1 <= h < 2:
                r, g, b = int(x), c, 0
            else:
                r, g, b = 0, c, 0
            
            await bulb.turn_on(PilotBuilder(rgb=(r, g, b), brightness=255))
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] CPU: {cpu:.2f}% | RGB({r}, {g}, {b})")
            
        except Exception as e:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Error: {e}")
        
        await asyncio.sleep(15)

if __name__ == "__main__":
    asyncio.run(monitor())
