from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])

PENDING = "Pending to implement: {}"


@router.post("/signup")
async def signup() -> dict:
    return {"message": PENDING.format("signup")}


@router.post("/login")
async def login() -> dict:
    return {"message": PENDING.format("login")}


@router.post("/logout")
async def logout() -> dict:
    return {"message": PENDING.format("logout")}


@router.get("/me")
async def me() -> dict:
    return {"message": PENDING.format("me")}
