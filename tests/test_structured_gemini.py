import os

from dotenv import load_dotenv
from google import genai

from app.models import ProcessAnalysis


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="""
Analyze the business process: Invoice Processing.

Return information about:
- business purpose
- key activities
- current challenges
- AI opportunities
- automation potential
- human involvement
- technologies
- business benefits
- risks
- evidence

Use the required structured format.
""",
    config={
        "response_mime_type": "application/json",
        "response_schema": ProcessAnalysis,
    },
)

print(response.text)