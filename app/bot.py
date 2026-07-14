import os
import time
import schedule
import argparse
from datetime import datetime

from scraper.playwright_scraper import YahooAuctionScraper
from processor.translator import DataProcessor
from processor.analyzer import ProfitAnalyzer
from notifier.discord_notifier import DiscordNotifier
from exporter.csv_exporter import CsvExporter

def job(keyword: str, max_items: int, target_price: float, min_profit: float, webhook_url: str):
    print(f"\n[{datetime.now().isoformat()}] Starting scheduled job for '{keyword}'...")
    
    # 1. Scrape
    scraper = YahooAuctionScraper(headless=True)
    items = scraper.scrape(keyword, max_items=max_items)
    
    if not items:
        print("No items found.")
        return
        
    # 2. Process (Translate & Currency)
    processor = DataProcessor(exchange_rate=150.0) # Mock JPY->USD
    processed_items = processor.process_items(items)
    
    # 3. Analyze (Calculate Profit)
    analyzer = ProfitAnalyzer(target_price_usd=target_price, min_profit_usd=min_profit)
    profitable_items = analyzer.analyze(processed_items)
    
    print(f"Found {len(profitable_items)} profitable items out of {len(processed_items)}.")
    
    if profitable_items:
        # 4. Notify
        notifier = DiscordNotifier(webhook_url=webhook_url)
        notifier.notify(profitable_items)
        
        # 5. Export to CSV for local logging
        exporter = CsvExporter(output_dir="output")
        filename = f"profitable_{keyword.replace(' ', '_')}_{int(time.time())}.csv"
        exporter.export(profitable_items, filename=filename)

def main():
    parser = argparse.ArgumentParser(description="Autonomous E-commerce Arbitrage Bot")
    parser.add_argument("keyword", type=str, help="Search keyword (e.g., 'Pokemon Card')")
    parser.add_argument("--target_price", type=float, required=True, help="Expected selling price in USD")
    parser.add_argument("--min_profit", type=float, default=30.0, help="Minimum profit required in USD")
    parser.add_argument("--max_items", type=int, default=20, help="Max items to scrape per run")
    parser.add_argument("--interval", type=int, default=30, help="Interval in minutes between runs")
    parser.add_argument("--webhook", type=str, default=os.getenv("DISCORD_WEBHOOK", "YOUR_DISCORD_WEBHOOK_URL_HERE"), help="Discord Webhook URL")
    
    args = parser.parse_args()
    
    print("="*60)
    print("Starting Autonomous Arbitrage Bot")
    print(f"Keyword: {args.keyword}")
    print(f"Target Selling Price: ${args.target_price}")
    print(f"Min Profit Required: ${args.min_profit}")
    print(f"Run Interval: Every {args.interval} minutes")
    print("="*60)
    
    # 初回実行
    job(args.keyword, args.max_items, args.target_price, args.min_profit, args.webhook)
    
    # スケジュール設定
    schedule.every(args.interval).minutes.do(
        job, 
        keyword=args.keyword, 
        max_items=args.max_items, 
        target_price=args.target_price, 
        min_profit=args.min_profit, 
        webhook_url=args.webhook
    )
    
    print("\nWaiting for next scheduled run... (Press Ctrl+C to stop)")
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    main()
