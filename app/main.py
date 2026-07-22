from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models import RankRequest
from app.ranker import rank

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/rank")
def ranking(data: RankRequest):
    return rank(
        data.query,
        data.candidates
    )