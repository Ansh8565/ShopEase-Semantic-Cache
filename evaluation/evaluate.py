
import sys
import os
import json
import time

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from sentence_transformers import SentenceTransformer
from cache.semantic_cache import SemanticCache

model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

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

# Load test questions
with open("data/test_questions.json", "r", encoding="utf-8") as file:
    test_questions = json.load(file)

print("FAQs loaded:", cache.index.ntotal)
print("Test questions:", len(test_questions))

# Threshold testing
thresholds = [0.75, 0.80, 0.85, 0.90, 0.95]

for threshold in thresholds:

    hits = 0
    false_hits = 0
    total_latency = 0

    for item in test_questions:

        question = item["question"]
        expected_id = item["expected_id"]

        embedding = model.encode(
            question,
            normalize_embeddings=True
        )

        start = time.perf_counter()

        vector = embedding.reshape(1, -1).astype("float32")
        scores, indices = cache.index.search(vector, 1)

        latency = (time.perf_counter() - start) * 1000
        total_latency += latency

        score = float(scores[0][0])
        idx = int(indices[0][0])

        if score >= threshold:

            if expected_id == "none":
                false_hits += 1
            else:
                matched_id = faqs[idx]["id"]

                if matched_id == expected_id:
                    hits += 1
                else:
                    false_hits += 1

    avg_latency = total_latency / len(test_questions)
    hit_rate = (hits / len(test_questions)) * 100

    print("\nThreshold:", threshold)
    print("Correct Hits:", hits)
    print("False Hits:", false_hits)
    print("Hit Rate:", round(hit_rate, 2), "%")
    print("Average Latency:", round(avg_latency, 4), "ms")
