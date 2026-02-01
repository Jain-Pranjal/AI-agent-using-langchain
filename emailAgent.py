# so we are trying to make a email agent that will send the email on the emailid that will be provided by the user


from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool, ToolRuntime
from langchain.agents.structured_output import ToolStrategy
from pydantic import BaseModel
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore # for persistent storage
from langchain.agents.middleware import PIIMiddleware
load_dotenv()

store = InMemoryStore()


SYSTEM_PROMPT = """
So you are an email sending agent that will send the email to the recipient email id provided by the user with the subject. Your duty to send the email using the tool sendEmail. Basically u need to frame the body of the email by yourself based on the user subject that the user provide. So make sure to send the email via the appropriate tool.
Also the body of the email should be relevant to the subject that the user provide and should be concise and to the point, not more than 200 words.
At last of the email , write : "This is langchain email agent sending this email."
"""


# Configure model
model = ChatGoogleGenerativeAI(
    temperature=0,
    model="gemini-2.0-flash",
    api_key=os.getenv("GEMINI_API_KEY")
)

class EmailContext(BaseModel):
    """Define the context schema for email agent."""
    recipient_email: str
    subject: str

class ResponseFormat(BaseModel):
    """Define the structured output format for the agent's responses."""
    tool_calls: list[dict] = []
    final_response: str


@tool(args_schema=EmailContext)
def sendEmail(recipient_email: str, subject: str, runtime:ToolRuntime[EmailContext]) -> str:
    """Tool to send email to the recipient email id with subject and body."""
    # Here we will just simulate sending email by printing the details
    # In real scenario, you can integrate with an email service like SMTP, SendGrid, etc.
    print(f"Sending email to: {recipient_email}")
    print(f"Subject: {subject}")
    print(f"Body: {body}")
    return f"Email sent to {recipient_email} with subject '{subject}'."





agent = create_agent(
    model=model,
    system_prompt=SYSTEM_PROMPT,
    tools=[sendEmail],
    context_schema=EmailContext,
    response_format=ToolStrategy(BaseModel),
    checkpointer=InMemorySaver(),
    store=store,  # Adding persistent store to the agent
)


