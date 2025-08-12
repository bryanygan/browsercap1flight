"""
Flight Price Monitor Configuration Settings

This module contains all configuration settings for the flight price monitoring system.
Includes URLs, file paths, timing configurations, and browser settings.
"""

import os
from pathlib import Path

# Base directory paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# =====================================
# URL CONSTANTS FOR CAPITALONE TRAVEL
# =====================================

# Capital One Travel base URLs
CAPITALONE_BASE_URL = "https://travel.capitalone.com"
CAPITALONE_FLIGHTS_URL = f"{CAPITALONE_BASE_URL}/flights"
CAPITALONE_SEARCH_URL = f"{CAPITALONE_BASE_URL}/search/flights"

# API endpoints (if available)
CAPITALONE_API_BASE = "https://api.capitalone.com/travel/v1"
CAPITALONE_API_SEARCH = f"{CAPITALONE_API_BASE}/flights/search"
CAPITALONE_API_PRICE_ALERTS = f"{CAPITALONE_API_BASE}/price-alerts"

# =====================================
# FILE PATHS CONFIGURATION
# =====================================

# Log file paths
LOG_FILE = LOGS_DIR / "flight_monitor.log"
ERROR_LOG_FILE = LOGS_DIR / "errors.log"
SCRAPER_LOG_FILE = LOGS_DIR / "scraper.log"

# Data storage paths
PRICE_HISTORY_FILE = DATA_DIR / "price_history.json"
FLIGHT_DATA_FILE = DATA_DIR / "flights.json"
USER_PREFERENCES_FILE = DATA_DIR / "user_preferences.json"
CACHE_DIR = DATA_DIR / "cache"

# Create cache directory
CACHE_DIR.mkdir(exist_ok=True)

# Database path (if using SQLite)
DATABASE_PATH = DATA_DIR / "flight_monitor.db"

# =====================================
# TIMING CONFIGURATIONS
# =====================================

# Check intervals (in seconds)
DEFAULT_CHECK_INTERVAL = 3600  # 1 hour - Default interval between price checks
MINIMUM_CHECK_INTERVAL = 1800  # 30 minutes - Minimum allowed interval
MAXIMUM_CHECK_INTERVAL = 86400  # 24 hours - Maximum allowed interval

# Retry configurations
MAX_RETRY_ATTEMPTS = 3  # Maximum number of retry attempts for failed requests
RETRY_DELAY_BASE = 5  # Base delay in seconds between retries
RETRY_DELAY_MAX = 60  # Maximum delay in seconds between retries
RETRY_BACKOFF_FACTOR = 2  # Exponential backoff factor for retries

# Request timeouts (in seconds)
REQUEST_TIMEOUT = 30  # General request timeout
PAGE_LOAD_TIMEOUT = 45  # Timeout for page loads in browser automation
ELEMENT_WAIT_TIMEOUT = 20  # Timeout for waiting for specific elements

# Rate limiting
REQUESTS_PER_MINUTE = 30  # Maximum requests per minute to avoid rate limiting
DELAY_BETWEEN_REQUESTS = 2  # Delay in seconds between consecutive requests

# =====================================
# BROWSER SETTINGS FOR FIREFOX
# =====================================

# Firefox binary path (update based on your system)
FIREFOX_BINARY_PATH = "/usr/bin/firefox"  # Linux
# FIREFOX_BINARY_PATH = "/Applications/Firefox.app/Contents/MacOS/firefox"  # macOS
# FIREFOX_BINARY_PATH = "C:\\Program Files\\Mozilla Firefox\\firefox.exe"  # Windows

# Firefox profile settings
FIREFOX_PROFILE_PATH = None  # Set to specific profile path if needed

# Firefox options
FIREFOX_OPTIONS = {
    # Performance settings
    "dom.webdriver.enabled": False,  # Hide webdriver detection
    "useAutomationExtension": False,  # Disable automation extension
    "general.useragent.override": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0",
    
    # Privacy settings
    "privacy.trackingprotection.enabled": True,
    "network.cookie.cookieBehavior": 1,  # Block third-party cookies
    
    # Content settings
    "permissions.default.image": 2,  # Block images for faster loading (1 = allow, 2 = block)
    "media.autoplay.default": 2,  # Block autoplay
    "javascript.enabled": True,  # Enable JavaScript (required for most sites)
    
    # Cache settings
    "browser.cache.disk.enable": True,
    "browser.cache.memory.enable": True,
    "browser.cache.memory.capacity": 65536,  # 64MB cache
}

# Headless mode configuration
HEADLESS_MODE = True  # Run browser in headless mode (no GUI)

# Window size for browser
BROWSER_WINDOW_SIZE = (1920, 1080)  # Width x Height

# =====================================
# ADDITIONAL SETTINGS
# =====================================

# Logging configuration
LOG_LEVEL = "INFO"  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# Data retention
PRICE_HISTORY_RETENTION_DAYS = 180  # Keep price history for 6 months
LOG_RETENTION_DAYS = 30  # Keep logs for 30 days

# Notification settings
ENABLE_NOTIFICATIONS = True
PRICE_DROP_THRESHOLD_PERCENT = 10  # Notify when price drops by 10% or more
PRICE_DROP_THRESHOLD_AMOUNT = 50  # Notify when price drops by $50 or more

# User agent strings pool (rotate to avoid detection)
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:120.0) Gecko/20100101 Firefox/120.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0",
]

# Proxy settings (optional)
USE_PROXY = False
PROXY_LIST = [
    # Add proxy URLs here if needed
    # "http://proxy1.example.com:8080",
    # "http://proxy2.example.com:8080",
]

# Debug mode
DEBUG = False  # Set to True for detailed debugging output