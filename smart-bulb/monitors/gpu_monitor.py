#!/usr/bin/env python3
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import boto3
import asyncio
from pywizlight import wizlight, PilotBuilder
from datetime import datetime, timedelta
from config.config import LIGHT_IP, AWS_REGION

# Set via environment variables or update here
INSTANCE_ID = os.getenv('GPU_INSTANCE_ID', 'i-xxxxxxxxxxxxxxxxx')
IMAGE_ID = os.getenv('GPU_IMAGE_ID', 'ami-xxxxxxxxxxxxxxxxx')
INSTANCE_TYPE = os.getenv('GPU_INSTANCE_TYPE', 'p5.48xlarge')
GPU_NAME = os.getenv('GPU_NAME', 'NVIDIA H100 80GB HBM3')
ARCH = os.getenv('GPU_ARCH', 'Hopper')
TOTAL_GPU_MEMORY = int(os.getenv('TOTAL_GPU_MEMORY', '652472'))
GPU_COUNT = int(os.getenv('GPU_COUNT', '8'))
CHECK_INTERVAL = 60

def get_gpu_memory_percentage():
    cloudwatch = boto3.client('cloudwatch', region_name=AWS_REGION)
    end_time = datetime.utcnow()
    start_time = end_time - timedelta(minutes=5)
    
    queries = []
    for i in range(GPU_COUNT):
        queries.append({
            'Id': f'm{i+1}',
            'MetricStat': {
                'Metric': {
                    'Namespace': 'GPU/Metrics',
                    'MetricName': 'GPU_Memory_Free',
                    'Dimensions': [
                        {'Name': 'InstanceId', 'Value': INSTANCE_ID},
                        {'Name': 'ImageId', 'Value': IMAGE_ID},
                        {'Name': 'name', 'Value': GPU_NAME},
                        {'Name': 'index', 'Value': str(i)},
                        {'Name': 'arch', 'Value': ARCH},
                        {'Name': 'InstanceType', 'Value': INSTANCE_TYPE}
                    ]
                },
                'Period': 60,
                'Stat': 'Average'
            }
        })
    
    expression = '+'.join([f'm{i+1}' for i in range(GPU_COUNT)])
    queries.append({
        'Id': 'percentage',
        'Expression': f'({expression})/{TOTAL_GPU_MEMORY}*100'
    })
    
    response = cloudwatch.get_metric_data(
        MetricDataQueries=queries,
        StartTime=start_time,
        EndTime=end_time,
        ScanBy='TimestampDescending'
    )
    
    for result in response['MetricDataResults']:
        if result['Id'] == 'percentage' and result['Values']:
            return result['Values'][0]
    return None

def calculate_color(percentage_free):
    if percentage_free >= 95:
        return (255, 0, 0)
    elif percentage_free <= 5:
        return (0, 255, 0)
    elif percentage_free > 50:
        ratio = (percentage_free - 50) / 45
        return (255, int(255 * (1 - ratio)), 0)
    else:
        ratio = (percentage_free - 5) / 45
        return (int(255 * ratio), 255, 0)

async def monitor():
    print(f"Starting GPU Monitor for instance: {INSTANCE_ID}")
    bulb = wizlight(LIGHT_IP)
    
    while True:
        try:
            percentage_free = get_gpu_memory_percentage()
            if percentage_free is None:
                percentage_free = 100.0
            
            rgb = calculate_color(percentage_free)
            await bulb.turn_on(PilotBuilder(rgb=rgb, brightness=255))
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] GPU Memory Free: {percentage_free:.2f}% | RGB{rgb}")
            
            await asyncio.sleep(CHECK_INTERVAL)
            
        except Exception as e:
            print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Error: {e}")
            await asyncio.sleep(CHECK_INTERVAL)

if __name__ == '__main__':
    asyncio.run(monitor())
