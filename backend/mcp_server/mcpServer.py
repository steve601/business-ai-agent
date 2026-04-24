from mcp.server.fastmcp import FastMCP
import serpapi
from langchain_groq import ChatGroq
import googlemaps
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

mcp = FastMCP("market-research-server")

# Env vars
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Clients
gmaps = googlemaps.Client(key=GOOGLE_MAPS_API_KEY)
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="llama-3.3-70b-versatile"
)


def _google_search(query: str) -> dict:
    client = serpapi.Client(api_key=SERPAPI_API_KEY)
    results = client.search({
        "engine": "google",
        "q": query
    })
    return results.as_dict()


@mcp.tool()
def find_local_businesses(query: str, location: str) -> dict:
    """
    Find top local businesses (competitors) for a given query and location.
    """

    search_query = f"{query} in {location}"
    places = gmaps.places(query=search_query)
    results = places.get("results", [])

    businesses = []

    for r in results[:5]:
        businesses.append({
            "name": r.get("name"),
            "rating": r.get("rating"),
            "address": r.get("formatted_address"),
            "types": r.get("types"),
            "price_level": r.get("price_level"),
            "user_ratings_total": r.get("user_ratings_total"),
        })

    return {
        "type": "competitor_data",
        "query": query,
        "location": location,
        "businesses": businesses
    }


@mcp.tool()
def get_customer_reviews(business_name: str, location: str) -> dict:
    """
    Fetch customer reviews for a business.
    Useful for extracting pain points and satisfaction drivers.
    """

    search_query = f"{business_name} in {location}"
    places = gmaps.places(query=search_query)
    results = places.get("results", [])

    if not results:
        return {
            "type": "reviews",
            "error": "Business not found"
        }

    place_id = results[0].get("place_id")
    details = gmaps.place(place_id=place_id)
    reviews = details.get("result", {}).get("reviews", [])

    cleaned_reviews = []

    for r in reviews[:5]:
        cleaned_reviews.append({
            "rating": r.get("rating"),
            "text": r.get("text"),
        })

    return {
        "type": "reviews",
        "business_name": business_name,
        "location": location,
        "reviews": cleaned_reviews
    }


@mcp.tool()
def get_market_insights(query: str, location: str) -> dict:
    """
    Use web search + LLM to extract structured market insights:
    - trends
    - pricing mentions
    - key observations
    """

    search_query = f"{query} in {location}"
    raw_results = _google_search(search_query)

    organic = raw_results.get("organic_results", [])[:5]

    simplified = [
        {
            "title": r.get("title"),
            "snippet": r.get("snippet")
        }
        for r in organic
    ]

    prompt = f"""
        You are a market research assistant.

        Based on the following search results, extract structured insights.

        Return ONLY valid JSON with:
        - trends (list of strings)
        - pricing_mentions (list of strings)
        - observations (list of strings)

        Search Results:
        {json.dumps(simplified, indent=2)}
        """

    response = llm.invoke(prompt)

    try:
        structured = json.loads(response.content)
    except:
        structured = {
            "trends": [],
            "pricing_mentions": [],
            "observations": [response.content]
        }

    return {
        "type": "market_insights",
        "query": query,
        "location": location,
        "insights": structured
    }



@mcp.tool()
def extract_customer_pain_points(query: str, location: str) -> dict:
    """
    Extract customer pain points from online discussions (via search).
    """

    search_query = f"{query} complaints {location} site:twitter.com OR site:reddit.com"
    raw_results = _google_search(search_query)

    organic = raw_results.get("organic_results", [])[:5]

    snippets = [r.get("snippet") for r in organic if r.get("snippet")]

    prompt = f"""
            Extract common customer pain points from these user discussions.

            Return ONLY JSON:
            - pain_points (list of strings)

            Data:
            {json.dumps(snippets, indent=2)}
            """

    response = llm.invoke(prompt)

    try:
        structured = json.loads(response.content)
    except:
        structured = {
            "pain_points": snippets
        }

    return {
        "type": "pain_points",
        "query": query,
        "location": location,
        "data": structured
    }


if __name__ == "__main__":
    import logging
    logging.getLogger('mcp').setLevel(logging.ERROR)
    mcp.run(transport="stdio")



