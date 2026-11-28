"""Olist CSV dosyalarını data/olist.duckdb veritabanına yükler."""
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw" / "olist"
DB_PATH = ROOT / "data" / "olist.duckdb"

TABLES = {
    "customers": "olist_customers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
}


def main() -> None:
    missing = [f for f in TABLES.values() if not (RAW_DIR / f).exists()]
    if missing:
        raise FileNotFoundError(
            f"Şu dosyalar {RAW_DIR} içinde yok: {missing}. Kaggle'dan indirip buraya çıkar." 
        )
        
    con = duckdb.connect(str(DB_PATH))
    for table, filename in TABLES.items():
        csv_path = (RAW_DIR / filename).as_posix()
        con.execute(
            f"CREATE OR REPLACE TABLE {table} AS SELECT * FROM read_csv_auto('{csv_path}')"
        )
        n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table:<22} {n:>10,} satır")
    con.close()
    print(f"\nVeritabanı hazır: {DB_PATH}")
    

if __name__ == "__main__":
    main()
    