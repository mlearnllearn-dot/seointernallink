import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from schemas import LinkSuggestionRequest
from openai_service import generate_internal_links
import json  # ✅ REQUIRED

app = FastAPI(title="Internal Linking AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/suggest-links")
def suggest_links(request: LinkSuggestionRequest):
    try:
        result = generate_internal_links(
            request.article_content,
            request.existing_pages
        )

        return json.loads(result)

    except Exception as e:
        return {
            "error": "Parsing failed",
            "raw": result,
            "details": str(e)
        }
