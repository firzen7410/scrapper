#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Selenium 爬蟲主程式
"""

import argparse
import sys
from core.browser_manager import BrowserManager
from scrapers.example_scraper import ExampleScraper
from utils.logger import setup_logger

logger = setup_logger(__name__)

def main():
    """主程式"""
    parser = argparse.ArgumentParser(description='Selenium 爬蟲程式')
    parser.add_argument('--query', '-q', default='Python Selenium', 
                       help='搜尋關鍵字 (預設: Python Selenium)')
    parser.add_argument('--pages', '-p', type=int, default=1,
                       help='爬取頁數 (預設: 1)')
    parser.add_argument('--browser', '-b', default='chrome',
                       choices=['chrome', 'firefox', 'edge'],
                       help='瀏覽器類型 (預設: chrome)')
    parser.add_argument('--headless', action='store_true',
                       help='無頭模式')
    parser.add_argument('--output', '-o', default='google_results',
                       help='輸出檔案名稱 (不含副檔名)')
    
    args = parser.parse_args()
    
    try:
        logger.info("開始執行爬蟲程式")
        
        # 創建瀏覽器管理器
        browser_manager = BrowserManager()
        
        # 使用上下文管理器確保瀏覽器正確關閉
        with browser_manager as driver:
            # 創建爬蟲實例
            scraper = ExampleScraper(driver, args.query)
            
            # 執行爬蟲
            if args.pages == 1:
                results = scraper.scrape()
            else:
                results = scraper.scrape_multiple_pages(args.pages)
            
            # 保存結果
            if results:
                # 保存到 CSV
                csv_file = scraper.save_data_to_csv(f"{args.output}.csv")
                
                # 保存到 JSON
                json_file = scraper.save_data_to_json(f"{args.output}.json")
                
                logger.info(f"爬取完成！共爬取 {len(results)} 筆資料")
                logger.info(f"CSV 檔案: {csv_file}")
                logger.info(f"JSON 檔案: {json_file}")
            else:
                logger.warning("沒有爬取到任何資料")
        
    except KeyboardInterrupt:
        logger.info("程式被使用者中斷")
        sys.exit(0)
    except Exception as e:
        logger.error(f"程式執行失敗: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()