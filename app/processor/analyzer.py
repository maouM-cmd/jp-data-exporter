class ProfitAnalyzer:
    def __init__(self, target_price_usd: float, min_profit_usd: float = 30.0):
        self.target_price_usd = target_price_usd
        self.min_profit_usd = min_profit_usd

    def analyze(self, processed_items: list) -> list:
        profitable_items = []
        for item in processed_items:
            # 0円や異常値の排除
            if item['Price (USD)'] <= 0:
                continue
                
            cost_usd = item['Price (USD)']
            profit = self.target_price_usd - cost_usd
            
            # 利益がしきい値を超えているか判定
            if profit >= self.min_profit_usd:
                # dictのコピーを作成して新しいキーを追加
                item_copy = item.copy()
                item_copy['Expected Profit (USD)'] = round(profit, 2)
                profitable_items.append(item_copy)
                
        return profitable_items
