import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "products.json"

def load_products():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))

def save_products(products):
    DATA_FILE.write_text(json.dumps(products, indent=2, ensure_ascii=False), encoding="utf-8")