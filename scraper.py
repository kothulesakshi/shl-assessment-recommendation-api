import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
import time

BASE_URL = "https://www.shl.com"
CATALOG_URL = "https://www.shl.com/solutions/products/product-catalog/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

print("Opening SHL Product Catalogue...")

response = requests.get(CATALOG_URL, headers=headers)

if response.status_code != 200:
    print("Failed to open website.")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

links = []

# Find assessment links
for a in soup.find_all("a", href=True):
    href = a["href"]

    if "/products/" in href and href not in links:
        full = urljoin(BASE_URL, href)
        links.append(full)

print(f"Found {len(links)} assessment links")

records = []

for link in links:

    try:
        print("Scraping:", link)

        r = requests.get(link, headers=headers, timeout=20)

        if r.status_code != 200:
            continue

        s = BeautifulSoup(r.text, "html.parser")

        title = s.find("h1")
        title = title.get_text(strip=True) if title else ""

        text = s.get_text(" ", strip=True)

        records.append({
            "Name": title,
            "URL": link,
            "Description": text[:800],
            "Skills": "",
            "Test Type": "",
            "Duration": "",
            "Remote Testing": "",
            "Language": ""
        })

        time.sleep(1)

    except Exception as e:
        print(e)

df = pd.DataFrame(records)

df.to_csv("catalog.csv", index=False)

print()
print("Done!")
print("Saved", len(df), "records into catalog.csv")