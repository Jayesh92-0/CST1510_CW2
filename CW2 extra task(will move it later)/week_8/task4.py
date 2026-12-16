import requests

urls = [
    "https://httpbin.org/status/404",
    "https://httpbin.org/status/500",
]

for url in urls:
    try:
        response = requests.get(url, timeout= 10)
        response.raise_for_status()
        print(f"{url} -> OK ({response.status_code})")
    except requests.exceptions.HTTPError:
        code = response.status_code
        if 400 <= code < 500:
            print(f"Sorry, the page at {url} could not be found or accessed (error{code}).")
        else:
            (f"Sorry, the server had a problem handling {url} (error{code}), try again later.")
