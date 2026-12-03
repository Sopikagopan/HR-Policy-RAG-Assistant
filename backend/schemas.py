from pydantic import BaseModel, Field #type:ignore


class ChatRequest(BaseModel):
    question: str = Field(..., min_length=1)
    session_id: str = Field(..., min_length=1)


class SourceDocument(BaseModel):
    source: str
    page: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[SourceDocument]
    session_id: str
