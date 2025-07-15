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

---

# 🚀 How to Start the Project

## 1. Clone the Repository

```sh
git clone https://github.com/Mehul-Nair/smart-ai-assist.git
cd smart-ai-assist
```

## 2. Backend Setup

### a. Navigate to the backend folder

```sh
cd backend
```

### b. Create and activate a virtual environment

- **Windows:**
  ```sh
  python -m venv venv
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```sh
  python3 -m venv venv
  source venv/bin/activate
  ```

### c. Install Python dependencies

```sh
pip install -r requirements.txt
```

### d. Set up environment variables

- Copy `.env.example` to `.env` and fill in your OpenAI API key and any other secrets:
  ```sh
  cp ../config/.env.example .env
  # Edit .env and add your keys
  ```

### e. (Optional) Add your data files

- Place your product data (PDF, CSV, Excel, Markdown, JSON, etc.) in:
  ```
  backend/data_sources/
  ```
  You can use subfolders as needed.

### f. Build the vector index

- Run the build script to generate embeddings and index your data:
  ```sh
  python build_index.py
  ```

### g. Start the FastAPI backend

- From the `backend` directory:
  ```sh
  uvicorn main:app --reload
  ```
- The API will be available at [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 3. Frontend Setup

### a. Navigate to the frontend folder

```sh
cd ../frontend
```

### b. Install Node.js dependencies

```sh
npm install
```

### c. Start the React app

```sh
npm start
```

- The app will open at [http://localhost:3000](http://localhost:3000)

---

## 4. Using the App

- Open [http://localhost:3000](http://localhost:3000) in your browser.
- Chat with the assistant! It will use your indexed product data to answer queries and suggest products.

---

## 5. (Optional) Pushing Changes to GitHub

- After making changes, from the project root:
  ```sh
  git add .
  git commit -m "Describe your changes"
  git push
  ```

---

## 6. Troubleshooting

- **If you add new data files:** Re-run `python build_index.py` to update the index.
- **If you change environment variables:** Restart the backend server.
- **If you see CORS errors:** Make sure both frontend and backend are running on the correct ports and CORS is enabled in FastAPI.

---

## 7. Summary Table

| Step           | Command/Action                                   |
| -------------- | ------------------------------------------------ |
| Clone repo     | `git clone ...`                                  |
| Backend venv   | `python -m venv venv && venv\\Scripts\\activate` |
| Backend deps   | `pip install -r requirements.txt`                |
| Set .env       | `cp ../config/.env.example .env`                 |
| Add data       | Place files in `backend/data_sources/`           |
| Build index    | `python build_index.py`                          |
| Start backend  | `uvicorn main:app --reload`                      |
| Frontend deps  | `npm install` (in `frontend/`)                   |
| Start frontend | `npm start` (in `frontend/`)                     |
