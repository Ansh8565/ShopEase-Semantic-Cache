
from sentence_transformers import SentenceTransformer
from cache.semantic_cache import SemanticCache
import json

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
cache = SemanticCache()

# Load FAQs
with open("data/faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

for faq in faqs:
    embedding = model.encode(
        faq["question"],
        normalize_embeddings=True
    )
    cache.add(
    faq["question"],
    faq["answer"],
    embedding,
    source="FAQ",
    save_to_db=False
)

# Test question
question = "Can I not cancel my order?"

embedding = model.encode(
    question,
    normalize_embeddings=True
)

result, score = cache.search(embedding, question)

if result is not None:
    print("CACHE HIT!")
    print("Answer:", result["answer"])
else:
    print("CACHE MISS!")
    print("Negation detected or no matching answer.")

print("Similarity:", score)
