from fastapi import FastAPI

app = FastAPI(title="KRISKO AI Sales Intelligence", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

from app.leads import router
app.include_router(router)

from app.scoring import router as scoring_router
app.include_router(scoring_router)

from app.analysis import router as analysis_router
app.include_router(analysis_router)

from app.drafts import router as drafts_router
app.include_router(drafts_router)
