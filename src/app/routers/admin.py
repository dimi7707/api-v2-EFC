from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])

PENDING = "Pending to implement: {}"


@router.post("/approve-user/{user_id}")
async def approve_user(user_id: str) -> dict:
    return {"message": PENDING.format("approve user")}


@router.post("/wordbank/seed")
async def seed_wordbank() -> dict:
    return {"message": PENDING.format("seed wordbank")}


@router.get("/users")
async def list_users() -> dict:
    return {"message": PENDING.format("list pending users")}
