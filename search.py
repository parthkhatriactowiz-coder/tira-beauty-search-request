import requests


def do_search(domain_api_url, keyword, headers):

    url = f"{domain_api_url}?q={keyword}"

    payload = {}

    response = requests.request("GET", url, headers=headers, data=payload)

    file = open("search_response.html", "w")
    file.write(response.text)
    file.close()

    data = response.json()
    return data
