
from sentence_transformers import SentenceTransformer
from cache.semantic_cache import SemanticCache
import json

model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

cache = SemanticCache()

# Load all FAQs
with open("data/faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

# Add FAQs to cache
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

# Search a new question
new_question = "Where can I check my order status?"

new_embedding = model.encode(
    new_question,
    normalize_embeddings=True
)

result, score = cache.search(new_embedding)

print("Similarity:", score)

if result is not None:
    print("CACHE HIT!")
    print("Matched FAQ:", result["question"])
    print("Answer:", result["answer"])
else:
    print("CACHE MISS!")
