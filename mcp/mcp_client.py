# now here we are just making the client connection with the mcp server so that we can access the tools deployed on the mcp server via this client

from langchain_mcp_adapters.client import MultiServerMCPClient  
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
import asyncio
import os
from dotenv import load_dotenv
load_dotenv()

client = MultiServerMCPClient(  
    {
        "MCP Weather and Web Search Server": {
            "transport": "stdio",  # Local subprocess communication
            "command": "python",
            "args": ["/Users/pranjal/Desktop/projects/AI agent/mcp/mcp_server.py"],
        },
       
    }
)

'''
# if using the hosted mcp server like github mcp server then use this code
client = MultiServerMCPClient(
    {
        "GitHub MCP Server": {
            "transport": "http",
            "host": "https://mcp.github.com/api",
            "api_key": os.getenv("GITHUB_MCP_API_KEY"),
        }
    }
)


# combined
client = MultiServerMCPClient(
    {
        "Local Weather Server": {
            "transport": "stdio",
            "command": "python",
            "args": ["mcp_server.py"]
        },

        "GitHub Cloud MCP": {
            "transport": "http",
            "host": "https://mcp.github.com/api",
            "api_key": os.getenv("GITHUB_TOKEN")
        }
    }
)

'''


# Configure model
model = ChatGoogleGenerativeAI(
    temperature=0,
    model="gemini-2.0-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)


async def main():
    # it will fetch all the tools from the mcp server
    tools = await client.get_tools()
    agent = create_agent(
        model=model,
        tools=tools
    )

    # math_response = await agent.ainvoke(
    #     {"messages": [{"role": "user", "content": "what's (3 + 5) x 12?"}]}
    # )
    # weather_response = await agent.ainvoke(
    #     {"messages": [{"role": "user", "content": "what is the weather in nyc?"}]}
    # )

    google_query_response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": "can u give me the news about the ggsipu college fire that happend recently?"}]}
    )

    # print or handle responses
    # print("Math response:", math_response)
    # print("Weather response:", weather_response)
    print("Google Query response:", google_query_response)



if __name__ == "__main__":
    asyncio.run(main())


