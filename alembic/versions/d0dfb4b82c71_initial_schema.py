"""initial schema

Revision ID: d0dfb4b82c71
Revises:
Create Date: 2026-05-02 14:01:11.040587

"""
from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects.postgresql import JSONB, UUID


revision: str = "d0dfb4b82c71"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column("email", sa.String(255), nullable=False, unique=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("password_hash", sa.String(), nullable=False),
        sa.Column("is_approved", sa.Boolean(), nullable=False, server_default="false"),
        sa.Column("current_cohort_id", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("idx_users_email", "users", ["email"])

    op.create_table(
        "wordbank",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column("english_word", sa.String(100), nullable=False, unique=True),
        sa.Column("spanish_translations", JSONB(), nullable=False),
        sa.Column("note", sa.String(500), nullable=True),
        sa.Column("audio_url", sa.Text(), nullable=True),
        sa.Column("audio_generated_at", sa.DateTime(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("idx_wordbank_english", "wordbank", ["english_word"])

    op.create_table(
        "userword",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("wordbank_id", UUID(as_uuid=True), sa.ForeignKey("wordbank.id", ondelete="CASCADE"), nullable=False),
        sa.Column("cohort_id", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(50), nullable=False, server_default="new"),
        sa.Column("learning_session_completed", sa.Boolean(), nullable=False, server_default="false"),
        sa.Column("reinforcement_session_completed", sa.Boolean(), nullable=False, server_default="false"),
        sa.Column("last_reviewed_at", sa.DateTime(), nullable=True),
        sa.Column("accuracy", sa.Float(), nullable=True),
        sa.Column("attempts", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("correct_answers", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint("user_id", "wordbank_id", name="uq_userword_user_word"),
    )
    op.create_index("idx_userword_user_cohort", "userword", ["user_id", "cohort_id", "status"])

    op.create_table(
        "learning_session",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("cohort_id", sa.Integer(), nullable=False),
        sa.Column("session_type", sa.String(50), nullable=False),
        sa.Column("completed_at", sa.DateTime(), nullable=True),
        sa.Column("accuracy", sa.Float(), nullable=True),
        sa.Column("xp_earned", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("idx_learning_session_user", "learning_session", ["user_id"])

    op.create_table(
        "activity",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column("session_id", UUID(as_uuid=True), sa.ForeignKey("learning_session.id", ondelete="CASCADE"), nullable=False),
        sa.Column("wordbank_id", UUID(as_uuid=True), sa.ForeignKey("wordbank.id", ondelete="CASCADE"), nullable=False),
        sa.Column("type", sa.String(50), nullable=False),
        sa.Column("exercise", JSONB(), nullable=False),
        sa.Column("user_answer", sa.String(), nullable=True),
        sa.Column("is_correct", sa.Boolean(), nullable=True),
        sa.Column("feedback", sa.String(), nullable=True),
        sa.Column("completed_at", sa.DateTime(), nullable=True),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )
    op.create_index("idx_activity_session", "activity", ["session_id"])

    op.create_table(
        "user_progress",
        sa.Column("id", UUID(as_uuid=True), primary_key=True),
        sa.Column("user_id", UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True),
        sa.Column("total_words", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("current_streak", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("sessions_completed", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("total_xp", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("last_session_date", sa.Date(), nullable=True),
        sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )


def downgrade() -> None:
    op.drop_table("user_progress")
    op.drop_table("activity")
    op.drop_table("learning_session")
    op.drop_table("userword")
    op.drop_table("wordbank")
    op.drop_table("users")
