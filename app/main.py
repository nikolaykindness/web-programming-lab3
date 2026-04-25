from fastapi import FastAPI
from app.api.router import router as books_router
from app.auth.router import router as auth_router
from app.config import DATABASE_URL

app = FastAPI(title="Уголок читателя", version="2.0.0")

app.include_router(books_router)
app.include_router(auth_router)

print(f"Using database: {DATABASE_URL}")  # увидишь URL в терминале при старте