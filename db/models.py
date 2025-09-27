# db/models.py
from pydantic import BaseModel, Field
from typing import Optional
from bson import ObjectId

# Helper for Pydantic + ObjectId representation (string)
class PlayerModel(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    provider: str
    provider_id: str
    full_name: str
    country: Optional[str] = None
    batting_style: Optional[str] = None
    bowling_style: Optional[str] = None

    class Config:
        allow_population_by_field_name = True
        schema_extra = {
            "example": {
                "provider": "espncricinfo",
                "provider_id": "253802",
                "full_name": "Virat Kohli",
                "country": "India",
                "batting_style": "Right-hand bat",
                "bowling_style": "Right-arm medium"
            }
        }
