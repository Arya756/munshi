from fastapi import FastAPI

app = FastAPI(title="Munshi")


@app.get("/health")
def health():
    return {"status": "ok"}
