from fastapi import FastAPI

app = FastAPI(title="Offline AI Chatbot")


@app.get("/")
def home():
    return {
        "status": "Operational",
        "message": "Offline AI Chatbot Backend is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }