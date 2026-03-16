import os
from dotenv import load_dotenv

load_dotenv()  # loads variables from .env

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found in .env file")
