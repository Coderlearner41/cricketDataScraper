from fastapi import FastAPI, HTTPException, BackgroundTasks
from db import crud
from scrapers.espncricinfo_scraper import scrape_player
from pydantic import BaseModel
from api.player_urls import PLAYER_URLS  # <--- import

app = FastAPI(title="Cricket Stats API (MongoDB)")

class ScrapeRequest(BaseModel):
    player_name: str

@app.post("/scrape/player-by-name")
def scrape_player_by_name(request: ScrapeRequest, background_tasks: BackgroundTasks):
    name_lower = request.player_name.lower()
    if name_lower not in PLAYER_URLS:
        raise HTTPException(status_code=404, detail="Player not found")
    
    url = PLAYER_URLS[name_lower]
    
    # background scraping
    def job():
        scraped = scrape_player(url)
        crud.upsert_player(scraped.dict())
    
    background_tasks.add_task(job)
    return {"message": f"Scraping scheduled for {request.player_name}"}
