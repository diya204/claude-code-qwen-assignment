import requests

url = "http://localhost:11434/api/generate"

prompt = input("Enter your question: ")

payload = {
    "model": "qwen3",   # ✅ सही model name
    "prompt": prompt,
    "stream": False
}

response = requests.post(url, json=payload)
result = response.json()

print("\nFull Result:\n", result)   # Debugging line

if "response" in result:
    print("\nModel Response:\n")
    print(result["response"])
else:
    print("\nError:\n")
    print(result)
