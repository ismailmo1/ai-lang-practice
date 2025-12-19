from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from src.services.generator_interface import Difficulty, ExerciseType

# Exercise schemas


class ExerciseCreateRequest(BaseModel):
    """Request to create a new exercise"""

    difficulty: Difficulty
    exercise_type: ExerciseType


class ExerciseResponse(BaseModel):
    """Exercise response sent to the frontend"""

    id: UUID
    exercise_type: ExerciseType
    difficulty: Difficulty
    prompt: str
    base_verb: str
    options: list[str] | None = None

    model_config = ConfigDict(from_attributes=True)


# Attempt schema
class AttemptSubmitRequest(BaseModel):
    """Request to submit an answer attempt"""

    exercise_id: UUID
    user_answer: str = Field(min_length=1, description="User's answer")


# Evaluation schemas
class EvaluationResult(BaseModel):
    """Result of evaluating a user's answer"""

    is_correct: bool
    corrected_answer: str
    explanation: str | None = None
    attempt_id: UUID


# Progress schemas
class DifficultyStats(BaseModel):
    """Statistics for a specific difficulty level"""

    difficulty: Difficulty
    total_attempts: int
    correct_answers: int
    success_rate: float


class ProgressSummary(BaseModel):
    """Overall progress summary"""

    total_attempts: int
    correct_answers: int
    overall_success_rate: float
    by_difficulty: list[DifficultyStats]
