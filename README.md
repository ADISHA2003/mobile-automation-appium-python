# Mobile Automation with Appium

Automated mobile testing framework using Appium, Python, and Pytest.

## Prerequisites

- **Python 3.x**
- **Appium Server** installed and running.
- **Android SDK** and platform tools.
- A physical Android device with **USB Debugging** enabled.

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/ADISHA2003/mobile-automation-appium-python.git
   cd mobile-automation-appium-python
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

## Running Tests

Set your device UDID as an environment variable or update `conftest.py`, then run:

```bash
pytest
```
