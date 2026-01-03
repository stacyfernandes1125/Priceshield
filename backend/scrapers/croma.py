import asyncio
import os
import re
from crawl4ai import AsyncWebCrawler
from dotenv import load_dotenv
from google import genai

# Load .env
load_dotenv()

# Get API Key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise Exception("❌ GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=api_key)


async def scrape_croma_async(product_name: str):
    query = product_name.replace(" ", "+")
    url = f"https://www.croma.com/search/?text={query}"

    try:
        async with AsyncWebCrawler() as crawler:
            result = await crawler.arun(url=url)

            inner = result._results[0]

            # Get readable page content
            if inner.markdown:
                content = inner.markdown.raw_markdown
            else:
                content = inner.html

            prompt = f"""
            Extract ONLY the TOP 5 Croma product results.

            Return STRICT JSON ONLY:
            {{
              "products":[
                {{
                  "title":"string",
                  "price":"₹ value as string",
                  "rating":"string or null",
                  "url":"string"
                }}
              ]
            }}

            PAGE CONTENT:
            {content}
            """

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            text = response.text.strip()

            # Remove markdown fences
            text = text.replace("```json", "").replace("```", "").strip()

            # Extract only JSON block
            match = re.search(r"\{[\s\S]*\}", text)
            if match:
                text = match.group(0)

            import json
            return json.loads(text)

    except Exception as e:
        print("SCRAPER FAILED: scrape_croma", e)
        return {"products": []}   # 🔥 Never return string


def scrape_croma(product_name: str):
    return asyncio.run(scrape_croma_async(product_name))


# Test
if __name__ == "__main__":
    data = scrape_croma("iphone 15")
    print(data)
