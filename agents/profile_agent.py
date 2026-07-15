import os
import json
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class ProfileAgent:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env")

        self.client = Groq(api_key=api_key)

    def generate_profile(self, name, context, documents):

        references = []
        combined_text = ""

        for document in documents:

            references.append(document["url"])

            combined_text += f"""

SOURCE:
{document["title"]}

URL:
{document["url"]}

CONTENT:
{document["content"][:3500]}

"""

        prompt = f"""
You are an AI Research Assistant.

Your task is to generate an accurate profile ONLY from the retrieved information.

DO NOT GUESS.

If information is missing, write:
"Not Publicly Available"

Use only the supplied documents.

Generate JSON ONLY.

Required JSON:

{{
  "executive_summary": "",

  "basic_details": {{
      "full_name":"",
      "nationality":"",
      "current_role":"",
      "industry":"",
      "current_city_country":""
  }},

  "biography":"",

  "career_timeline":[
      {{
        "year":"",
        "event":""
      }}
  ],

  "education":[],

  "interests":[],

  "estimated_net_worth":"",

  "recent_news":[],

  "references":[],

  "missing_information":[]
}}

Rules:

1. Executive Summary
- Maximum 4 sentences.

2. Biography
- Maximum 2 paragraphs.

3. Career Timeline
- Sort chronologically.

4. Estimated Net Worth
- If multiple values exist,
  write:
  "Approximately ... according to public estimates."

5. Recent News
- Only include recent public announcements,
  company news,
  awards,
  interviews,
  launches.

6. References
- Do not invent URLs.

7. Missing Information
- Include every field that could not be determined.

Person

Name:
{name}

Context:
{context}

Retrieved Information

{combined_text}
"""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.1
        )

        text = response.choices[0].message.content.strip()

        if text.startswith("```json"):
            text = text.replace("```json", "")
            text = text.replace("```", "")

        profile = json.loads(text)

        profile["references"] = references

        return profile