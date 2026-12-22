from typing import Literal
from pydantic import BaseModel,Field,HttpUrl

class ApplicationCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    repository_url: HttpUrl
    environment: Literal["development", "staging", "production"]
