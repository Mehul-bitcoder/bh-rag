from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Document
from typing import List, Dict

class ProductIndexer:
    def __init__(self, products: List[Dict]):
        self.products = products
        self.index = self._build_index()

    def _build_index(self):
        docs = [Document(text=str(p), metadata=p) for p in self.products]
        return VectorStoreIndex.from_documents(docs)

    def query(self, query_text: str):
        return self.index.query(query_text) 