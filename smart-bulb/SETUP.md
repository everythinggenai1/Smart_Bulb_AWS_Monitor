# Setup Guide

## Quick Start

### 1. Initial Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd smart-bulb

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration

```bash
# Copy example config
cp config/config.example.py config/config.py

# Edit with your values
nano config/config.py
```

Update the following in `config/config.py`:
- `LIGHT_IP`: Your Wiz bulb IP address (find it in your router or Wiz app)
- `AWS_REGION`: Your primary AWS region
- Adjust thresholds as needed

### 3. AWS Credentials

Ensure AWS CLI is configured:
```bash
aws configure
```

Or use environment variables:
```bash
export AWS_ACCESS_KEY_ID="your-key"
export AWS_SECRET_ACCESS_KEY="your-secret"
export AWS_DEFAULT_REGION="us-east-1"
```

### 4. Find Your Wiz Bulb IP

```bash
# Option 1: Check your router's DHCP client list
# Option 2: Use the Wiz app (Settings > Device Info)
# Option 3: Network scan
nmap -sn 192.168.1.0/24 | grep -B 2 "Wiz"
```

## Running Monitors

### Billing Monitor

```bash
python monitors/aws_billing_monitor.py
```

This will:
- Check your AWS budget every 30 minutes
- Change bulb color based on budget usage
- Blink red if over 90% of budget

### CPU Monitor

```bash
export EC2_INSTANCE_ID="i-0123456789abcdef0"
python monitors/cpu_monitor.py
```

This will:
- Monitor EC2 CPU utilization every 15 seconds
- Smooth color transitions from green to red
- Pulse brightness when CPU > 80%

### GPU Monitor

```bash
export GPU_INSTANCE_ID="i-0123456789abcdef0"
export GPU_IMAGE_ID="ami-0123456789abcdef0"
export GPU_INSTANCE_TYPE="p5.48xlarge"
export GPU_NAME="NVIDIA H100 80GB HBM3"
export GPU_ARCH="Hopper"
export TOTAL_GPU_MEMORY="652472"
export GPU_COUNT="8"

python monitors/gpu_monitor.py
```

## Running as a Service (Linux)

Create a systemd service file:

```bash
sudo nano /etc/systemd/system/smart-bulb-billing.service
```

Add:
```ini
[Unit]
Description=Smart Bulb AWS Billing Monitor
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/home/your-username/smart-bulb
Environment="PATH=/home/your-username/smart-bulb/venv/bin"
ExecStart=/home/your-username/smart-bulb/venv/bin/python monitors/aws_billing_monitor.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl daemon-reload
sudo systemctl enable smart-bulb-billing
sudo systemctl start smart-bulb-billing
sudo systemctl status smart-bulb-billing
```

## Troubleshooting

### Bulb Not Responding
- Verify bulb IP address
- Ensure bulb and computer are on same network
- Check firewall settings
- Try pinging the bulb: `ping 192.168.1.XXX`

### AWS Permissions Error
Ensure your IAM user/role has these permissions:
- `budgets:DescribeBudgets`
- `ce:GetCostAndUsage`
- `sts:GetCallerIdentity`
- `cloudwatch:GetMetricStatistics`
- `cloudwatch:GetMetricData`

### No Budget Found
Create a budget in AWS Console:
1. Go to AWS Billing Console
2. Navigate to Budgets
3. Create a monthly cost budget

## Security Best Practices

1. Never commit `config/config.py` to Git
2. Use IAM roles when running on EC2
3. Use least-privilege IAM policies
4. Rotate AWS credentials regularly
5. Enable MFA on AWS account
6. Review CloudWatch logs for unusual activity
