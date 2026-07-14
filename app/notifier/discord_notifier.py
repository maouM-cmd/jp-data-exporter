import requests
import json

class DiscordNotifier:
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url

    def notify(self, items: list):
        if not items:
            return

        if not self.webhook_url or self.webhook_url == "YOUR_DISCORD_WEBHOOK_URL_HERE":
            print("Discord webhook URL is not configured. Skipping notification.")
            return

        embeds = []
        for item in items:
            embeds.append({
                "title": f"Profitable Item Found!: {item['English Title'][:50]}",
                "url": item['url'],
                "color": 5814783, # 緑色系のカラーコード
                "fields": [
                    {"name": "仕入価格 (JPY)", "value": f"{item['price_jpy']} 円", "inline": True},
                    {"name": "仕入価格 (USD)", "value": f"${item['Price (USD)']}", "inline": True},
                    {"name": "見込利益 (USD)", "value": f"**${item['Expected Profit (USD)']}**", "inline": False}
                ]
            })
            
            # Discord webhook limits to 10 embeds per message
            if len(embeds) == 10:
                self._send_payload(embeds)
                embeds = []

        if embeds:
            self._send_payload(embeds)

    def _send_payload(self, embeds: list):
        data = {
            "content": "Bot found new profitable items!",
            "embeds": embeds
        }
        try:
            response = requests.post(
                self.webhook_url, 
                data=json.dumps(data), 
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            print(f"Successfully sent {len(embeds)} items to Discord.")
        except Exception as e:
            print(f"Failed to send Discord notification: {e}")
