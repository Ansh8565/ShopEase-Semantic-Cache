
import requests

url = "http://localhost:11434/api/generate"

data = {
    "model": "llama3.2:3b",
    "prompt": "What is the return policy of an online shopping website?",
    "stream": False
}

response = requests.post(url, json=data)

result = response.json()

print("AI Response:")
print(result["response"])
