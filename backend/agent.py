from langchain_openai import ChatOpenAI
from llama_index.core import VectorStoreIndex
from llama_index.core.schema import Document
from typing import List, Dict
from langgraph.prebuilt import create_react_agent
from langchain.tools import Tool


# Tool for product search using LlamaIndex
class ProductSearchTool:
    def __init__(self, indexer):
        self.indexer = indexer

    def run(self, query: str) -> str:
        # Check if it's a VectorStoreIndex (from data_sources) or ProductIndexer (from JSON)
        if hasattr(self.indexer, "as_query_engine"):
            # It's a VectorStoreIndex from data_sources
            query_engine = self.indexer.as_query_engine()
            results = query_engine.query(query)
        else:
            # It's the old ProductIndexer
            results = self.indexer.query(query)

        if hasattr(results, "response"):
            return results.response
        return str(results)


def get_agent(indexer):
    llm = ChatOpenAI(model="gpt-4o")
    product_tool = Tool(
        name="ProductSearch",
        func=lambda q: ProductSearchTool(indexer).run(q),
        description="Useful for searching and suggesting products from the catalog based on user needs.",
    )
    tools = [product_tool]
    agent = create_react_agent(llm, tools)
    return agent


def run_agent(agent, user_query: str) -> str:
    # LangGraph expects input as a dict with "messages" key
    input_dict = {"messages": [("user", user_query)]}
    result = agent.invoke(input_dict)
    print("Agent raw result:", result)

    # Extract the final message from the result
    if isinstance(result, dict) and "messages" in result:
        messages = result["messages"]
        if messages:
            # Get the last message content
            last_message = messages[-1]
            if hasattr(last_message, "content"):
                return last_message.content
            elif isinstance(last_message, tuple) and len(last_message) > 1:
                return str(last_message[1])
            else:
                return str(last_message)

    return str(result)
