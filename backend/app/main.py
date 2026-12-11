from fastapi import FastAPI

app = FastAPI(title="LankaLens API")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
