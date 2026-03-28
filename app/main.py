from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import backtest

app = FastAPI(title="Backtest API", version="1.0.0")

# Allow calls from external web/Streamlit frontends
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


app.include_router(backtest.router)


# For local run: `uvicorn app.main:app --reload`
