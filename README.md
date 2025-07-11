# Smart AI Shopping Assistant

A chat-based AI assistant for e-commerce (Magento) that helps users find the right products using natural language queries.

## Features

- Conversational product search (goal-based, vague queries)
- Follow-up question generation
- Integration with Magento product data (JSON or API)
- In-memory indexing with LlamaIndex (no vector DB)
- Reasoning and tool orchestration with LangChain
- FastAPI backend (CLI or API usage)

## Tech Stack

- Python 3.10+
- FastAPI
- OpenAI GPT-4o
- LlamaIndex
- LangChain

## Getting Started

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add your product catalog as JSON or configure Magento API access
4. Run the FastAPI server: `uvicorn backend.main:app --reload`

## Project Structure

- `backend/` - FastAPI app, core logic, agent, and data ingestion
- `data/` - Product catalog JSON, mock API responses
- `config/` - Config files (API keys, settings)

## Example Usage

- Query: "I want a phone under ₹30k for making reels"
- Response: AI suggests products, asks clarifying questions if needed
