from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from pydantic import BaseModel
from agent_service import run_agent
app=FastAPI()

class Query(BaseModel):
    userQuery: str



@app.get("/")
async def root():
    return {"message":"Hello World from FastAPI"}


@app.post("/askai")
async def ask_ai(request: Query):
    # Run agent synchronously since LangChain invoke is blocking
    answer = run_agent(request.userQuery)
    return answer["messages"][-1].content


# run agent is the service i make externally to pass the user query to the agent and get the response from it