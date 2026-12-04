from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agent import ask_agent

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "RAG Web Search Assistant is running successfully!"
    }
# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request model
class QueryRequest(BaseModel):
    query: str


# POST API endpoint
@app.post("/ask")
def ask_question(request: QueryRequest):

    response = ask_agent(request.query)

    return {
        "query": request.query,
        "response": response
    }