import pandas as pd
from pathlib import Path

class CsvExporter:
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
    def export(self, data: list, filename: str = "results.csv"):
        if not data:
            print("No data to export.")
            return None
            
        df = pd.DataFrame(data)
        output_path = self.output_dir / filename
        df.to_csv(output_path, index=False, encoding="utf-8-sig")
        print(f"Data successfully exported to {output_path}")
        return output_path
