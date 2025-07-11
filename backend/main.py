from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from backend.data_ingestion import fetch_products_from_magento_api
from backend.llama_indexer import ProductIndexer
from backend.agent import get_agent, run_agent

app = FastAPI()

# Allow frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For dev only! Restrict in prod.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

# Load product data and initialize RAG pipeline at startup
products = fetch_products_from_magento_api()
product_indexer = ProductIndexer(products)
agent = get_agent(product_indexer)

@app.get("/")
def read_root():
    return {"message": "Smart AI Shopping Assistant API"}

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    # Use the RAG pipeline and agent to answer the query
    response = run_agent(agent, req.message)
    return {"response": response} 