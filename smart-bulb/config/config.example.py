# Configuration Template
# Copy this file to config.py and update with your values

# Wiz Light Configuration
LIGHT_IP = "192.168.1.XXX"

# Monitoring Intervals (in seconds)
CHECK_INTERVAL = 1800  # 30 minutes

# AWS Budget Thresholds (percentage)
BUDGET_THRESHOLD_WARNING = 70  # Yellow light
BUDGET_THRESHOLD_CRITICAL = 90  # Red light (blinking)

# CPU Thresholds (percentage)
CPU_THRESHOLD_LOW = 30
CPU_THRESHOLD_HIGH = 70

# GPU Thresholds (percentage)
GPU_THRESHOLD_LOW = 30
GPU_THRESHOLD_HIGH = 70

# AWS Region
AWS_REGION = "us-east-1"
