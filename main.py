from ingest import load_pdf
from chunker import chunk_text
from embedder import generate_embeddings
from vectorstore import VectorStore

text = load_pdf(
    "data/sample.pdf"
)

chunks = chunk_text(
    text,
    chunk_size=500,
    overlap=100
)

embeddings = generate_embeddings(
    chunks
)

dimension = embeddings.shape[1]

store = VectorStore(
    dimension
)

store.add(
    embeddings,
    chunks
)

store.save()

print(
    f"Stored {len(chunks)} chunks"
)