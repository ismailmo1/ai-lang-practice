from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import JSON, CheckConstraint, ForeignKey, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base
from src.services.generator_interface import Difficulty, ExerciseType


class Exercise(Base):
    """Exercise model for storing generated exercises"""

    __tablename__ = "exercises"

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    created_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(UTC))
    exercise_type: Mapped[ExerciseType]
    difficulty: Mapped[Difficulty]
    prompt: Mapped[str] = mapped_column(Text)
    correct_answer: Mapped[str]
    base_verb: Mapped[str]
    options: Mapped[list[str] | None] = mapped_column(JSON)

    attempts: Mapped[list["Attempt"]] = relationship(back_populates="exercise")

    __table_args__ = (
        CheckConstraint(
            "exercise_type != 'multiple_choice' OR options IS NOT NULL",
            name="check_multiple_choice_has_options",
        ),
    )


class Attempt(Base):
    """Attempt model for storing user answers"""

    __tablename__ = "attempts"

    id: Mapped[UUID] = mapped_column(Uuid, primary_key=True, default=uuid4)
    created_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(UTC))
    exercise_id: Mapped[UUID] = mapped_column(ForeignKey("exercises.id"))
    user_answer: Mapped[str] = mapped_column(Text)
    is_correct: Mapped[bool]
    corrected_answer: Mapped[str]
    explanation: Mapped[str | None] = mapped_column(Text)

    exercise: Mapped["Exercise"] = relationship(back_populates="attempts")
