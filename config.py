import os
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

class Config:
    """爬蟲配置文件"""
    
    # 瀏覽器設定
    BROWSER_TYPE = os.getenv('BROWSER_TYPE', 'chrome')  # chrome, firefox, edge
    HEADLESS = os.getenv('HEADLESS', 'False').lower() == 'true'
    IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', 10))
    PAGE_LOAD_TIMEOUT = int(os.getenv('PAGE_LOAD_TIMEOUT', 30))
    
    # 爬蟲設定
    DELAY_BETWEEN_REQUESTS = float(os.getenv('DELAY_BETWEEN_REQUESTS', 1.0))
    MAX_RETRIES = int(os.getenv('MAX_RETRIES', 3))
    USER_AGENT = os.getenv('USER_AGENT', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
    
    # 輸出設定
    OUTPUT_DIR = os.getenv('OUTPUT_DIR', 'output')
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # 代理設定（可選）
    PROXY = os.getenv('PROXY', None)
    
    # 目標網站設定
    BASE_URL = os.getenv('BASE_URL', 'https://example.com')
    
    # 資料庫設定（可選）
    DATABASE_URL = os.getenv('DATABASE_URL', None) 