# scrapers/espncricinfo_scraper.py
import requests
from bs4 import BeautifulSoup
import time
import random
from cleaner.cleaner import RawPlayer

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Safari/605.1.15",
]

def random_headers():
    return {"User-Agent": random.choice(USER_AGENTS)}

def get_soup(url: str, timeout: int = 15):
    r = requests.get(url, headers=random_headers(), timeout=timeout)
    r.raise_for_status()
    # be polite
    time.sleep(0.6 + random.random() * 0.8)
    return BeautifulSoup(r.text, "html.parser")

def scrape_player(url: str) -> RawPlayer:
    """
    Minimal scraper: tries to extract provider_id from URL and name/country from page.
    You'll need to adapt selectors to actual espncricinfo layout.
    """
    soup = get_soup(url)
    # Example naive extractions — **update these selectors for real pages**
    # Try multiple patterns for name, ESPN often uses <h1> or meta tags
    name_tag = soup.select_one("h1") or soup.select_one(".player-header .player-name") or soup.find("meta", {"name": "title"})
    if name_tag:
        name = name_tag.text.strip() if hasattr(name_tag, "text") else name_tag.get("content", "").strip()
    else:
        name = "Unknown Player"

    # country piece (very page-specific)
    country_tag = soup.select_one(".player-card-description .player-country") or soup.find("span", {"class": "player-country"})
    country = country_tag.text.strip() if country_tag else None

    # provider_id: fallback to last path segment
    provider_id = url.rstrip("/").split("/")[-1]

    rp = RawPlayer(
        provider="espncricinfo",
        provider_id=provider_id,
        full_name=name,
        country=country
    )
    return rp
