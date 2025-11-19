# Smart Bulb AWS Monitor 

Visual monitoring system that uses a Wiz smart bulb to display real-time AWS metrics including billing, CPU utilization, and GPU utilization.

## Features

- **AWS Billing Monitor**: Changes bulb color based on budget usage
  - Green: < 70% of budget
  - Yellow: 70-90% of budget
  - Red (Blinking): ≥ 90% of budget
  
- **CPU Monitor**: Smooth color transitions based on EC2 CPU utilization
  - Green to Yellow to Red gradient
  
- **GPU Monitor**: Color indication based on GPU memory usage
  - Red: Idle (>95% free)
  - Yellow: Moderate usage
  - Green: Busy (<5% free)

## Prerequisites

- Python 3.7+
- Wiz smart bulb on the same network
- AWS account with appropriate permissions
- AWS CLI configured with credentials

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd smart-bulb
```

2. Create virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install boto3 pywizlight
```

4. Configure settings:
```bash
cp config/config.example.py config/config.py
# Edit config/config.py with your values
```

## Configuration

Edit `config/config.py`:

```python
LIGHT_IP = "192.168.1.XXX"  # Your Wiz bulb IP address
AWS_REGION = "us-east-1"     # Your AWS region
```

For CPU and GPU monitors, set environment variables:
```bash
export EC2_INSTANCE_ID="i-xxxxxxxxxxxxxxxxx"
export GPU_INSTANCE_ID="i-xxxxxxxxxxxxxxxxx"
export GPU_IMAGE_ID="ami-xxxxxxxxxxxxxxxxx"
```

## Usage

### AWS Billing Monitor
```bash
python monitors/aws_billing_monitor.py
```

### CPU Monitor
```bash
export EC2_INSTANCE_ID="i-xxxxxxxxxxxxxxxxx"
python monitors/cpu_monitor.py
```

### GPU Monitor
```bash
export GPU_INSTANCE_ID="i-xxxxxxxxxxxxxxxxx"
export GPU_IMAGE_ID="ami-xxxxxxxxxxxxxxxxx"
python monitors/gpu_monitor.py
```

## AWS Permissions Required

### For Billing Monitor:
- `budgets:DescribeBudgets`
- `ce:GetCostAndUsage`
- `sts:GetCallerIdentity`

### For CPU Monitor:
- `cloudwatch:GetMetricStatistics`

### For GPU Monitor:
- `cloudwatch:GetMetricData`

## Project Structure

```
smart-bulb/
├── config/
│   ├── config.py              # Your configuration (gitignored)
│   └── config.example.py      # Configuration template
├── monitors/
│   ├── aws_billing_monitor.py # AWS billing monitor
│   ├── cpu_monitor.py         # EC2 CPU monitor
│   └── gpu_monitor.py         # GPU memory monitor
├── utils/
│   └── light_controller.py    # Light control utilities
├── .gitignore
├── README.md
└── requirements.txt
```

## Security Notes

- Never commit `config/config.py` with actual values
- Use AWS IAM roles when possible instead of access keys
- Store sensitive data in environment variables
- Review `.gitignore` before pushing to GitHub

## Contributing

Feel free to open issues or submit pull requests!

## License

MIT License
