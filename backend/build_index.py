import os
from pathlib import Path
from llama_index.core import SimpleDirectoryReader
from llama_index.core import VectorStoreIndex

data_dir = Path(__file__).parent / "data_sources"
index_dir = Path(__file__).parent / "storage"

def main():
    print("Loading documents recursively with SimpleDirectoryReader...")
    docs = SimpleDirectoryReader(str(data_dir), recursive=True).load_data()
    print(f"Loaded {len(docs)} documents. Building index...")
    index = VectorStoreIndex.from_documents(docs)
    index.storage_context.persist(str(index_dir))
    print(f"Index built and saved to {index_dir}")

if __name__ == "__main__":
    main() 