# Quick Reference Card

## Installation (One-time)
```bash
git clone <repo-url> && cd smart-bulb
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp config/config.example.py config/config.py
nano config/config.py  # Update LIGHT_IP
```

## Running Monitors

### Billing Monitor
```bash
python monitors/aws_billing_monitor.py
```
- Checks every 30 minutes
- Green < 70% | Yellow 70-90% | Red (blink) ≥ 90%

### CPU Monitor
```bash
export EC2_INSTANCE_ID="i-xxxxx"
python monitors/cpu_monitor.py
```
- Updates every 15 seconds
- Smooth gradient: Green → Yellow → Red

### GPU Monitor
```bash
export GPU_INSTANCE_ID="i-xxxxx"
export GPU_IMAGE_ID="ami-xxxxx"
python monitors/gpu_monitor.py
```
- Updates every 60 seconds
- Red (idle) → Yellow → Green (busy)

## Configuration File
`config/config.py`:
```python
LIGHT_IP = "192.168.1.XXX"
AWS_REGION = "us-east-1"
CHECK_INTERVAL = 1800  # 30 minutes
BUDGET_THRESHOLD_WARNING = 70
BUDGET_THRESHOLD_CRITICAL = 90
```

## Required AWS Permissions
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "budgets:DescribeBudgets",
        "ce:GetCostAndUsage",
        "sts:GetCallerIdentity",
        "cloudwatch:GetMetricStatistics",
        "cloudwatch:GetMetricData"
      ],
      "Resource": "*"
    }
  ]
}
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Bulb not responding | Check IP, network, firewall |
| AWS permissions error | Add required IAM permissions |
| No budget found | Create budget in AWS Console |
| Module not found | Activate venv: `source venv/bin/activate` |

## Find Bulb IP
```bash
# Check router DHCP list, or:
nmap -sn 192.168.1.0/24 | grep -B 2 "Wiz"
```

## Stop Monitor
Press `Ctrl+C`

## Run as Background Service
```bash
nohup python monitors/aws_billing_monitor.py > billing.log 2>&1 &
```

## View Logs
```bash
tail -f billing.log
```

## Color Meanings

### Billing
- 🟢 Green: Safe (< 70% budget)
- 🟡 Yellow: Warning (70-90% budget)
- 🔴 Red Blinking: Critical (≥ 90% budget)

### CPU
- 🟢 Green: Low utilization
- 🟡 Yellow: Medium utilization
- 🔴 Red: High utilization

### GPU
- 🔴 Red: Idle (wasting money!)
- 🟡 Yellow: Moderate usage
- 🟢 Green: Busy (good utilization)

## Project Structure
```
smart-bulb/
├── config/config.py          # Your settings
├── monitors/
│   ├── aws_billing_monitor.py
│   ├── cpu_monitor.py
│   └── gpu_monitor.py
└── utils/light_controller.py
```

## Support
- Issues: GitHub Issues
- Docs: README.md, SETUP.md
- AWS Docs: https://docs.aws.amazon.com
