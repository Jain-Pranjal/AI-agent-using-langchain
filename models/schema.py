from pydantic import BaseModel,Field
from typing import Literal


class QuotesOutput(BaseModel):
    id: int
    quote: str
    author: str
    date: str  # ISO 8601 timestamp, e.g. "2023-09-20T08:00:00Z"
    tags: list[str] = []

class QuotesInput(BaseModel):
    id: int=Field(..., description="The ID of the quote to retrieve")

class CommentsInput(BaseModel):
    id: int=Field(..., description="The ID of the comment to retrieve")


class User(BaseModel):
    username: str
    email: str
    userid: int

class CommentsOutput(BaseModel):
    id: int
    body: str
    postId: int
    user: User
    natureOfComment: Literal["positive", "negative", "neutral"]