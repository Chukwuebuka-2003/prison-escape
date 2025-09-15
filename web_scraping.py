import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_helicopter_escapes(output_file="helicopter_prison_escapes.csv"):
    """
    Scrapes the Wikipedia page of helicopter prison escapes and saves it as CSV.
    """
    url = "https://en.wikipedia.org/wiki/List_of_helicopter_prison_escapes"
    response = requests.get(url)
    
    if response.status_code != 200:
        raise Exception(f"Failed to fetch page: {url}")
    
    soup = BeautifulSoup(response.text, "html.parser")
    tables = soup.find_all("table", {"class": "wikitable"})
    
    all_data = []
    for table in tables:
        headers = [th.get_text(strip=True) for th in table.find_all("th")]
        for row in table.find_all("tr")[1:]:
            cells = [td.get_text(strip=True) for td in row.find_all(["td", "th"])]
            if len(cells) == len(headers):
                all_data.append(dict(zip(headers, cells)))
    
    df = pd.DataFrame(all_data)
    df.to_csv(output_file, index=False, encoding="utf-8")
    print(f"✅ Data saved to {output_file}")

if __name__ == "__main__":
    scrape_helicopter_escapes()
