from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from graph import graph
from schemas import ChatRequest, ChatResponse


app = FastAPI(
    title="LangGraph Groq Support Agent",
    version="1.0.0"
)


STATIC_DIR = Path(__file__).resolve().parent / "static"


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Query cannot be empty"
        )

    try:

        result = graph.invoke({
            "query": request.query,
            "category": "",
            "response": ""
        })

        return ChatResponse(
            query=result["query"],
            category=result["category"],
            response=result["response"]
        )

    except Exception as e:

        print("Error:", e)

        raise HTTPException(
            status_code=500,
            detail="Failed to process query"
        )