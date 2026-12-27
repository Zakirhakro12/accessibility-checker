from app.database import SessionLocal, create_tables
from app.models.knowledge import KnowledgeChunk
from app.rag.embedder import embed
from app.rag.knowledge_loader import load_chunks
from app.repositories.knowledge_repository import replace_all

create_tables()

rows = []
for chunk in load_chunks():
    text = f"{chunk['title']} {chunk['section']} {chunk['content']}"
    rows.append(KnowledgeChunk(**chunk, embedding=embed(text)))

with SessionLocal() as db:
    replace_all(db, rows)

print(f"Saved {len(rows)} chunks.")