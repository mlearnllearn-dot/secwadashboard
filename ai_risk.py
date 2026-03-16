from openai import OpenAI
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

# Read API key from .env
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def analyze_risk(scan_data):
    prompt = f"""
Return ONLY valid JSON in this format:
{{
  "risk_level": "Low | Medium | High",
  "issues": ["issue1", "issue2"],
  "recommendations": ["rec1", "rec2"],
  "summary": "short explanation"
}}

Scan data:
{scan_data}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return json.loads(response.choices[0].message.content)
