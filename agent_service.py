from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
import requests
import os

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore # for persistent storage
from models.schema import CommentsInput,CommentsOutput,QuotesInput,QuotesOutput
from langchain.agents.middleware import PIIMiddleware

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



# Set up memory
# checkpointer = InMemorySaver()

# Create agent
agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[getComments, getQuotes],
    # context_schema=Context,
    # response_format=ResponseFormat,
    # checkpointer=checkpointer,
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

# Helper function for FastAPI
def run_agent(user_query: str):
    """Run the agent with user query and return structured response."""
    # config = {"configurable": {"thread_id": "1"}}
    response = agent.invoke(
        {"messages": [{"role": "user", "content": user_query}]},
        # config=config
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



'''
