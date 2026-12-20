
from sentence_transformers import SentenceTransformer

# Load multilingual model
model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")

# Sample questions
questions = [
    "Where is my order?",
    "Mera order kahan hai?",
    "What is the weather today?"
]

# Convert questions into embeddings
embeddings = model.encode(
    questions,
    normalize_embeddings=True
)

print("Embeddings generated successfully!")
print("Shape:", embeddings.shape)

# Compare first two questions
similarity = embeddings[0] @ embeddings[1]

print("Similarity:", similarity)
