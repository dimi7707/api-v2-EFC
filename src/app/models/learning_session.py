import uuid
from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class LearningSession(SQLModel, table=True):
    __tablename__ = "learning_session"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="users.id", ondelete="CASCADE", index=True)
    cohort_id: int
    session_type: str = Field(max_length=50)
    completed_at: Optional[datetime] = Field(default=None)
    accuracy: Optional[float] = Field(default=None)
    xp_earned: int = Field(default=0)
    created_at: datetime = Field(default_factory=datetime.utcnow)
