import re
import json
from pathlib import Path


def parse(data):
    urls_name = []
    for group in data["items"]:
        full_url = "https://www.tirabeauty.com" + group["action"].get("page", "").get(
            "query", {}
        ).get("q", "")
        name = group["display"]
        urls_name.append((full_url, name))

    return urls_name


def parse_products(json_file, output_dir):
    if isinstance(json_file, (str, Path)):
        json_path = Path(json_file)
        with open(json_path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    else:
        data = json_file
        json_path = None


    products = []
    for item in data.get("items", []):
        product_name = item.get("name", "")
        product_url = item.get("slug", "")
        if product_url and not product_url.startswith("http"):
            product_url = "https://www.tirabeauty.com/product/" + product_url.lstrip("/")
        products.append({"name": product_name, "url": product_url})

    if products:
        first_product_name = products[0].get("name", "") or "products"
        safe_name = re.sub(r"[^a-zA-Z0-9_-]", "_", first_product_name)[:50]

        output_json_path = output_dir / f"{safe_name}_products.json"

        with open(output_json_path, "w", encoding="utf-8") as out_file:
            json.dump(products, out_file, indent=4, ensure_ascii=False)

    return products
