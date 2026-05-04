import uuid
from datetime import datetime
from typing import Any, Optional

from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import JSONB
from sqlmodel import Field, SQLModel


class Activity(SQLModel, table=True):
    __tablename__ = "activity"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    session_id: uuid.UUID = Field(foreign_key="learning_session.id", ondelete="CASCADE", index=True)
    wordbank_id: uuid.UUID = Field(foreign_key="wordbank.id", ondelete="CASCADE")
    type: str = Field(max_length=50)
    exercise: Any = Field(sa_column=Column(JSONB, nullable=False))
    user_answer: Optional[str] = Field(default=None)
    is_correct: Optional[bool] = Field(default=None)
    feedback: Optional[str] = Field(default=None)
    completed_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
