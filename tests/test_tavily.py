import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv(".env")

api_key = os.getenv("TAVILY_API_KEY")

print("Tavily API key loaded:", bool(api_key))

client = TavilyClient(api_key=api_key)

response = client.search(
    query="AI applications in invoice processing",
    max_results=3
)

for result in response["results"]:
    print("\nTitle:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"])