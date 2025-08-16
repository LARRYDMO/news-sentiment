import feedparser
import requests

feeds = [
    "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",
    "https://economictimes.indiatimes.com/rssfeedstopstories.cms"
]

def fetch_headlines(feed_url):
    d = feedparser.parse(feed_url)
    return [entry.title for entry in d.entries]

all_headlines = []
for url in feeds:
    all_headlines.extend(fetch_headlines(url))

results = []
for headline in all_headlines:
    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json={"text": headline}
    )
    sentiment = response.json().get("label")
    results.append({"headline": headline, "sentiment": sentiment})

for item in results:
    print(f"{item['headline']} => {item['sentiment']}")