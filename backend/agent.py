from langchain.llms import OpenAI
from langchain.agents import initialize_agent, Tool
from langchain.prompts import PromptTemplate
from backend.llama_indexer import ProductIndexer
from typing import List, Dict

# Tool for product search using LlamaIndex
class ProductSearchTool:
    def __init__(self, product_indexer: ProductIndexer):
        self.product_indexer = product_indexer

    def run(self, query: str) -> str:
        # Query LlamaIndex for relevant products
        results = self.product_indexer.query(query)
        # Format results for display
        if hasattr(results, 'response'):
            return results.response
        return str(results)

def get_agent(product_indexer: ProductIndexer):
    llm = OpenAI(model_name="gpt-4o")
    product_tool = Tool(
        name="ProductSearch",
        func=lambda q: ProductSearchTool(product_indexer).run(q),
        description="Useful for searching and suggesting products from the catalog based on user needs."
    )
    tools = [product_tool]
    agent = initialize_agent(
        tools,
        llm,
        agent="zero-shot-react-description",
        verbose=True
    )
    return agent

def run_agent(agent, user_query: str) -> str:
    # Run the agent with the user query and return the response
    return agent.run(user_query) 