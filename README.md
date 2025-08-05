# Selenium 爬蟲架構

這是一個完整的 Selenium 爬蟲架構，提供了模組化、可擴展的爬蟲開發框架。

## 專案結構

```
pttSelenium/
├── config.py                 # 配置文件
├── main.py                   # 主程式
├── requirements.txt          # 依賴套件
├── env_example.txt          # 環境變數範例
├── README.md                # 專案說明
├── core/                    # 核心模組
│   ├── __init__.py
│   └── browser_manager.py   # 瀏覽器管理器
├── scrapers/                # 爬蟲模組
│   ├── __init__.py
│   ├── base_scraper.py      # 基礎爬蟲類別
│   └── example_scraper.py   # 範例爬蟲
├── utils/                   # 工具模組
│   ├── __init__.py
│   └── logger.py            # 日誌工具
├── output/                  # 輸出目錄（自動創建）
├── logs/                    # 日誌目錄（自動創建）
└── screenshots/             # 截圖目錄（自動創建）
```

## 功能特色

- **模組化設計**: 清晰的目錄結構，易於維護和擴展
- **多瀏覽器支援**: 支援 Chrome、Firefox、Edge
- **自動化驅動管理**: 使用 webdriver-manager 自動下載和管理驅動
- **完整的日誌系統**: 詳細的日誌記錄，支援文件和控制台輸出
- **錯誤處理**: 完善的異常處理和重試機制
- **資料輸出**: 支援 CSV 和 JSON 格式輸出
- **配置管理**: 使用環境變數進行配置管理
- **代理支援**: 可選的代理設定
- **無頭模式**: 支援無頭瀏覽器模式

## 安裝與設定

### 1. 安裝依賴套件

```bash
pip install -r requirements.txt
```

### 2. 設定環境變數

複製 `env_example.txt` 為 `.env` 並根據需要修改：

```bash
cp env_example.txt .env
```

### 3. 基本使用

```bash
# 基本搜尋
python main.py --query "Python 爬蟲"

# 爬取多頁
python main.py --query "Selenium" --pages 3

# 使用無頭模式
python main.py --query "Python" --headless

# 指定瀏覽器
python main.py --query "Python" --browser firefox

# 自訂輸出檔案
python main.py --query "Python" --output my_results
```

## 開發新爬蟲

### 1. 繼承 BaseScraper

```python
from scrapers.base_scraper import BaseScraper
from selenium.webdriver.common.by import By

class MyScraper(BaseScraper):
    def __init__(self, driver):
        super().__init__(driver)
        self.base_url = "https://example.com"
    
    def scrape(self):
        # 實作爬蟲邏輯
        pass
```

### 2. 使用瀏覽器管理器

```python
from core.browser_manager import BrowserManager
from scrapers.my_scraper import MyScraper

with BrowserManager() as driver:
    scraper = MyScraper(driver)
    results = scraper.scrape()
    scraper.save_data_to_csv("results.csv")
```

## 配置選項

| 變數 | 說明 | 預設值 |
|------|------|--------|
| BROWSER_TYPE | 瀏覽器類型 | chrome |
| HEADLESS | 無頭模式 | False |
| IMPLICIT_WAIT | 隱式等待時間 | 10 |
| PAGE_LOAD_TIMEOUT | 頁面載入超時 | 30 |
| DELAY_BETWEEN_REQUESTS | 請求間延遲 | 1.0 |
| MAX_RETRIES | 最大重試次數 | 3 |
| OUTPUT_DIR | 輸出目錄 | output |
| LOG_LEVEL | 日誌等級 | INFO |

## 日誌系統

日誌文件會自動保存在 `logs/` 目錄下，格式為 `scraper_YYYYMMDD.log`。

支援的日誌等級：
- DEBUG: 詳細調試信息
- INFO: 一般信息
- WARNING: 警告信息
- ERROR: 錯誤信息

## 輸出格式

### CSV 格式
```csv
title,link,snippet,rank
Python Selenium 教學,https://example.com,Python Selenium 自動化測試...,1
```

### JSON 格式
```json
[
  {
    "title": "Python Selenium 教學",
    "link": "https://example.com",
    "snippet": "Python Selenium 自動化測試...",
    "rank": 1
  }
]
```

## 注意事項

1. **遵守網站規則**: 請遵守目標網站的 robots.txt 和使用條款
2. **適當延遲**: 設定合理的請求間延遲，避免對伺服器造成負擔
3. **錯誤處理**: 妥善處理網路錯誤和元素找不到的情況
4. **資源管理**: 確保瀏覽器驅動正確關閉，避免資源洩漏

## 故障排除

### 常見問題

1. **驅動下載失敗**: 檢查網路連接，或手動下載對應的驅動
2. **元素找不到**: 檢查選擇器是否正確，網站結構是否改變
3. **記憶體不足**: 減少並發請求數量，或使用無頭模式
4. **被網站封鎖**: 使用代理或調整請求頻率

### 調試技巧

1. 使用 `--headless=False` 查看瀏覽器操作
2. 啟用 DEBUG 日誌等級查看詳細信息
3. 使用 `take_screenshot()` 方法保存截圖
4. 檢查日誌文件了解錯誤原因

## 授權

本專案採用 MIT 授權條款。