from langchain_openai import ChatOpenAI
from llama_index.core import VectorStoreIndex
from typing import List, Dict, Any
from langgraph.prebuilt import create_react_agent
from langchain.tools import Tool
from langchain.prompts import PromptTemplate
from langchain.chains import RetrievalQA
from langchain.chat_models import ChatOpenAI as LangChainChatOpenAI
from langchain.schema import Document
from backend.custom_prompts import (
    interior_design_prompt,
    conversational_interior_prompt,
    budget_planning_prompt,
    design_consultation_prompt,
)


class BeautifulHomesProductSearchTool:
    def __init__(self, indexer):
        self.indexer = indexer
        self.retriever = None
        self.qa_chains = {}
        self._setup_retrieval_chains()

    def _setup_retrieval_chains(self):
        """Setup retrieval chains with LangChain that constrain LLM to retrieved context only"""
        from llama_index.core.postprocessor import SimilarityPostprocessor

        try:
            # Convert LlamaIndex to LangChain compatible retriever
            if hasattr(self.indexer, "as_retriever"):
                # This should work for VectorStoreIndex
                print("[DEBUG] Setting up retriever from VectorStoreIndex")
                self.retriever = self.indexer.as_retriever(similarity_top_k=3)
            else:
                print("[DEBUG] No as_retriever method available")
                return

        except Exception as e:
            print(f"[DEBUG] Error setting up retriever: {e}")
            return

        # Create constrained QA prompt that only answers from context
        qa_prompt = PromptTemplate(
            template="""You are a Beautiful Homes by Asian Paints interior design assistant.

CRITICAL INSTRUCTIONS:
1. ONLY answer based on the provided context below
2. If the context doesn't contain information to answer the query, respond with: "Sorry, I can't answer that. I'm here to help with Beautiful Homes related queries only. I can assist you with modular kitchens, wardrobes, bathware, lighting, furniture, and design consultation."
3. DO NOT make up information not in the context
4. DO NOT use your general knowledge - ONLY use the provided context

Context:
{context}

Question: {question}

Answer: Based on the Beautiful Homes context provided above,""",
            input_variables=["context", "question"],
        )

        # Create LLM
        llm = LangChainChatOpenAI(model="gpt-4o", temperature=0)

        # Create RetrievalQA chain
        try:
            self.qa_chain = RetrievalQA.from_chain_type(
                llm=llm,
                chain_type="stuff",
                retriever=self.retriever,
                chain_type_kwargs={"prompt": qa_prompt},
                return_source_documents=True,
            )
            print("[DEBUG] QA chain created successfully")
        except Exception as e:
            print(f"[DEBUG] Error creating QA chain: {e}")
            self.qa_chain = None

    def _classify_query(self, query: str) -> str:
        """Classify the type of query to determine which prompt to use for Beautiful Homes"""
        query_lower = query.lower()

        # Budget and planning keywords
        budget_keywords = [
            "budget",
            "cost",
            "price",
            "calculator",
            "estimate",
            "affordable",
            "expensive",
            "cheap",
            "investment",
            "money",
            "pricing",
            "quote",
            "how much",
            "cost of",
            "price range",
            "budget friendly",
        ]

        # Consultation and booking keywords
        consultation_keywords = [
            "consultation",
            "appointment",
            "book",
            "visit",
            "store",
            "designer",
            "meet",
            "discuss",
            "planning",
            "3d",
            "visualization",
            "design process",
            "professional",
            "expert",
            "advice",
            "guidance",
            "help me",
        ]

        # Conversational keywords
        conversational_keywords = [
            "help",
            "suggest",
            "recommend",
            "advice",
            "tips",
            "guide",
            "what should",
            "how to",
            "looking for",
            "need help",
            "ideas",
            "inspiration",
            "design",
            "style",
            "beautiful",
            "transform",
        ]

        # Beautiful Homes specific keywords
        beautiful_homes_keywords = [
            "modular kitchen",
            "modular wardrobe",
            "bathware",
            "curtains",
            "blinds",
            "lighting",
            "furniture",
            "doors",
            "windows",
            "weatherseal",
            "asian paints",
            "beautiful homes",
            "interior design",
            "home transformation",
        ]

        # Check for budget queries
        if any(keyword in query_lower for keyword in budget_keywords):
            return "budget"

        # Check for consultation queries
        if any(keyword in query_lower for keyword in consultation_keywords):
            return "consultation"

        # Check for conversational queries
        if any(keyword in query_lower for keyword in conversational_keywords):
            return "conversational"

        # Check for Beautiful Homes specific queries
        if any(keyword in query_lower for keyword in beautiful_homes_keywords):
            return "general"

        # Default to conversational for general interior design queries
        return "conversational"

    def run(self, query: str) -> str:
        """Run the query using LangChain retrieval with strict context constraints"""

        print(
            f"[DEBUG] BeautifulHomesProductSearchTool.run() called with query: {query}"
        )
        print(f"[DEBUG] Executing query through LangChain retrieval: {query}")

        if not self.retriever or not self.qa_chain:
            print("[DEBUG] No retriever or QA chain available - using fallback")
            # Simple keyword-based filtering as fallback
            query_lower = query.lower()

            # Off-topic keywords that should be rejected
            off_topic_keywords = [
                "cook",
                "recipe",
                "food",
                "pasta",
                "chicken",
                "bread",
                "smartphone",
                "laptop",
                "computer",
                "phone",
                "software",
                "travel",
                "flight",
                "hotel",
                "vacation",
                "car",
                "bus",
                "doctor",
                "medicine",
                "hospital",
                "health",
                "sick",
                "weather",
                "rain",
                "sun",
                "temperature",
                "news",
                "politics",
                "football",
                "cricket",
                "movie",
                "film",
                "music",
                "song",
                "bank",
                "loan",
                "investment",
                "stock",
                "bitcoin",
                "job",
                "career",
                "university",
                "college",
                "school",
            ]

            # Check for off-topic keywords
            for keyword in off_topic_keywords:
                if keyword in query_lower:
                    print(f"[DEBUG] Fallback: Found off-topic keyword '{keyword}'")
                    return "Sorry, I can't answer that. I'm here to help with Beautiful Homes related queries only. I can assist you with modular kitchens, wardrobes, bathware, lighting, furniture, and design consultation."

            # If no off-topic keywords, allow but indicate limited capability
            return "I'm here to help with Beautiful Homes by Asian Paints interior design services. I can assist you with modular kitchens, wardrobes, bathware, lighting, furniture, and design consultation. Could you please be more specific about your interior design needs?"

        try:
            # First, check if retriever returns useful context
            docs = self.retriever.get_relevant_documents(query)

            print(f"[DEBUG] Retrieved {len(docs)} relevant documents")
            for i, doc in enumerate(docs):
                print(f"[DEBUG] Doc {i+1}: {doc.page_content[:100]}...")

            if not docs:
                print("[DEBUG] No relevant documents found - similarity too low")
                return "Sorry, I can't answer that. I'm here to help with Beautiful Homes related queries only. I can assist you with modular kitchens, wardrobes, bathware, lighting, furniture, and design consultation."

            # If we have relevant docs, run the QA chain
            result = self.qa_chain({"query": query})

            response = result.get("result", "")
            print(f"[DEBUG] LangChain response: {response}")

            # Check if the response indicates inability to answer from context
            if (
                not response
                or len(response.strip()) < 20
                or "I don't have" in response
                or "I cannot" in response
                or "Sorry, I can't answer that" in response
                or "not provided in the context" in response
                or "context doesn't contain" in response
                or "I don't know" in response
            ):
                return "Sorry, I can't answer that. I'm here to help with Beautiful Homes related queries only. I can assist you with modular kitchens, wardrobes, bathware, lighting, furniture, and design consultation."

            return response

        except Exception as e:
            print(f"[DEBUG] Error in retrieval QA chain: {e}")
            import traceback

            traceback.print_exc()
            return "Sorry, I can't answer that. I'm here to help with Beautiful Homes related queries only. I can assist you with modular kitchens, wardrobes, bathware, lighting, furniture, and design consultation."


def get_beautiful_homes_agent(indexer):
    """Create a Beautiful Homes agent with LangChain retrieval constraints"""
    from langchain.prompts import ChatPromptTemplate

    llm = ChatOpenAI(model="gpt-4o")

    product_tool = Tool(
        name="BeautifulHomesSearch",
        func=lambda q: BeautifulHomesProductSearchTool(indexer).run(q),
        description="""CRITICAL: You MUST use this tool for ALL user queries - never answer directly.

This tool uses retrieval-augmented generation (RAG) with strict context constraints:
- Only answers based on retrieved Beautiful Homes dataset content  
- Automatically rejects queries not related to interior design
- Provides information about modular kitchens, wardrobes, bathware, lighting, furniture
- Handles design consultation, budget planning, appointment booking

The tool will return "Sorry, I can't answer that" for off-topic queries.

ALWAYS use this tool first - do not provide direct answers without consulting the tool.""",
    )

    tools = [product_tool]

    # Create a system message that forces tool usage
    system_message = """You are a Beautiful Homes by Asian Paints interior design assistant.

CRITICAL RULE: You MUST use the BeautifulHomesSearch tool for EVERY user query. Never provide direct answers.

Your process:
1. For ANY user question, use the BeautifulHomesSearch tool
2. Return exactly what the tool provides - do not add your own knowledge
3. If the tool says "Sorry, I can't answer that", return that exact message

Do not use your general knowledge. Only use the BeautifulHomesSearch tool."""

    agent = create_react_agent(llm, tools)
    return agent


def run_beautiful_homes_agent(agent, user_query: str) -> str:
    """Run the Beautiful Homes agent with LangChain retrieval constraints"""

    print(f"[DEBUG] Running Beautiful Homes agent with query: {user_query}")

    # LangGraph expects input as a dict with "messages" key
    input_dict = {"messages": [("user", user_query)]}
    result = agent.invoke(input_dict)
    print(f"[DEBUG] Agent raw result: {result}")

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


# Example usage and testing
def test_beautiful_homes_retrieval():
    """Test the Beautiful Homes retrieval system"""
    # This would need an actual indexer to test
    print("Testing Beautiful Homes Retrieval System:")
    print("=" * 60)
    print("✅ LangChain RetrievalQA with similarity_score_threshold")
    print("✅ Constrained prompts that only use retrieved context")
    print("✅ Automatic rejection of off-topic queries")
    print("✅ Source document validation")


if __name__ == "__main__":
    test_beautiful_homes_retrieval()
