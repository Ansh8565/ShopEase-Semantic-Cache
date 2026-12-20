
import json
import time
from database.db import log_request
from sentence_transformers import SentenceTransformer
from cache.semantic_cache import SemanticCache
from llm import generate_answer


# Load embedding model
model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

# Create semantic cache
cache = SemanticCache()

# Load saved cache entries from SQLite
cache.load_from_database(model)


# Load FAQ context
with open("data/faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

context = ""

for faq in faqs:
    context += f"""
Question: {faq["question"]}
Answer: {faq["answer"]}
"""



def answer_question(question):

    start_time = time.perf_counter()

    embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    result, score = cache.search(embedding, question)

    # CACHE HIT
    if result is not None:

        latency = (time.perf_counter() - start_time) * 1000

        print("\nCACHE HIT!")
        print("Similarity:", score)

        log_request(
            question, "HIT", score, latency, "CACHE"
        )

        return result["answer"]

    # CACHE MISS
    print("\nCACHE MISS!")
    print("Similarity:", score)

    answer = generate_answer(question, context)

    if "not available" not in answer.lower():
        cache.add(question, answer, embedding)
        print("New answer saved in cache!")

    latency = (time.perf_counter() - start_time) * 1000

    log_request(
        question, "MISS", score, latency, "OLLAMA"
    )

    print("Response time:", round(latency, 2), "ms")

    return answer


# Test chatbot
if __name__ == "__main__":

    question = input("\nAsk ShopEase: ")

    answer = answer_question(question)

    print("\nShopEase:", answer)
