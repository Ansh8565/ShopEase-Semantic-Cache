
from llm import generate_answer

question = "How can I contact customer support?"

context = """
FAQ 1:
Question: How can I track my order?
Answer: Go to My Orders and select Track Order.

FAQ 2:
Question: How can I cancel my order?
Answer: Visit My Orders and select Cancel Order.
"""

answer = generate_answer(question, context)

print("Question:", question)
print("AI Answer:", answer)
