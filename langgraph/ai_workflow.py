# so i am making a multi agent workflow where i will call the multiple agents in a sequence and each agent will do its own task and then pass the result to the next agent in the workflow
# workflow using the langraph will only tell that what agent will call and when and how the data will flow between the agents

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
import os


from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import AnyMessage
from typing_extensions import TypedDict, Annotated
import operator


class MessagesState(TypedDict):
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int


load_dotenv()


# making the tools for the multi agent workflow
@tool
def research_tool(topic: str) -> str:
    """Research facts and key points about a topic."""
    return f"Researched insights and references on '{topic}'."

@tool
def writing_tool(research_notes: str) -> str:
    """Write content based on the research notes."""
    return f"Written a structured book draft using: {research_notes}"

@tool
def publishing_tool(draft: str) -> str:
    """Publish the draft as a final book."""
    return f"Published the book successfully! Content: {draft[:50]}..."


SYSTEM_PROMPT = """
You are part of an AI workflow designed to research, write, and publish books.

There are three agents working together:
1. ResearchAgent — gathers facts, references, and insights about the topic.
2. WriterAgent — creates a detailed and well-structured draft from the research notes.
3. PublisherAgent — formats and finalizes the book for publishing.

Rules:
- Always keep information factual, coherent, and professionally written.
- Each agent should only focus on its role and trust previous agents' outputs.
- Avoid repeating content already created by another agent.
- Be concise but informative.
- Output only the relevant result needed for the next step (no explanations).

for the ResearchAgent: u can use the tool research_tool to research the topic provided by the user.
for the WriterAgent: u can use the tool writing_tool to write the book draft based on the research notes provided by the ResearchAgent.
for the PublisherAgent: u can use the tool publishing_tool to publish the final draft provided by the WriterAgent.

The user request will guide what needs to be created or published.
"""



# Configure model
model = ChatGoogleGenerativeAI(
    temperature=0,
    model="gemini-2.0-flash",
    api_key=os.getenv("GEMINI_API_KEY") 
)



# Set up memory
# checkpointer = InMemorySaver()


# need to make 3 different agents for the 3 tools

# Create research agent
Research_Agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[research_tool],
    # context_schema=Context,
    # response_format=ResponseFormat,
    # checkpointer=checkpointer,
    # store=store  # Adding persistent store to the agent
)

# Create writing agent
Writing_Agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[writing_tool],
    # context_schema=Context,
    # response_format=ResponseFormat,
    # checkpointer=checkpointer,
    # store=store  # Adding persistent store to the agent
)

# Create publishing agent
Publishing_Agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[publishing_tool],
    # context_schema=Context,
    # response_format=ResponseFormat,       
    # checkpointer=checkpointer,
    # store=store  # Adding persistent store to the agent
)

# ab apne basically 3 agent ko bana lia hai jinko aap use karke we nca make the flow using thr egraph 


graph = StateGraph(state_schema=MessagesState, end_state=END)

graph.add_node("research", Research_Agent)
graph.add_node("writer", Writing_Agent)
graph.add_node("publisher", Publishing_Agent)
graph.add_edge("research", "writer")
graph.add_edge("writer", "publisher")

# entry point
graph.set_entry_point("research")




# --- STEP 4: Setup Memory & Compile ---

memory = InMemorySaver()
app = graph.compile(checkpointer=memory)

# --- STEP 5: Run the graph with user input ---

user_input = {"topic": "research about Quantum Computing and AI and write a book on it"}

final_state = app.invoke(user_input)

print("\n✅ FINAL STATE:", final_state)

