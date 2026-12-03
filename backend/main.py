from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException #type:ignore
from fastapi.middleware.cors import CORSMiddleware #type:ignore

from backend.schemas import ChatRequest, ChatResponse, SourceDocument
from rag_pipeline.generation import create_rag_chain


rag_chain = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global rag_chain

    print("Initializing HR RAG pipeline...")
    rag_chain = create_rag_chain()
    print("HR RAG pipeline initialized successfully!")

    yield

    print("HR RAG backend shutting down...")


app = FastAPI(
    title="HR Policy Assistant API",
    description="RAG-based HR Policy and Employee Handbook Assistant",
    version="1.0.0",
    lifespan=lifespan
)


# Allow the Streamlit frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "HR Policy Assistant API is running!"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "rag_pipeline": rag_chain is not None
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    if rag_chain is None:
        raise HTTPException(
            status_code=503,
            detail="RAG pipeline is not initialized."
        )

    try:
        result = rag_chain.invoke(
            {"question": request.question},
            config={
                "configurable": {
                    "session_id": request.session_id
                }
            }
        )

        answer = result["answer"]

        # Extract source documents and page numbers
        sources = []

        for doc in result.get("retrieved_docs", []):

            page = doc.metadata.get(
                "page_label",
                str(doc.metadata.get("page", "Unknown"))
            )

            source = doc.metadata.get(
                "source",
                "Unknown"
            )

            source_item = SourceDocument(
                source=source,
                page=str(page)
            )

            if source_item not in sources:
                sources.append(source_item)

        return ChatResponse(
            answer=answer,
            sources=sources,
            session_id=request.session_id
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating HR response: {str(e)}"
        )
