from pathlib import Path

from task_3.retriever import keyword_top_k, retrieve_top_k
from task_3.rag import answer_with_rag
from task_3.vector_store import InMemoryVectorStore


def main() -> None:
    docs_dir = Path(__file__).resolve().parent / "docs"
    store = InMemoryVectorStore()
    indexed = store.ingest_directory(docs_dir)
    print(f"Indexed {indexed} chunks from {docs_dir.name}/")

    # Exp 1: Semantic retrieval vs keyword matching (paraphrase with minimal lexical overlap)
    q1 = "How do plants turn sunlight into sugar?"
    sem = retrieve_top_k(store, q1, k=2)
    kw = keyword_top_k(store, q1, k=2)
    print("\n[Exp 1] Semantic vs Keyword")
    print("  Semantic:", [(c.record.doc_id, round(c.score, 4)) for c in sem])
    print("  Keyword :", [(c.record.doc_id, c.score) for c in kw])

    # Exp 2: Grounded answer using retrieved context
    q2 = "How did Apollo 11 return samples and communicate?"
    res2 = answer_with_rag(store, q2, k=2, label="exp2_grounded")
    print("\n[Exp 2] Grounded RAG")
    print("  Citations:", [c.record.doc_id for c in res2.chunks])
    print("  Response :", res2.response)

    # Exp 3: Failure case (strict threshold rejects out-of-scope query instead of hallucinating)
    q3 = "What is the boiling point of liquid nitrogen at sea level?"
    res3 = answer_with_rag(store, q3, k=2, min_score=0.78, label="exp3_threshold_fail")
    print("\n[Exp 3] Retrieval Gate Failure Handling")
    print("  Top scores:", [(c.record.doc_id, round(c.score, 4)) for c in res3.chunks])
    print("  Response  :", res3.response)

    # Exp 4: Retrieval quality impact (k=1 low/wrong-topic vs k=2 relevant)
    q4 = "Which transport protocol trades reliability for lower latency?"
    low_k = answer_with_rag(store, q4, k=1, label="exp4_k1")
    good_k = answer_with_rag(store, q4, k=2, label="exp4_k2")
    print("\n[Exp 4] Retrieval Quality -> Generation Quality")
    print("  k=1 chunk   :", [(c.record.doc_id, round(c.score, 4)) for c in low_k.chunks])
    print("  k=1 response:", low_k.response)
    print("  k=2 chunks  :", [(c.record.doc_id, round(c.score, 4)) for c in good_k.chunks])
    print("  k=2 response:", good_k.response)


if __name__ == "__main__":
    main()
