import json
from pathlib import Path
from typing import List, Dict

# Load from JSON file
def load_products_from_json(json_path: str) -> List[Dict]:
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

# Mock Magento API fetch
def fetch_products_from_magento_api() -> List[Dict]:
    # Replace with real API call if needed
    return load_products_from_json('data/products.json') 