from fastapi import FastAPI
from app.api.v1.chat import router

app = FastAPI(title="Smart Shop SaaS API")

app.include_router(router, prefix="/api/v1")

@app.get("/health")
def health():
    return {"status": "ok"}