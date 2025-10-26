import os, requests, json

api_key = os.getenv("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")
print("Loaded key:", api_key[:10] + "..." if api_key else "Not Found")

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
data = {
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Hello from test"}]
}

r = requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data)
print("Status code:", r.status_code)
print("Response:", r.text)
