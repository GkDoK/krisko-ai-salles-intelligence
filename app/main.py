from fastapi import FastAPI

app = FastAPI(title="KRISKO AI Sales Intelligence", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

from app.leads import router
app.include_router(router)

from app.scoring import router as scoring_router
app.include_router(scoring_router)
