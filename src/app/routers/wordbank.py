from fastapi import APIRouter

router = APIRouter(prefix="/wordbank", tags=["wordbank"])

PENDING = "Pending to implement: {}"


@router.get("")
async def get_wordbank() -> dict:
    return {"message": PENDING.format("get wordbank")}


@router.get("/{word_id}")
async def get_word(word_id: str) -> dict:
    return {"message": PENDING.format("get word detail")}
