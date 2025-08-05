from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from fake_useragent import UserAgent
import time
from config import Config
from utils.logger import setup_logger

logger = setup_logger(__name__)

class BrowserManager:
    """瀏覽器管理器"""
    
    def __init__(self):
        self.driver = None
        self.ua = UserAgent()
    
    def create_driver(self, browser_type: str = None) -> webdriver.Remote:
        """創建 WebDriver 實例"""
        browser_type = browser_type or Config.BROWSER_TYPE
        
        try:
            if browser_type.lower() == 'chrome':
                return self._create_chrome_driver()
            elif browser_type.lower() == 'firefox':
                return self._create_firefox_driver()
            elif browser_type.lower() == 'edge':
                return self._create_edge_driver()
            else:
                logger.warning(f"不支援的瀏覽器類型: {browser_type}，使用 Chrome")
                return self._create_chrome_driver()
        except Exception as e:
            logger.error(f"創建瀏覽器驅動失敗: {e}")
            raise
    
    def _create_chrome_driver(self) -> webdriver.Chrome:
        """創建 Chrome 驅動"""
        options = ChromeOptions()
        
        # 基本設定
        if Config.HEADLESS:
            options.add_argument('--headless')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        
        # 用戶代理
        user_agent = Config.USER_AGENT or self.ua.random
        options.add_argument(f'--user-agent={user_agent}')
        
        # 代理設定
        if Config.PROXY:
            options.add_argument(f'--proxy-server={Config.PROXY}')
        
        # 其他設定
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        # 執行腳本來隱藏 webdriver
        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        return driver
    
    def _create_firefox_driver(self) -> webdriver.Firefox:
        """創建 Firefox 驅動"""
        options = FirefoxOptions()
        
        if Config.HEADLESS:
            options.add_argument('--headless')
        
        # 用戶代理
        user_agent = Config.USER_AGENT or self.ua.random
        options.set_preference("general.useragent.override", user_agent)
        
        # 代理設定
        if Config.PROXY:
            proxy_host, proxy_port = Config.PROXY.split(':')
            options.set_preference("network.proxy.type", 1)
            options.set_preference("network.proxy.http", proxy_host)
            options.set_preference("network.proxy.http_port", int(proxy_port))
            options.set_preference("network.proxy.ssl", proxy_host)
            options.set_preference("network.proxy.ssl_port", int(proxy_port))
        
        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service, options=options)
    
    def _create_edge_driver(self) -> webdriver.Edge:
        """創建 Edge 驅動"""
        options = EdgeOptions()
        
        if Config.HEADLESS:
            options.add_argument('--headless')
        
        # 用戶代理
        user_agent = Config.USER_AGENT or self.ua.random
        options.add_argument(f'--user-agent={user_agent}')
        
        # 代理設定
        if Config.PROXY:
            options.add_argument(f'--proxy-server={Config.PROXY}')
        
        service = EdgeService(EdgeChromiumDriverManager().install())
        return webdriver.Edge(service=service, options=options)
    
    def setup_driver(self, browser_type: str = None) -> webdriver.Remote:
        """設置並配置 WebDriver"""
        self.driver = self.create_driver(browser_type)
        
        # 設置等待時間
        self.driver.implicitly_wait(Config.IMPLICIT_WAIT)
        self.driver.set_page_load_timeout(Config.PAGE_LOAD_TIMEOUT)
        
        logger.info(f"瀏覽器驅動已創建: {browser_type or Config.BROWSER_TYPE}")
        return self.driver
    
    def close_driver(self):
        """關閉瀏覽器驅動"""
        if self.driver:
            self.driver.quit()
            logger.info("瀏覽器驅動已關閉")
    
    def __enter__(self):
        """上下文管理器入口"""
        return self.setup_driver()
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器出口"""
        self.close_driver() 