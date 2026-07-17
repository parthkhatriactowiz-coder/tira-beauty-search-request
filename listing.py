import os
import re
import urllib.parse
import requests


def sanitize_filename(name):
    return re.sub(r"[^a-zA-Z0-9_-]", "", name)


def fetch_page(keyword_name, headers):
    payload = {}
    response = None

    encoded_keyword = urllib.parse.quote(keyword_name)

    url = f"https://www.tirabeauty.com/ext/plpoffers/application/api/v1.0/products?f=q%3A{encoded_keyword}&page_id=0&page_size=12&q={encoded_keyword}"

    try:
        response = requests.request(
            "GET", url, headers=headers, data=payload, timeout=20
        )
        response.raise_for_status()
    except Exception as e:
        return f"failed to download for {keyword_name}: {e}"

    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)

    safe_keyword_name = sanitize_filename(keyword_name)
    output_path = os.path.join(output_dir, f"{safe_keyword_name}.json")
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(response.text)

    return f"file downloaded for {keyword_name}"
