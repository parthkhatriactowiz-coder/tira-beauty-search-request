from search import do_search
from parse import parse, parse_products
from listing import fetch_page
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


# https://www.tirabeauty.com/ext/plpoffers/application/api/v1.0/products?f=q%3Aeye%20patch&page_id=0&page_size=12&q=eye%20patch

# https://www.tirabeauty.com/ext/search/application/api/v1.0/auto-complete?q=eye%20patch


tira_beauty_headers = {
    "accept": "application/json, text/plain, */*",
    "accept-language": "en-US,en;q=0.9",
    "authorization": "Bearer NjJkNTM3NzdmNWFkOTQyZDNlNTA1Zjc3OmlrZGlRdjZ0ag==",
    "cache-control": "no-cache",
    "pragma": "no-cache",
    "priority": "u=1, i",
    "sec-ch-ua": '"Not;A=Brand";v="8", "Chromium";v="150", "Google Chrome";v="150"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "sec-fetch-dest": "empty",
    "sec-fetch-mode": "cors",
    "sec-fetch-site": "same-origin",
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36",
    "x-currency-code": "INR",
    "x-fp-date": "20260715T062811Z",
    "x-fp-sdk-version": "1.10.6-6",
    "x-fp-signature": "v1.1:90912e4f76c437bfdc228a6d569e1ffa05a1cb9c48140dc64db64388b9d42994",
    "x-location-detail": '{"country":"INDIA","country_iso_code":"IN","pincode":"400013","state":"MAHARASHTRA"}',
    "Cookie": 'AKA_A2=A; app_location_details=%7B%22country%22%3A%22INDIA%22%2C%22country_iso_code%22%3A%22IN%22%2C%22pincode%22%3A%22400013%22%2C%22city%22%3A%22MUMBAI%22%2C%22state%22%3A%22MAHARASHTRA%22%2C%22locality%22%3A%22%22%2C%22latitude%22%3A%22%22%2C%22longitude%22%3A%22%22%7D; _dyjsession=x91lymecfk1l99xekt7z3jalf0gg9ezn; _gcl_au=1.1.2023871990.1784096864; ajs_anonymous_id=09bcb217-314b-4635-becc-9ee3eddb2cdd; _scid=jkqQ1JIg-5dwev-S3YgqdINfXFsD0_R_; _scid_r=jkqQ1JIg-5dwev-S3YgqdINfXFsD0_R_; _ga=GA1.1.1228943211.1784096864; _dyid=-2733684022842021792; _dy_soct=1784096864!1915486.0\'1966972.0!; anonymous_id=dfe3e6f16a984779bd8dd70a4bb3c72a; old_browser_anonymous_id=dfe3e6f16a984779bd8dd70a4bb3c72a; _dyid_server=-2733684022842021792; _pk_id.1.f1ad=cffff7668f22d586.1784096871.; _pk_ses.1.f1ad=1; analytics_session_id=1784096871110; RT="z=1&dm=www.tirabeauty.com&si=0d8627dc-3f3e-4b1e-af87-6af701e09242&ss=mrlp7ggb&sl=1&tt=98f&rl=1&ld=98h"; moe_uuid=6a8f72cf-7b14-4d27-8547-04fc292564c7; _ga_G919K15TH5=GS2.1.s1784096864$o1$g0$t1784096885$j39$l0$h1841799841; analytics_session_id.last_access=1784096885241',
}


def main():
    response = do_search(
        domain_api_url="https://www.tirabeauty.com/ext/search/application/api/v1.0/auto-complete",
        keyword="shirt",
        headers=tira_beauty_headers,
    )
    for _, name in parse(response):
        fetch_page(keyword_name=name, headers=tira_beauty_headers)

    input_dir = BASE_DIR / "output"
    output_dir = BASE_DIR / "parsed"
    output_dir.mkdir(parents=True, exist_ok=True)

    json_files = sorted(input_dir.glob("*.json"))
    if not json_files:
        print(f"No JSON files found in {input_dir}")
        return

    for json_file in json_files:
        parse_products(json_file, output_dir)


if __name__ == "__main__":
    main()
