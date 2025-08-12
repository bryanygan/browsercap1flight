# Flight Price Monitor - Windows Setup Guide

This guide provides step-by-step instructions for setting up the Flight Price Monitor on Windows, including Firefox and geckodriver installation.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Python Installation](#python-installation)
3. [Firefox Installation](#firefox-installation)
4. [Geckodriver Installation](#geckodriver-installation)
5. [Project Setup](#project-setup)
6. [Configuration](#configuration)
7. [Testing the Setup](#testing-the-setup)
8. [Troubleshooting](#troubleshooting)

## Prerequisites

- Windows 10 or later
- Administrator access (for installations)
- Internet connection
- At least 2GB of free disk space

## Python Installation

1. **Download Python**
   - Visit [python.org](https://www.python.org/downloads/)
   - Download Python 3.10 or later (3.11 recommended)
   - Choose the Windows installer (64-bit)

2. **Install Python**
   - Run the installer
   - ✅ **IMPORTANT**: Check "Add Python to PATH"
   - Click "Install Now"
   - Verify installation:
     ```cmd
     python --version
     pip --version
     ```

## Firefox Installation

1. **Download Firefox**
   - Visit [mozilla.org](https://www.mozilla.org/en-US/firefox/new/)
   - Download the Windows installer

2. **Install Firefox**
   - Run the Firefox installer
   - Use default installation path: `C:\Program Files\Mozilla Firefox\`
   - Complete the installation

3. **Verify Installation Path**
   ```cmd
   dir "C:\Program Files\Mozilla Firefox\firefox.exe"
   ```

## Geckodriver Installation

Geckodriver is required for Selenium to control Firefox.

### Method 1: Manual Installation (Recommended)

1. **Download Geckodriver**
   - Visit [GitHub Releases](https://github.com/mozilla/geckodriver/releases)
   - Download the latest `geckodriver-vX.XX.X-win64.zip`
   - Current stable version: v0.34.0

2. **Extract Geckodriver**
   - Create directory: `C:\WebDrivers\`
   - Extract `geckodriver.exe` to `C:\WebDrivers\`

3. **Add to System PATH**
   - Open System Properties:
     - Press `Win + X`, select "System"
     - Click "Advanced system settings"
     - Click "Environment Variables"
   
   - Edit PATH variable:
     - Under "System variables", find and select "Path"
     - Click "Edit"
     - Click "New"
     - Add: `C:\WebDrivers`
     - Click "OK" on all windows

4. **Verify Installation**
   - Open a new Command Prompt
   - Run:
     ```cmd
     geckodriver --version
     ```

### Method 2: Using Python Package

Alternatively, install geckodriver via pip:
```cmd
pip install webdriver-manager
```

This method automatically downloads and manages geckodriver.

## Project Setup

1. **Clone or Download the Project**
   ```cmd
   cd C:\Users\%USERNAME%\Documents
   git clone <repository-url> flight-monitor
   cd flight-monitor
   ```

2. **Create Virtual Environment**
   ```cmd
   python -m venv venv
   ```

3. **Activate Virtual Environment**
   ```cmd
   # Command Prompt
   venv\Scripts\activate

   # PowerShell
   venv\Scripts\Activate.ps1
   ```

   If you get an execution policy error in PowerShell:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

4. **Install Dependencies**
   ```cmd
   pip install -r requirements.txt
   ```

## Configuration

1. **Create Environment File**
   ```cmd
   copy .env.example .env
   ```

2. **Edit Configuration**
   - Open `.env` in a text editor
   - Update credentials and settings as needed
   - Save the file

3. **Verify Firefox Path**
   - Open `config\settings.py`
   - Confirm Firefox path:
     ```python
     FIREFOX_BINARY_PATH = "C:\\Program Files\\Mozilla Firefox\\firefox.exe"
     ```

## Testing the Setup

1. **Create Test Script**
   Create `test_setup.py` in the project root:
   ```python
   from selenium import webdriver
   from selenium.webdriver.firefox.service import Service
   from selenium.webdriver.firefox.options import Options
   import sys
   import os

   def test_firefox_selenium():
       print("Testing Firefox and Selenium setup...")
       
       try:
           # Configure Firefox options
           options = Options()
           options.add_argument("--headless")  # Run in background
           
           # Set Firefox binary location
           options.binary_location = "C:\\Program Files\\Mozilla Firefox\\firefox.exe"
           
           # Create WebDriver
           print("Creating Firefox WebDriver...")
           driver = webdriver.Firefox(options=options)
           
           # Test navigation
           print("Navigating to test page...")
           driver.get("https://www.example.com")
           
           # Check page title
           title = driver.title
           print(f"Page title: {title}")
           
           # Clean up
           driver.quit()
           
           print("✅ Success! Firefox and Selenium are working correctly.")
           return True
           
       except Exception as e:
           print(f"❌ Error: {e}")
           print("\nTroubleshooting tips:")
           print("1. Ensure Firefox is installed")
           print("2. Verify geckodriver is in PATH")
           print("3. Check Firefox binary path in settings")
           return False

   if __name__ == "__main__":
       test_firefox_selenium()
   ```

2. **Run Test**
   ```cmd
   python test_setup.py
   ```

## Troubleshooting

### Common Issues and Solutions

#### 1. "geckodriver not found" Error
```
Solution:
- Verify geckodriver is in C:\WebDrivers\
- Ensure C:\WebDrivers\ is in system PATH
- Restart Command Prompt after PATH changes
- Try absolute path in code:
  Service(executable_path=r"C:\WebDrivers\geckodriver.exe")
```

#### 2. Firefox Binary Not Found
```
Solution:
- Verify Firefox installation path
- Update FIREFOX_BINARY_PATH in settings.py
- Use forward slashes or raw strings:
  r"C:\Program Files\Mozilla Firefox\firefox.exe"
```

#### 3. Permission Denied Errors
```
Solution:
- Run Command Prompt as Administrator
- Check Windows Defender/Antivirus settings
- Ensure write permissions for logs/ and data/ directories
```

#### 4. SSL Certificate Errors
```
Solution:
- Update pip: python -m pip install --upgrade pip
- Install certificates: pip install --upgrade certifi
- Use trusted sources for downloads
```

#### 5. WebDriver Session Not Created
```
Solution:
- Update Firefox to latest version
- Download matching geckodriver version
- Check compatibility matrix:
  https://firefox-source-docs.mozilla.org/testing/geckodriver/Support.html
```

### Checking Versions

Run this command to check all versions:
```cmd
python -c "import sys, selenium; print(f'Python: {sys.version}\nSelenium: {selenium.__version__}')"
firefox --version
geckodriver --version
```

### Environment Variables

Ensure these are set correctly:
```cmd
echo %PATH%
echo %PYTHONPATH%
```

### Firewall and Antivirus

1. **Windows Defender**
   - Add exclusions for:
     - Python executable
     - Project directory
     - Geckodriver.exe

2. **Windows Firewall**
   - Allow Firefox through firewall
   - Allow Python through firewall

### Logs and Debugging

Enable debug logging by setting in `.env`:
```
DEBUG=True
```

Check logs in:
- `logs/flight_monitor.log`
- `logs/errors.log`
- `logs/scraper.log`

## Next Steps

1. Configure your flight search parameters
2. Set up email/notification settings
3. Run the monitor: `python main.py`
4. Check the documentation for advanced features

## Support

For issues specific to this project:
- Check existing issues on GitHub
- Create a new issue with:
  - Windows version
  - Python version
  - Error messages
  - Steps to reproduce

For Selenium/Firefox issues:
- [Selenium Documentation](https://selenium-python.readthedocs.io/)
- [Geckodriver Issues](https://github.com/mozilla/geckodriver/issues)
- [Firefox Support](https://support.mozilla.org/)