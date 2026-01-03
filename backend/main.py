from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from services.price_service import get_prices_from_all_sites

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "Backend running"}

@app.get("/search")
def search_product(query: str):
    """
    DO NOT touch prices here.
    price_service already handles everything safely.
    """
    return get_prices_from_all_sites(query)
