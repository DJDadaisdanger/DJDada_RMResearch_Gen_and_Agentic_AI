from dataclasses import dataclass
from pathlib import Path
import math

from task_3.embeddings import embed_text


@dataclass
class Record:
    doc_id: str
    source: str
    text: str
    vector: list[float]


class InMemoryVectorStore:
    def __init__(self) -> None:
        self.records: list[Record] = []

    def add(self, doc_id: str, source: str, text: str, vector: list[float]) -> None:
        self.records.append(Record(doc_id=doc_id, source=source, text=text, vector=vector))

    def ingest_directory(self, docs_dir: Path) -> int:
        count = 0
        for path in sorted(docs_dir.glob("*.txt")):
            lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
            for idx, chunk in enumerate(lines, start=1):
                doc_id = f"{path.stem}#{idx}"
                vec = embed_text(chunk, task_type="RETRIEVAL_DOCUMENT")
                self.add(doc_id=doc_id, source=path.name, text=chunk, vector=vec)
                count += 1
        return count


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)
