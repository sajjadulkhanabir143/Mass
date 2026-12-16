import time
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Proxy List (Example format: ip:port:user:pass)
PROXY_LIST = [
    "192.168.1.1:8080:user:pass",
    "10.0.0.1:9090:user:pass",
    # ... Add your residential proxy list here
]

class FBReporter:
    def __init__(self):
        self.proxy_index = 0
        self.driver = None

    def get_proxy(self):
        """Rotate through proxies"""
        if not PROXY_LIST:
            return None
        proxy = PROXY_LIST[self.proxy_index % len(PROXY_LIST)]
        self.proxy_index += 1
        return proxy

    def setup_driver(self, proxy_url):
        options = webdriver.ChromeOptions()
        if proxy_url:
            options.add_argument(f'--proxy-server={proxy_url}')
        
        # Human-like settings
        options.add_argument("--disable-blink-features=Automation")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        self.driver.get("https://www.facebook.com")
        
        # Login manually once or automate login here
        print("Login manually in the opened window...")
        input("Press Enter after logged in...")

    def report_profile(self, target_url):
        try:
            self.driver.get(target_url)
            
            # Wait for page load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "mount_0_0"))
            )
            
            # Click Report Button (Selector might vary based on FB update)
            # Usually it's under the '...' menu on the cover photo
            report_btn = self.driver.find_element(By.CSS_SELECTOR, 'button[aria-label="Report"]')
            report_btn.click()
            
            time.sleep(random.uniform(2, 5)) # Random delay for human feel
            
            # Select "Pretend to be me" -> This is the most effective category
            pretend_option = self.driver.find_element(By.XPATH, "//div[contains(text(), 'Pretend to be me')]")
            pretend_option.click()
            
            time.sleep(random.uniform(1, 3))
            
            # Submit
            submit_btn = self.driver.find_element(By.XPATH, "//button[contains(@class, 'submit')]")
            submit_btn.click()
            
            print(f"Report Submitted via Proxy {self.proxy_index}")
            
        except Exception as e:
            print(f"Error: {e}")
        finally:
            # Rotate proxy next time
            pass

# Usage
bot = FBReporter()
# bot.setup_driver(proxy_url="123.45.67.89:1234") 
# bot.report_profile("https://facebook.com/target_username")
