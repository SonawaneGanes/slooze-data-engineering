
import json
from pathlib import Path
from crawler.scraper import IndiaMartScraper

OUTPUT_DIR = Path("output")

def save_outputs(df):
    OUTPUT_DIR.mkdir(exist_ok=True)

    csv_path = OUTPUT_DIR / "products.csv"
    json_path = OUTPUT_DIR / "products.json"

    df.to_csv(csv_path, index=False)

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            df.to_dict(orient="records"),
            f,
            indent=4,
            ensure_ascii=False
        )

    print(f"CSV saved at: {csv_path}")
    print(f"JSON saved at: {json_path}")

def main():
    scraper = IndiaMartScraper()

    df = scraper.scrape_all()

    print(df.head())

    save_outputs(df)

if __name__ == "__main__":
    main()
