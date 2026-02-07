from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from agents import compliance_agent, anomaly_agent
from llm import explain

app = FastAPI()

# Allow browser access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/event")
def handle(event: dict):
    c = compliance_agent(event)
    a = anomaly_agent(event)

    if c != "OK" or a != "Normal":
        msg = explain(f"{c}. {a}. Explain why this is dangerous.")
        return {"alert": True, "message": msg}

    return {"alert": False, "message": "All good"}
