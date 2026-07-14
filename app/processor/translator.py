from deep_translator import GoogleTranslator

class DataProcessor:
    def __init__(self, exchange_rate: float = 150.0):
        self.translator = GoogleTranslator(source='ja', target='en')
        self.exchange_rate = exchange_rate # JPY to USD rate (Mock)
        
    def translate_text(self, text: str) -> str:
        if not text:
            return ""
        try:
            return self.translator.translate(text)
        except Exception as e:
            print(f"Translation error: {e}")
            return text
            
    def convert_currency(self, price_jpy: int) -> float:
        """Convert JPY to USD based on the mock exchange rate."""
        return round(price_jpy / self.exchange_rate, 2)
        
    def process_items(self, items: list) -> list:
        processed = []
        for item in items:
            print(f"Processing item: {item['title'][:20]}...")
            price_jpy = item.get('price_jpy', 0)
            processed.append({
                'Original Title': item['title'],
                'English Title': self.translate_text(item['title']),
                'Price (JPY)': price_jpy,
                'Price (USD)': self.convert_currency(price_jpy),
                'URL': item['url']
            })
        return processed
