from dataclasses import dataclass

from task_2.handler import run_task
from task_3.retriever import RetrievedChunk, retrieve_top_k
from task_3.vector_store import InMemoryVectorStore


@dataclass
class RagResult:
    query: str
    chunks: list[RetrievedChunk]
    response: dict


def answer_with_rag(
    store: InMemoryVectorStore,
    query: str,
    k: int = 2,
    min_score: float = 0.0,
    label: str = "rag_qa",
) -> RagResult:
    chunks = retrieve_top_k(store, query, k=k)
    kept = [c for c in chunks if c.score >= min_score]
    if not kept:
        return RagResult(
            query=query,
            chunks=chunks,
            response={
                "ok": False,
                "error": f"No retrieved chunks met min_score={min_score}; refusing to answer without context.",
            },
        )

    context_blocks = "\n".join(
        f"[{c.record.doc_id} | source={c.record.source} | score={c.score:.4f}] {c.record.text}"
        for c in kept
    )
    payload = f"Context:\n{context_blocks}\n\nQuestion:\n{query}"
    result = run_task("rag_qa", payload, label=label)
    return RagResult(query=query, chunks=kept, response=result)
