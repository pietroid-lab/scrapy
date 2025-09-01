import json
import pandas as pd

class CleanJsonPipeline:
    def open_spider(self, spider):
        self.data = []

    def close_spider(self, spider):
        df = pd.DataFrame(self.data)
        df = df.dropna(how="all").drop_duplicates()

        with open("pokemons.json", "w", encoding="utf-8") as f:
            f.write(df.to_json(orient="records", force_ascii=False, indent=4))

    def process_item(self, item, spider):
        self.data.append(dict(item))
        return item
