from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import admin, auth, exercises, sessions, user, wordbank

app = FastAPI(title="English Flash Card API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(sessions.router)
app.include_router(user.router)
app.include_router(wordbank.router)
app.include_router(admin.router)
app.include_router(exercises.router)


@app.get("/health", tags=["health"])
async def health() -> dict:
    return {"status": "ok"}
