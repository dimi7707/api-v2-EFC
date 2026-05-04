import uuid
from datetime import datetime
from typing import Any, Optional

from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import JSONB
from sqlmodel import Field, SQLModel


class Wordbank(SQLModel, table=True):
    __tablename__ = "wordbank"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    english_word: str = Field(max_length=100, unique=True, index=True)
    spanish_translations: Any = Field(sa_column=Column(JSONB, nullable=False))
    note: Optional[str] = Field(default=None, max_length=500)
    audio_url: Optional[str] = Field(default=None)
    audio_generated_at: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
