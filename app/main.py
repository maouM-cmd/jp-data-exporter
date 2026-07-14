import argparse
import sys
from scraper.playwright_scraper import YahooAuctionScraper
from processor.translator import DataProcessor
from exporter.csv_exporter import CsvExporter

def main():
    parser = argparse.ArgumentParser(description="Japan E-commerce Data Exporter")
    parser.add_argument("keyword", type=str, help="Search keyword (e.g., 'Pokemon Card')")
    parser.add_argument("--max", type=int, default=10, help="Maximum number of items to scrape")
    parser.add_argument("--output", type=str, default="results.csv", help="Output CSV filename")
    
    args = parser.parse_args()
    
    print("="*50)
    print(f"Starting Job for: '{args.keyword}'")
    print("="*50)
    
    # 1. Scrape
    scraper = YahooAuctionScraper(headless=True)
    items = scraper.scrape(args.keyword, max_items=args.max)
    
    if not items:
        print("No items found. Exiting.")
        sys.exit(1)
        
    # 2. Process (Translate & Convert Currency)
    processor = DataProcessor(exchange_rate=150.0) # Mock rate 1 USD = 150 JPY
    processed_items = processor.process_items(items)
    
    # 3. Export
    exporter = CsvExporter(output_dir="output")
    exporter.export(processed_items, filename=args.output)
    
    print("Job completed successfully!")

if __name__ == "__main__":
    main()
