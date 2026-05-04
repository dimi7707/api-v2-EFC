import uuid
from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class UserWord(SQLModel, table=True):
    __tablename__ = "userword"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="users.id", ondelete="CASCADE", index=True)
    wordbank_id: uuid.UUID = Field(foreign_key="wordbank.id", ondelete="CASCADE")
    cohort_id: int
    status: str = Field(default="new", max_length=50)
    learning_session_completed: bool = Field(default=False)
    reinforcement_session_completed: bool = Field(default=False)
    last_reviewed_at: Optional[datetime] = Field(default=None)
    accuracy: Optional[float] = Field(default=None)
    attempts: int = Field(default=0)
    correct_answers: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
