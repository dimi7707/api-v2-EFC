from fastapi import APIRouter

router = APIRouter(prefix="/exercises", tags=["exercises"])

PENDING = "Pending to implement: {}"


@router.post("/generate")
async def generate_exercise() -> dict:
    return {"message": PENDING.format("generate exercise")}
