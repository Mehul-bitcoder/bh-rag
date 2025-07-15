from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from backend.agent import get_agent, run_agent
from llama_index.core import StorageContext, load_index_from_storage
from pathlib import Path
import os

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


# Load index from storage instead of JSON products
INDEX_DIR = Path(__file__).parent / "storage"

if os.path.exists(INDEX_DIR):
    print(f"Loading index from {INDEX_DIR}")
    storage_context = StorageContext.from_defaults(persist_dir=str(INDEX_DIR))
    index = load_index_from_storage(storage_context)
    agent = get_agent(index)
    print("Agent initialized with indexed data from data_sources/")
else:
    print(f"No index found at {INDEX_DIR}. Please run 'python build_index.py' first.")
    # Fallback to JSON products for now
    from backend.data_ingestion import fetch_products_from_magento_api
    from backend.llama_indexer import ProductIndexer

    products = fetch_products_from_magento_api()
    product_indexer = ProductIndexer(products)
    agent = get_agent(product_indexer)
    print("Agent initialized with fallback JSON products")


@app.get("/")
def read_root():
    return {"message": "Smart AI Shopping Assistant API"}


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    print("[DEBUG] Received /chat request:", req.message)
    print("[DEBUG] About to call agent...")
    response = run_agent(agent, req.message)
    print("[DEBUG] Agent response:", response)
    return {"response": response}
