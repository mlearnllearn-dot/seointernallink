from pydantic import BaseModel
from typing import List

class Page(BaseModel):
    url: str
    title: str
    summary: str

class LinkSuggestionRequest(BaseModel):
    article_content: str
    existing_pages: List[Page]

class LinkSuggestionResponse(BaseModel):
    anchor_text: str
    target_url: str
    reason: str
