import requests, os
API_KEY = os.environ.get("GROQ_API_KEY")
URL = "https://api.groq.com/openai/v1/chat/completions"
print("=== JARVIS FINAL ===")
print("JARVIS: Hello Haze. Ask me anything.")
while True:
    q = input("\nHAZE: ")
    if q.lower() == "bye":
        print("JARVIS: Jarvis out.")
        break
    data = {"model": "openai/gpt-oss-20b", "messages": [{"role": "system", "content": "You are JARVIS, Haze's personal AI. Smart, funny, loyal, call him Haze. Keep answers short."}, {"role": "user", "content": q}]}
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    r = requests.post(URL, json=data, headers=headers, timeout=20)
    j = r.json()
    if "choices" not in j:
        print(f"\nJARVIS: Error: {j}")
        continue
    print(f"\nJARVIS: {j['choices'][0]['message']['content']}")
