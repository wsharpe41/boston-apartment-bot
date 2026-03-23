from datetime import datetime
from urllib.parse import urlencode
import requests
from bs4 import BeautifulSoup

MONTHS = {
    "1/1": "January", "2/1": "February", "3/1": "March",
    "4/1": "April",   "5/1": "May",      "6/1": "June",
    "7/1": "July",    "8/1": "August",   "9/1": "September",
    "10/1": "October","11/1": "November","12/1": "December",
}

class CraigslistScraper:
    def __init__(self, budget: int, zip_code: str, bedrooms: int, bathrooms: int,
                 move_in_date: datetime, search_radius:str =5,natural_language: str = ""):
        self.budget = budget
        self.zip_code = zip_code
        self.bedrooms = bedrooms
        self.bathrooms = bathrooms
        self.move_in_date = move_in_date
        self.natural_language = natural_language
        self.search_radius = search_radius
        self.base_url = "https://boston.craigslist.org/search/apa"

    def build_url(self) -> str:
        #https://boston.craigslist.org/search/apa?max_bathrooms=1&max_bedrooms=1&max_price=2200&postal=02114&search_distance=3.5#search=2~gallery~0
        params = {
            "max_price": self.budget,
            "min_bedrooms": self.bedrooms,
            "max_bedrooms": self.bedrooms,
            "postal": self.zip_code,
            "search_distance": self.search_radius
        }
        return f"{self.base_url}?{urlencode(params)}"


    def get_listings(self) -> list[dict]:
        listings = []
        for page in range(3):
            url = self.build_url() + f"&start={page * 120}"
            response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
            soup = BeautifulSoup(response.text, "html.parser")
            cards = soup.select("li.cl-static-search-result")
            for card in cards:
                title_el = card.select_one(".title")
                price_el = card.select_one(".price")
                link_el = card.select_one("a")
                listings.append({
                    "title": title_el.text.strip() if title_el else None,
                    "price": price_el.text.strip() if price_el else None,
                    "url": link_el["href"] if link_el else None,
                })
        print(listings[:3])
        return listings

    def _get_banned_words(self) -> set[str]:
        move_in_key = f"{self.move_in_date.month}/1"
        return {v for k, v in MONTHS.items() if k != move_in_key} | \
               {k for k in MONTHS if k != move_in_key}
    
    def run(self) -> list[dict]:
        listings = self.get_listings()
        print(f"Length of listings before filterin {len(listings)}")
        banned = self._get_banned_words()
        return [
            l for l in listings
            if not any(word.lower() in (l.get("title") or "").lower() or
                       word.lower() in (l.get("meta") or "").lower()
                       for word in banned)
        ]
