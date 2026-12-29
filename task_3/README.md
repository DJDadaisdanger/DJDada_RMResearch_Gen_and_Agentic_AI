# task 3 - rag

2-layer rag using `task_2/handler.py` (`rag_qa`) and `gemini-embedding-001`. no langchain/agents.

- `docs/` - sample txt files (`apollo_mission.txt`, `photosynthesis.txt`, `tcp_vs_udp.txt`)
- `embeddings.py` - embed api wrapper
- `vector_store.py` - in-memory vectors + metadata
- `retriever.py` - cosine top-k + keyword baseline
- `rag.py` - top-k gate + calls task 2
- `main.py` - runs exps 1-4

```bash
python -m task_3.main

```

quick notes:

* embeddings = meaning vectors, not for text gen. semantic catches paraphrases; keyword misses if words differ.
* retrieval keeps huge docs out of context; too little = miss, too much = noise/overflow.
* deterministic: chunking, ids, cosine, thresholds, schema. probabilistic: vectors, llm output.
* keep retrieval separate from gen so you know if search or the model broke.
* exps: 1) semantic vs keyword, 2) grounded answer + cites, 3) threshold fail/abstain, 4) k=1 vs k=2.
