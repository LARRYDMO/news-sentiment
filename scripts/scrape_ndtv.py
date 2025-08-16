import requests
from bs4 import BeautifulSoup

def fetch_ndtv_latest(limit=50):
    url = "https://www.ndtv.com/latest"
    r = requests.get(url, timeout=20)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    # NDTV usually uses h2.newsHdng for headline blocks
    tags = soup.find_all("h2", class_="newsHdng")
    heads = [t.get_text(strip=True) for t in tags if t.get_text(strip=True)]
    return heads[:limit]

if __name__ == "__main__":
    headlines = fetch_ndtv_latest()
    for i, h in enumerate(headlines, 1):
        print(f"{i}. {h}")
