import requests
import os
from dotenv import load_dotenv

# FORCE load .env from current directory
load_dotenv(dotenv_path=os.path.join(os.getcwd(), ".env"))
GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # <-- your Groq key

def call_llm(prompt):
    print("API HIT")
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
    )

    data = r.json()

    if "choices" not in data:
        raise Exception(data)

    return data["choices"][0]["message"]["content"]

if __name__ == "__main__":
    print("RUNNING ollama_client directly")
    print("GROQ_API_KEY =", GROQ_API_KEY)

    # test call
    try:
        res = call_llm("Say hello in one sentence")
        print("LLM RESPONSE:", res)
    except Exception as e:
        print("ERROR:", e)
