
from rich.console import Console

from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch


# Example usage
if __name__ == "__main__":
    console = Console()
    #docs = load_all_documents("data")
    #store = FaissVectorStore("faiss_store")
    #store.build_from_documents(docs)
    #store.load()
    #console.print(store.query("What is attention mechanism?", top_k=3))
    rag_search = RAGSearch()
    query = input("Enter your query: ")
    summary = rag_search.search_and_summarize(query, top_k=3)
    console.print(summary)
