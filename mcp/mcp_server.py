# This will actually contains the tool definitions that will be deployed on the mcp server so that any ai agent can connect to the mcp server and use these tools in a standard way

# RIGHT NOW I WILL USING THE STDIO TRANSPORT BUT LATER I WILL USE THE HTTP TRANSPORT TO DEPLOY THE TOOLS ON THE MCP SERVER




from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel
import os
import requests
from dotenv import load_dotenv
import logging




# Load environment variables
load_dotenv()
logging.basicConfig(level=logging.INFO)

# ---------------- MODELS ----------------
class WeatherInput(BaseModel):
    city: str

class WebSearchInput(BaseModel):
    query: str

# ---------------- API CONFIGURATION ----------------
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")  # Optional, using free weather API

# ---------------- MCP SERVER ----------------
mcp = FastMCP("MCP Weather and Web Search Server")
# initialize the mcp server with a name



@mcp.tool()
def get_weather(input: WeatherInput):
    """Get current weather for a city using WeatherAPI.com (free tier)"""
    try:
        # Using WeatherAPI.com free tier (no API key needed for basic usage)
        # Alternative: OpenWeatherMap if you have API key
        url = f"https://wttr.in/{input.city}?format=j1"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            current = data["current_condition"][0]
            location = data["nearest_area"][0]
            
            weather_info = {
                "location": f"{location['areaName'][0]['value']}, {location['country'][0]['value']}",
                "temperature": f"{current['temp_C']}°C / {current['temp_F']}°F",
                "condition": current["weatherDesc"][0]["value"],
                "humidity": f"{current['humidity']}%",
                "wind": f"{current['windspeedKmph']} km/h",
                "feels_like": f"{current['FeelsLikeC']}°C"
            }
            # dict formar me aapkko rsepns milega
            return weather_info
        else:
            return {"error": f"Could not fetch weather for {input.city}"}
    except Exception as e:
        return {"error": f"Weather API error: {str(e)}"}




@mcp.tool()
def web_search(input: WebSearchInput):
    """Search the web using Serper API"""
    if not SERPER_API_KEY:
        return {"error": "SERPER_API_KEY not configured"}
    
    try:
        url = "https://google.serper.dev/search"
        headers = {
            "X-API-KEY": SERPER_API_KEY,
            "Content-Type": "application/json"
        }
        payload = {"q": input.query, "num": 5}
        
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            results = []
            
            # Extract organic results
            for item in data.get("organic", [])[:5]:
                results.append({
                    "title": item.get("title"),
                    "link": item.get("link"),
                    "snippet": item.get("snippet")
                })
            
            # Include knowledge graph if available
            knowledge = data.get("knowledgeGraph", {})
            
            return {
                "query": input.query,
                "results": results,
                "knowledge_graph": knowledge.get("description", "") if knowledge else None
            }
        else:
            return {"error": f"Serper API error: {response.status_code}"}
    except Exception as e:
        return {"error": f"Web search error: {str(e)}"}




@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b



if __name__ == "__main__":
    logging.info("🔥 MCP server running...")
    mcp.run(transport="stdio")  # Using stdio transport for simplicity



# to actually use themcp via t elangcajinw e wiul beusing htr elnagvchainmcp afdadpafet jone k aapek i ek abstractin ka  kaam karte hai ont he top of th enortmral sdk pof the mcpo ka 
# we can hace the multipe mcp sdere nadn aapko usko kasie interhgrate karnahaiinsde theapplcaiton me it will depend on the trnasport method ke ap usko serer kon kasie access akr rhe hivai the stdio or via the http or sse
# jo aaka transpoert mechanish ai vo asal me batatca hai ke apaka client how will it communicaet towards the mcp server to use their tools and all and it esentially is importtant to foind