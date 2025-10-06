"""
RAG brain: retrieve → generate. Stable response shape.
"""

from datetime import datetime
from typing import Dict, Any
from rag.retrieve import Retriever
from rag.generate import generate_answer

# Global retriever instance for reuse (singleton pattern)
_retriever = None

def get_retriever():
    """
    Returns a singleton Retriever instance.
    Ensures only one retriever object is created and reused.
    """
    global _retriever
    if _retriever is None:
        _retriever = Retriever()
    return _retriever


def answer(query: str, k: int = 4, provider: str = "azure") -> Dict[str, Any]:
    """
    Main RAG pipeline:
    1. Retrieve top-k context chunks for the given query.
    2. If retrieval confidence is high enough, generate an answer.
    3. Return structured response with answer, metadata, and contexts.
    """
    retriever = get_retriever()
    contexts = retriever.search(query, k=k)

    # Guardrail: if evidence is too weak, avoid hallucination
    if not contexts or float(contexts[0].get("score", 0.0)) < 0.55:
        return {
            "answer": "I couldn’t find a reliable answer in the provided documents.",
            "contexts": [{k: v for k, v in c.items() if k != "text"} for c in contexts],
            "meta": {
                "k": k,
                "provider": provider,
                "generated_at": datetime.utcnow().isoformat() + "Z"
            }
        }

    # Generate the answer using the retrieved context
    text = generate_answer(query, contexts, provider=provider)
    return {
        "answer": text,
        "contexts": [{k: v for k, v in c.items() if k != "text"} for c in contexts],
        "meta": {
            "k": k,
            "provider": provider,
            "generated_at": datetime.utcnow().isoformat() + "Z"
        }
    }
