# Instead of this
task = scrape_player_task.delay(provider, url)
return {"task_id": task.id}

# Do this
from fastapi import BackgroundTasks

@router.post("/scrape/player")
async def scrape_player(provider: str, url: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(scrape_player, provider, url)
    return {"status": "scheduled"}
