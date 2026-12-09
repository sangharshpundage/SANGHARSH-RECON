from urllib.parse import urlparse
import requests
import re

def _url(value):
    value = value.strip()
    if not value.startswith(("http://", "https://")):
        value = "https://" + value
    return value

def website_metadata(target):
    url = _url(target)
    response = requests.get(url, timeout=10, headers={"User-Agent": "SHREYA-AI/1.0"})
    response.raise_for_status()
    html = response.text[:500000]
    title = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
    description = re.search(
        r'<meta[^>]+name=["\\']description["\\'][^>]+content=["\\'](.*?)["\\']',
        html, re.I | re.S
    )
    print("\nURL:", response.url)
    print("HTTP status:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type", "Unknown"))
    print("Title:", re.sub(r"\\s+", " ", title.group(1)).strip() if title else "Not found")
    print("Description:", description.group(1).strip() if description else "Not found")

def security_txt(target):
    parsed = urlparse(_url(target))
    host = parsed.netloc
    candidates = [
        f"{parsed.scheme}://{host}/.well-known/security.txt",
        f"{parsed.scheme}://{host}/security.txt",
    ]
    for url in candidates:
        response = requests.get(url, timeout=8, headers={"User-Agent": "SHREYA-AI/1.0"})
        if response.status_code == 200:
            print(f"\nFound: {url}\n")
            print(response.text[:12000])
            return
    print("No publicly accessible security.txt found.")
