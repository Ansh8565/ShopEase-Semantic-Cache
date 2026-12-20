
from sentence_transformers import SentenceTransformer
from cache.semantic_cache import SemanticCache

model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

cache = SemanticCache()

# Load saved entries from SQLite into FAISS
cache.load_from_database(model)

print("Total entries in FAISS:", cache.index.ntotal)

# Test semantic search
question = "How can I track my order?"

embedding = model.encode(
    question,
    normalize_embeddings=True
)

result, score = cache.search(embedding, question)

if result is not None:
    print("CACHE HIT!")
    print("Matched question:", result["question"])
    print("Answer:", result["answer"])
else:
    print("CACHE MISS!")

print("Similarity:", score)
