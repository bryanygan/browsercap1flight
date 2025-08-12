"""
Browser Manager for Firefox using Selenium
Provides methods to start, minimize, and close Firefox browser
"""

import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.common.exceptions import WebDriverException
import logging
import os

logger = logging.getLogger(__name__)


class BrowserManager:
    """Manages Firefox browser instance with Selenium"""
    
    def __init__(self):
        self.driver = None
        self.service = None
        
    def start_browser(self, geckodriver_path=None):
        """
        Starts Firefox browser with optimized settings
        
        Args:
            geckodriver_path (str, optional): Path to geckodriver executable
            
        Returns:
            webdriver.Firefox: The Firefox driver instance
        """
        try:
            # Configure Firefox options
            options = Options()
            
            # Disable notifications
            options.set_preference("dom.webnotifications.enabled", False)
            
            # Disable geolocation prompt
            options.set_preference("geo.enabled", False)
            options.set_preference("geo.provider.use_corelocation", False)
            options.set_preference("geo.prompt.testing", False)
            options.set_preference("geo.prompt.testing.allow", False)
            
            # Disable camera/microphone permissions
            options.set_preference("permissions.default.camera", 2)
            options.set_preference("permissions.default.microphone", 2)
            
            # Disable automatic updates
            options.set_preference("app.update.auto", False)
            options.set_preference("app.update.enabled", False)
            
            # Set download preferences
            options.set_preference("browser.download.folderList", 2)
            options.set_preference("browser.download.manager.showWhenStarting", False)
            options.set_preference("browser.helperApps.neverAsk.saveToDisk", "application/pdf,text/csv,application/csv")
            
            # Disable crash reporter
            options.set_preference("browser.tabs.crashReporting.sendReport", False)
            options.set_preference("browser.crashReports.unsubmittedCheck.enabled", False)
            
            # Performance optimizations
            options.set_preference("browser.cache.disk.enable", False)
            options.set_preference("browser.cache.memory.enable", True)
            options.set_preference("browser.cache.offline.enable", False)
            options.set_preference("network.http.use-cache", False)
            
            # Initialize service
            if geckodriver_path:
                self.service = Service(geckodriver_path)
            else:
                # Let Selenium find geckodriver in PATH
                self.service = Service()
            
            # Create driver instance
            self.driver = webdriver.Firefox(service=self.service, options=options)
            
            # Set implicit wait
            self.driver.implicitly_wait(10)
            
            logger.info("Firefox browser started successfully")
            return self.driver
            
        except WebDriverException as e:
            logger.error(f"Failed to start Firefox browser: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error starting browser: {str(e)}")
            raise
    
    def minimize_browser(self):
        """
        Minimizes the browser window
        Works on Windows by using the minimize command
        """
        if not self.driver:
            logger.warning("No browser instance to minimize")
            return False
            
        try:
            # Use JavaScript to minimize on Windows
            self.driver.minimize_window()
            logger.info("Browser window minimized")
            return True
            
        except Exception as e:
            logger.error(f"Failed to minimize browser: {str(e)}")
            # Fallback: Try setting window position off-screen
            try:
                self.driver.set_window_position(-2000, 0)
                logger.info("Browser moved off-screen as fallback")
                return True
            except Exception as fallback_error:
                logger.error(f"Fallback minimize also failed: {str(fallback_error)}")
                return False
    
    def close_browser(self):
        """
        Closes the browser and cleans up resources
        """
        if not self.driver:
            logger.warning("No browser instance to close")
            return
            
        try:
            # Close all windows
            self.driver.quit()
            logger.info("Browser closed successfully")
            
        except Exception as e:
            logger.error(f"Error closing browser: {str(e)}")
            # Force cleanup
            try:
                if self.driver.service.process:
                    self.driver.service.process.terminate()
                    self.driver.service.process.wait()
            except:
                pass
        finally:
            self.driver = None
            self.service = None
    
    def is_browser_running(self):
        """
        Checks if browser instance is running
        
        Returns:
            bool: True if browser is running, False otherwise
        """
        if not self.driver:
            return False
            
        try:
            # Try to get current URL to check if driver is responsive
            _ = self.driver.current_url
            return True
        except:
            return False
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - ensures browser is closed"""
        self.close_browser()


# Example usage and testing
if __name__ == "__main__":
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Test the browser manager
    print("Testing Firefox Browser Manager...")
    
    manager = BrowserManager()
    
    try:
        # Start browser
        print("Starting Firefox...")
        driver = manager.start_browser()
        
        # Navigate to a test page
        print("Navigating to example.com...")
        driver.get("https://example.com")
        time.sleep(2)
        
        # Minimize browser
        print("Minimizing browser window...")
        manager.minimize_browser()
        time.sleep(2)
        
        # Restore window to show it worked
        print("Restoring window...")
        driver.set_window_position(100, 100)
        driver.set_window_size(1024, 768)
        time.sleep(2)
        
        print("Test completed successfully!")
        
    except Exception as e:
        print(f"Test failed: {str(e)}")
        
    finally:
        # Clean up
        print("Closing browser...")
        manager.close_browser()
        
    # Test with context manager
    print("\nTesting with context manager...")
    with BrowserManager() as manager:
        driver = manager.start_browser()
        driver.get("https://www.python.org")
        time.sleep(2)
        manager.minimize_browser()
        time.sleep(1)
        print("Context manager test completed!")