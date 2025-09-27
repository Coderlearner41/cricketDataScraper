# cleaner/cleaner.py
from pydantic import BaseModel, validator
from typing import Optional

class RawPlayer(BaseModel):
    provider: str
    provider_id: str
    full_name: str
    country: Optional[str] = None
    batting_style: Optional[str] = None
    bowling_style: Optional[str] = None

    @validator("full_name")
    def trim_name(cls, v):
        return v.strip()

    @validator("provider_id")
    def provider_id_must_exist(cls, v):
        if not v:
            raise ValueError("provider_id empty")
        return v
