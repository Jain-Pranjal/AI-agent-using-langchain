from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain.agents.structured_output import ToolStrategy
from pydantic import BaseModel
import requests
import os

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore # for persistent storage
from models.schema import CommentsInput,CommentsOutput,QuotesInput,QuotesOutput
from langchain.agents.middleware import PIIMiddleware
from typing import TypedDict
load_dotenv()

store = InMemoryStore()



# Define system prompt
SYSTEM_PROMPT = """
You are a helpful assistant that will actually give the data for the various query that the user will ask you. Ultimately you will give the response to the user query in the format that is specified in the ResponseFormat schema.
Till now the user can ask only about the information of the comments and quotes from the json-bro api by using the tools getQuotes and getComments respectively.

If the user query is not related to the comments or quotes data, politely inform them that you can only provide information related to comments and quotes. and at the end say"Is there anything else you would like to know about comments or quotes?"
"""

# # Define context schema
# @dataclass
# class Context:
#     """Custom runtime context schema."""
#     user_id: str


# jo. bhib "" ke nadr likha hai voa salme aapke llm mdel kon tell kat hai ke aapkal yeah tool kis use kar lieb kaam akrt haai 

@tool(args_schema=QuotesInput)
def getQuotes(id: int) -> QuotesOutput:
    """Get a quote by its ID from https://json-bro.vercel.app/quotes/{id}
    it will fetch the quote data from the api and return the output in the form of QuotesOutput schema. It accepts the id of the quote as input.
    """
    url = f"https://json-bro.vercel.app/quotes/{id}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return QuotesOutput(**data)
    except requests.RequestException as e:
        raise RuntimeError(f"Error fetching quote: {e}")


# Tool for getting Comments data
@tool(args_schema=CommentsInput)
def getComments(id: int) -> CommentsOutput:
    """Get a comment by its ID from https://json-bro.vercel.app/comments/{id}
    it will fetch the comment data from the api and return the output in the form of CommentsOutput schema. It accepts the id of the comment as input.
    """
    url = f"https://json-bro.vercel.app/comments/{id}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return CommentsOutput(**data)
    except requests.RequestException as e:
        raise RuntimeError(f"Error fetching comment: {e}")




# Configure model
model = ChatGoogleGenerativeAI(
    temperature=0,
    model="gemini-2.0-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)



class ResponseFormat(BaseModel):
    """Define the structured output format for the agent's responses."""
    tool_calls: list[dict] = []
    final_response: str

# Set up memory
checkpointer = InMemorySaver()

# this memory is basically saving into the RAM but we can use any database as well to store the data permanently


#we need to pass the contnecxt when we run the agent and whenn we declare the agent we just need to pass the conetxt scheam of what fields will. be ther inside the schema 

# Create agent
agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[getComments, getQuotes],
    # context_schema=Context,
    response_format=ToolStrategy(ResponseFormat),
    checkpointer=checkpointer,
    # store=store  # Adding persistent store to the agent


    middleware=[
    # Redact emails in user input before sending to model
    PIIMiddleware(
        "email",
        strategy="redact",
        apply_to_input=True,
    ),
    # Mask credit cards in user input
    PIIMiddleware(
        "credit_card",
        strategy="mask",
        apply_to_input=True,
    ),
    # Block API keys - raise error if detected
    PIIMiddleware(
        "api_key",
        detector=r"sk-[a-zA-Z0-9]{32}",
        strategy="block",
        apply_to_input=True,
    ),
],
)

# Run agent
# `thread_id` is a unique identifier for a given conversation.
config = {"configurable": {"thread_id": "1"}}


# so this is my funciton of for the fastapi jo ek apke agent ko invoke akreg ato runthe the task 



# Helper function for FastAPI
def run_agent(user_query: str):
    """Run the agent with user query and return structured response."""
    # config = {"configurable": {"thread_id": "1"}}
    response = agent.invoke(
        {"messages": [{"role": "user", "content": user_query}]},
        config=config
    )
    return response

'''


@tool
def get_account_info(runtime: ToolRuntime[UserContext]) -> str:
    """Get the current user's account information."""
    user_id = runtime.context.user_id
# as jo apaka conext ai vo apaak userContext ype ka hai as humen vo define kar dia hai ke apake context me konkon se thong hogib jonek humaccessoble kar skte hai 

    if user_id in USER_DATABASE:
        user = USER_DATABASE[user_id]
        return f"Account holder: {user['name']}\nType: {user['account_type']}\nBalance: ${user['balance']}"
    return "User not found"


# as u know that we can actually access the context in the tool aslo via the tool runtime and and in this tool all the context thast we passe via th contex scehma vo he aap sacces akrks kteho  basciaily  so we nca actually acces the funcitonn and variable jo bhib hum apen context schema me bana akr we pass into the agent invoke and then usko tool me access mil ajyega 
'''



'''



# ACCESSING THE CONTEXT VIA THE TOOL RUNTIME IN TOOLS
from dataclasses import dataclass
from typing import Any
from langgraph.store.memory import InMemoryStore
from langchain.rt create_agents impoagent
from langchain.tools import tool, ToolRuntime
from langchain_openai import ChatOpenAI

# ============ SETUP ============

# 1. Define context schema (static data)
@dataclass
class UserContext:
    user_id: str
    session_id: str

# 2. Create store for persistent memory
store = InMemoryStore()
# it will store the data in the RAM whcih is temporaary but we can use any database also to store the data permanently

# 3. Create tools with context access
@tool
def search_database(query: str, runtime: ToolRuntime[UserContext]) -> str:
    """Search database for current user."""
    
    # ✅ ACCESS: Static context (user_id, session_id)
    user_id = runtime.context.user_id
    session_id = runtime.context.session_id
    
    # ✅ ACCESS: Dynamic state (messages)
    messages = runtime.state.get("messages", [])
    conversation_length = len(messages)
    
    # ✅ ACCESS: Store (persistent memory)
    user_prefs = runtime.store.get(("users",), user_id)
    if user_prefs:
        search_limit = user_prefs.value.get("search_limit", 10)
    else:
        search_limit = 10
    
    return (
        f"Searched for '{query}' (limit: {search_limit})\n"
        f"User: {user_id} | Session: {session_id}\n"
        f"Conversation has {conversation_length} messages"
    )

@tool
def save_user_preference(pref_key: str, pref_value: Any, runtime: ToolRuntime[UserContext]) -> str:
    """Save user preference to store."""
    
    user_id = runtime.context.user_id
    
    # Get existing preferences
    existing = runtime.store.get(("users",), user_id)
    if existing:
        user_data = existing.value
    else:
        user_data = {}
    
    # Update preference
    user_data[pref_key] = pref_value
    runtime.store.put(("users",), user_id, user_data)
    
    return f"Saved preference: {pref_key} = {pref_value}"

# 4. Create agent with tools and context
agent = create_agent(
    model=ChatOpenAI(model="gpt-4o"),
    tools=[search_database, save_user_preference],
    context_schema=UserContext,
    store=store
)

# ============ INVOKE ============

# Request 1: User-123 के लिए
result1 = agent.invoke(
    {"messages": [{"role": "user", "content": "Search for Python tutorials"}]},
    context=UserContext(user_id="user-123", session_id="sess-001")
)

# Tool के अंदर:
# ✅ runtime.context.user_id = "user-123"
# ✅ runtime.context.session_id = "sess-001"
# ✅ runtime.state["messages"] = [HumanMessage("Search for...")]
# ✅ runtime.store.get(("users",), "user-123") = None initially

# Output: "Searched for 'Python tutorials' (limit: 10)..."

# Request 2: Same user but set preference first
agent.invoke(
    {"messages": [{"role": "user", "content": "Set my search limit to 20"}]},
    context=UserContext(user_id="user-123", session_id="sess-001")
)

# Tool save_user_preference executes:
# ✅ Stores: {"search_limit": 20} in database for user-123

# Request 3: Now search with new preference
result3 = agent.invoke(
    {"messages": [{"role": "user", "content": "Search again"}]},
    context=UserContext(user_id="user-123", session_id="sess-002")
)

# Tool के अंदर:
# ✅ runtime.context.user_id = "user-123"
# ✅ runtime.store.get(("users",), "user-123") = {"search_limit": 20}
# Output: "Searched for... (limit: 20)" ← Updated limit!




'''
# so we pass the user context to the invoking of the agent sot hawt that information can be accessibke by the tool by the tool runtime variable and it have bascilly 3 things in it : state . conext and store . Store me basically aapki persistent data hota hai jo ke we can access that 

