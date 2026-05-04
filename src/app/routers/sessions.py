from fastapi import APIRouter

router = APIRouter(prefix="/sessions", tags=["sessions"])

PENDING = "Pending to implement: {}"


@router.get("/next")
async def get_next_session() -> dict:
    return {"message": PENDING.format("get next session")}


@router.post("")
async def start_session() -> dict:
    return {"message": PENDING.format("start session")}


@router.post("/{session_id}/activity")
async def submit_activity(session_id: str) -> dict:
    return {"message": PENDING.format("submit activity")}


@router.get("/{session_id}/results")
async def get_session_results(session_id: str) -> dict:
    return {"message": PENDING.format("session results")}
