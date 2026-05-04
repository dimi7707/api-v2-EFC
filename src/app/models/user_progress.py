import uuid
from datetime import date, datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class UserProgress(SQLModel, table=True):
    __tablename__ = "user_progress"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="users.id", ondelete="CASCADE", unique=True)
    total_words: int = Field(default=0)
    current_streak: int = Field(default=0)
    sessions_completed: int = Field(default=0)
    total_xp: int = Field(default=0)
    last_session_date: Optional[date] = Field(default=None)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
