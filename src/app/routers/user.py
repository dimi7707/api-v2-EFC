from fastapi import APIRouter

router = APIRouter(prefix="/user", tags=["user"])

PENDING = "Pending to implement: {}"


@router.get("/progress")
async def get_progress() -> dict:
    return {"message": PENDING.format("user progress dashboard")}


@router.get("/stats")
async def get_stats() -> dict:
    return {"message": PENDING.format("user stats")}


@router.get("/cohorts")
async def get_cohorts() -> dict:
    return {"message": PENDING.format("user cohorts")}
