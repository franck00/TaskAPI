from fastapi import FastAPI

app = FastAPI(title="TaskAPI", version="0.1.0")

@app.get("/health", tags=["Health"])
def read_health():
    """Check the health of the API."""
    return {"status": "ok"}
