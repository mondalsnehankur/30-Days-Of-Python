import requests

TEXT_URL = "https://www.w3.org/TR/PNG/iso_8859-1.txt"
JSON_URL = "https://api.github.com/repos/python/cpython"

def read_text_url():
    print("=== TEXT URL ===")
    try:
        response = requests.get(TEXT_URL, timeout=15)
        response.raise_for_status()
        print("Status:", response.status_code)
        print("Content-Type:", response.headers.get("content-type"))
        print(response.text[:500])
    except requests.RequestException as exc:
        print("Request failed:", exc)

def read_json_api():
    print("\n=== JSON API ===")
    try:
        response = requests.get(JSON_URL, timeout=15)
        response.raise_for_status()
        data = response.json()

        print("Status:", response.status_code)
        print("Repository:", data.get("full_name"))
        print("Stars:", data.get("stargazers_count"))
        print("Language:", data.get("language"))
    except requests.RequestException as exc:
        print("Request failed:", exc)

if __name__ == "__main__":
    read_text_url()
    read_json_api()
