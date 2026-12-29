import re
from dataclasses import dataclass

from task_3.embeddings import embed_text
from task_3.vector_store import InMemoryVectorStore, Record, cosine_similarity


@dataclass
class RetrievedChunk:
    record: Record
    score: float


def retrieve_top_k(store: InMemoryVectorStore, query: str, k: int = 2) -> list[RetrievedChunk]:
    q_vec = embed_text(query, task_type="RETRIEVAL_QUERY")
    scored = [RetrievedChunk(record=rec, score=cosine_similarity(q_vec, rec.vector)) for rec in store.records]
    scored.sort(key=lambda item: item.score, reverse=True)
    return scored[:k]


def keyword_top_k(store: InMemoryVectorStore, query: str, k: int = 2) -> list[RetrievedChunk]:
    tokens = set(re.findall(r"[a-z0-9]+", query.lower()))
    scored = []
    for rec in store.records:
        rec_tokens = set(re.findall(r"[a-z0-9]+", rec.text.lower()))
        overlap = len(tokens & rec_tokens)
        scored.append(RetrievedChunk(record=rec, score=float(overlap)))
    scored.sort(key=lambda item: item.score, reverse=True)
    return scored[:k]
