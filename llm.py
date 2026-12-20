
import requests

def generate_answer(question, context):

    url = "http://localhost:11434/api/generate"

    prompt = f"""
    You are ShopEase customer support assistant.

    Answer the customer's question using ONLY the
    information provided in the FAQ context below.

    Rules:
    1. Do not invent policies or information.
    2. Do not assume anything.
    3. If the answer is not available in the context,
       say: "Sorry, this information is not available
       in our current FAQ database."
    4. Keep the answer simple and clear.

    FAQ CONTEXT:
    {context}

    CUSTOMER QUESTION:
    {question}

    ANSWER:
    """

    data = {
        "model": "llama3.2:3b",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        url,
        json=data,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return result["response"]
