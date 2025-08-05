from abc import ABC, abstractmethod
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time
import pandas as pd
import os
from typing import List, Dict, Any, Optional
from config import Config
from utils.logger import setup_logger

logger = setup_logger(__name__)

class BaseScraper(ABC):
    """基礎爬蟲類別"""
    
    def __init__(self, driver: webdriver.Remote):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.IMPLICIT_WAIT)
        self.data = []
    
    @abstractmethod
    def scrape(self) -> List[Dict[str, Any]]:
        """主要爬蟲方法，需要子類別實作"""
        pass
    
    def navigate_to(self, url: str) -> bool:
        """導航到指定 URL"""
        try:
            logger.info(f"導航到: {url}")
            self.driver.get(url)
            return True
        except Exception as e:
            logger.error(f"導航失敗: {e}")
            return False
    
    def wait_for_element(self, by: By, value: str, timeout: int = None) -> Optional[webdriver.remote.webelement.WebElement]:
        """等待元素出現"""
        timeout = timeout or Config.IMPLICIT_WAIT
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return element
        except TimeoutException:
            logger.warning(f"等待元素超時: {value}")
            return None
    
    def wait_for_element_clickable(self, by: By, value: str, timeout: int = None) -> Optional[webdriver.remote.webelement.WebElement]:
        """等待元素可點擊"""
        timeout = timeout or Config.IMPLICIT_WAIT
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable((by, value))
            )
            return element
        except TimeoutException:
            logger.warning(f"等待元素可點擊超時: {value}")
            return None
    
    def find_element_safe(self, by: By, value: str) -> Optional[webdriver.remote.webelement.WebElement]:
        """安全地查找元素"""
        try:
            return self.driver.find_element(by, value)
        except NoSuchElementException:
            logger.warning(f"找不到元素: {value}")
            return None
    
    def find_elements_safe(self, by: By, value: str) -> List[webdriver.remote.webelement.WebElement]:
        """安全地查找多個元素"""
        try:
            return self.driver.find_elements(by, value)
        except NoSuchElementException:
            logger.warning(f"找不到元素: {value}")
            return []
    
    def click_element(self, element) -> bool:
        """點擊元素"""
        try:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            time.sleep(0.5)
            element.click()
            return True
        except Exception as e:
            logger.error(f"點擊元素失敗: {e}")
            return False
    
    def scroll_to_bottom(self):
        """滾動到頁面底部"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
    
    def scroll_to_element(self, element):
        """滾動到指定元素"""
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)
    
    def take_screenshot(self, filename: str = None):
        """截圖"""
        if not filename:
            filename = f"screenshot_{int(time.time())}.png"
        
        screenshot_dir = "screenshots"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)
        
        filepath = os.path.join(screenshot_dir, filename)
        self.driver.save_screenshot(filepath)
        logger.info(f"截圖已保存: {filepath}")
    
    def save_data_to_csv(self, filename: str = None) -> str:
        """保存資料到 CSV 文件"""
        if not self.data:
            logger.warning("沒有資料可保存")
            return ""
        
        if not filename:
            filename = f"scraped_data_{int(time.time())}.csv"
        
        # 創建輸出目錄
        if not os.path.exists(Config.OUTPUT_DIR):
            os.makedirs(Config.OUTPUT_DIR)
        
        filepath = os.path.join(Config.OUTPUT_DIR, filename)
        df = pd.DataFrame(self.data)
        df.to_csv(filepath, index=False, encoding='utf-8-sig')
        logger.info(f"資料已保存到: {filepath}")
        return filepath
    
    def save_data_to_json(self, filename: str = None) -> str:
        """保存資料到 JSON 文件"""
        if not self.data:
            logger.warning("沒有資料可保存")
            return ""
        
        if not filename:
            filename = f"scraped_data_{int(time.time())}.json"
        
        # 創建輸出目錄
        if not os.path.exists(Config.OUTPUT_DIR):
            os.makedirs(Config.OUTPUT_DIR)
        
        filepath = os.path.join(Config.OUTPUT_DIR, filename)
        df = pd.DataFrame(self.data)
        df.to_json(filepath, orient='records', force_ascii=False, indent=2)
        logger.info(f"資料已保存到: {filepath}")
        return filepath
    
    def add_delay(self, delay: float = None):
        """添加延遲"""
        delay = delay or Config.DELAY_BETWEEN_REQUESTS
        time.sleep(delay)
    
    def retry_operation(self, operation, max_retries: int = None):
        """重試操作"""
        max_retries = max_retries or Config.MAX_RETRIES
        
        for attempt in range(max_retries):
            try:
                return operation()
            except Exception as e:
                logger.warning(f"操作失敗 (嘗試 {attempt + 1}/{max_retries}): {e}")
                if attempt < max_retries - 1:
                    time.sleep(2 ** attempt)  # 指數退避
                else:
                    logger.error(f"操作最終失敗: {e}")
                    raise 