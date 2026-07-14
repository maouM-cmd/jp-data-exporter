from playwright.sync_api import sync_playwright
import urllib.parse
import time

class YahooAuctionScraper:
    def __init__(self, headless: bool = True):
        self.headless = headless
        
    def scrape(self, keyword: str, max_items: int = 10) -> list:
        results = []
        encoded_keyword = urllib.parse.quote(keyword)
        url = f"https://auctions.yahoo.co.jp/search/search?p={encoded_keyword}"
        
        print(f"Starting scraper for keyword: {keyword}")
        
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=self.headless)
            page = browser.new_page()
            
            try:
                page.goto(url, wait_until="domcontentloaded")
                # Wait for items to load
                page.wait_for_selector(".Product__title", timeout=10000)
                
                items = page.locator(".Product__detail").all()
                print(f"Found {len(items)} items on the page.")
                
                for i, item in enumerate(items):
                    if i >= max_items:
                        break
                        
                    try:
                        title_el = item.locator(".Product__titleLink")
                        title = title_el.inner_text().strip()
                        link = title_el.get_attribute("href")
                        
                        price_el = item.locator(".Product__priceValue")
                        price_text = price_el.inner_text().strip()
                        # Clean price text (e.g. "1,000円" -> 1000)
                        price_clean = price_text.replace("円", "").replace(",", "").strip()
                        price_jpy = int(price_clean) if price_clean.isdigit() else 0
                        
                        results.append({
                            "title": title,
                            "price_jpy": price_jpy,
                            "url": link
                        })
                    except Exception as e:
                        print(f"Error extracting item: {e}")
                        continue
                        
            except Exception as e:
                print(f"Failed to scrape: {e}")
                
            finally:
                browser.close()
                
        return results
