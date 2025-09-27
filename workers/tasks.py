# workers/tasks.py
from celery import Celery
import os
from dotenv import load_dotenv
from scrapers.espncricinfo_scraper import scrape_player
from db import curd

load_dotenv()

CELERY_BROKER = os.getenv("CELERY_BROKER", "redis://redis:6379/0")
celery = Celery("tasks", broker=CELERY_BROKER)

@celery.task(bind=True, max_retries=3)
def scrape_player_task(self, provider, url):
    try:
        if provider == "espncricinfo":
            scraped = scrape_player(url)
            curd.upsert_player(scraped.dict())
    except Exception as exc:
        # retry with backoff
        raise self.retry(exc=exc, countdown=60)
