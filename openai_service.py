from openai import OpenAI
from config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_internal_links(article, pages):
    pages_text = "\n".join(
        [f"- {p.title} ({p.url}): {p.summary}" for p in pages]
    )

    prompt = f"""
Return ONLY valid JSON.
No markdown.
No explanation.

Article:
{article}

Pages:
{pages_text}

JSON format:
[
  {{
    "anchor_text": "",
    "target_url": "",
    "reason": ""
  }}
]
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content.strip()
