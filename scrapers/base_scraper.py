import requests
from bs4 import BeautifulSoup
import time
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import random

USER_AGENTS = [
    # put a few UA strings
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) ...",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ...",
]

def random_headers():
    return {"User-Agent": random.choice(USER_AGENTS)}

@retry(stop=stop_after_attempt(5), wait=wait_exponential(multiplier=1, min=2, max=10),
       retry=retry_if_exception_type(Exception))
def get_soup(url, session=None, timeout=15):
    s = session or requests
    r = s.get(url, headers=random_headers(), timeout=timeout)
    r.raise_for_status()
    time.sleep(0.8 + random.random() * 0.7)  # polite delay
    return BeautifulSoup(r.text, "html.parser")
