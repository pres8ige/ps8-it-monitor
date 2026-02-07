import requests

LLM_URL = "http://host.docker.internal:12434/engines/llama.cpp/v1/chat/completions"
MODEL = "ai/gemma3n:latest"

def explain(text):
    try:
        payload = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": "You are an IT compliance and cybersecurity analyst."},
                {"role": "user", "content": text}
            ]
        }

        r = requests.post(LLM_URL, json=payload, timeout=120)

        print("LLM raw:", r.text)

        data = r.json()
        return data["choices"][0]["message"]["content"]

    except Exception as e:
        return f"LLM failure: {str(e)}"
