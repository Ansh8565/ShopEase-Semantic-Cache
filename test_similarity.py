
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

faq = "How can I track my order?"

questions = [
    "How do I track my parcel?",
    "Where can I check my order status?",
    "How can I track my shipment?",
    "Where is my order?",
    "Can you tell me how to track my order?"
]

faq_embedding = model.encode(
    faq,
    normalize_embeddings=True
)

for question in questions:

    question_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    similarity = np.dot(
        faq_embedding,
        question_embedding
    )

    print(question, ":", round(float(similarity), 4))
