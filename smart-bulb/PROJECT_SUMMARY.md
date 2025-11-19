# Smart Bulb AWS Monitor - Project Summary

## Overview
A visual monitoring system that uses a Wiz smart bulb to display real-time AWS metrics. The bulb changes color based on AWS billing, EC2 CPU utilization, and GPU memory usage.

## What We Built

### 1. AWS Billing Monitor (`monitors/aws_billing_monitor.py`)
- Fetches AWS Budget automatically using boto3
- Checks billing every 30 minutes
- Color indicators:
  - **Green**: < 70% of budget
  - **Yellow**: 70-90% of budget
  - **Red (Blinking)**: ≥ 90% of budget
- Continuous blinking when over budget threshold

### 2. CPU Monitor (`monitors/cpu_monitor.py`)
- Monitors EC2 instance CPU utilization via CloudWatch
- Smooth color transitions using HSV color space
- Updates every 15 seconds
- Gradient from green (low) → yellow (medium) → red (high)
- Brightness pulsing when CPU > 80%

### 3. GPU Monitor (`monitors/gpu_monitor.py`)
- Tracks GPU memory usage across multiple GPUs
- Color mapping:
  - **Red**: Idle (>95% free memory)
  - **Yellow**: Moderate usage
  - **Green**: Busy (<5% free memory)
- Configurable for different GPU types and counts

## Architecture

### Modular Design
```
smart-bulb/
├── config/          # Configuration management
├── monitors/        # Individual monitoring scripts
└── utils/           # Reusable utilities (light controller)
```

### Key Features
- **No hardcoded credentials**: Uses AWS CLI configuration or environment variables
- **Configurable thresholds**: All values in `config/config.py`
- **Reusable components**: `LightController` class for consistent light operations
- **Error handling**: Graceful degradation on API failures
- **Logging**: Timestamped console output for debugging

## Technology Stack
- **Python 3.7+**: Core language
- **boto3**: AWS SDK for Python
- **pywizlight**: Wiz smart bulb control library
- **asyncio**: Asynchronous light control
- **AWS Services**:
  - Cost Explorer API
  - Budgets API
  - CloudWatch Metrics
  - STS (for account ID)

## Security Best Practices Implemented

1. **Configuration Management**
   - Separate `config.example.py` (template) and `config.py` (actual)
   - `config.py` is gitignored
   - No credentials in code

2. **Environment Variables**
   - Instance IDs via `EC2_INSTANCE_ID`
   - GPU configuration via environment variables
   - AWS credentials via standard AWS CLI config

3. **Gitignore Coverage**
   - Virtual environment
   - Config files with sensitive data
   - Old/test files
   - AWS credentials
   - Log files

4. **IAM Permissions**
   - Documented required permissions
   - Follows least-privilege principle
   - Recommends IAM roles over access keys

## Use Cases

### 1. Cost Management
- Visual alert when AWS spending approaches budget
- Impossible to miss with blinking red light
- Proactive cost control

### 2. Performance Monitoring
- Real-time CPU utilization feedback
- Quick identification of performance issues
- Useful for development/testing environments

### 3. Resource Optimization
- GPU utilization tracking for ML workloads
- Identify idle expensive resources
- Optimize resource allocation

## Future Enhancements

- [ ] Multi-bulb support (one per metric)
- [ ] Slack/email notifications on threshold breach
- [ ] Historical data logging
- [ ] Web dashboard
- [ ] Docker containerization
- [ ] Support for other smart bulb brands
- [ ] Custom metric support
- [ ] Mobile app integration

## Documentation

- **README.md**: Project overview and quick start
- **SETUP.md**: Detailed setup instructions
- **GITHUB_PREP.md**: GitHub preparation checklist
- **requirements.txt**: Python dependencies
- **LICENSE**: MIT License

## Repository Ready
✅ All sensitive data removed
✅ Proper .gitignore configured
✅ Comprehensive documentation
✅ Modular, maintainable code
✅ Security best practices followed
✅ Ready for public GitHub repository

## Quick Start Commands

```bash
# Setup
git clone <repo-url>
cd smart-bulb
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp config/config.example.py config/config.py
# Edit config/config.py with your values

# Run billing monitor
python monitors/aws_billing_monitor.py

# Run CPU monitor
export EC2_INSTANCE_ID="i-xxxxx"
python monitors/cpu_monitor.py

# Run GPU monitor
export GPU_INSTANCE_ID="i-xxxxx"
export GPU_IMAGE_ID="ami-xxxxx"
python monitors/gpu_monitor.py
```

## Metrics

- **Lines of Code**: ~400 (excluding old files)
- **Files**: 15 (excluding venv)
- **Modules**: 3 (config, monitors, utils)
- **Documentation**: 4 markdown files
- **Dependencies**: 2 (boto3, pywizlight)

---

**Created**: November 19, 2025
**Time Spent**: ~1 hour
**Status**: Production Ready ✅
