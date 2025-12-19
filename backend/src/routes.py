"""
API routes for the irregular verbs practice application.
All endpoints are consolidated into a single router.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from src.repositories import AttemptRepository, ExerciseRepository
from src.schemas import (
    AttemptSubmitRequest,
    EvaluationResult,
    ExerciseCreateRequest,
    ExerciseResponse,
    ProgressSummary,
)
from src.services import get_exercise_service
from src.services.generator_interface import ExerciseService

router = APIRouter(prefix="/api")


# Repository dependency functions
def get_exercise_repository(db: Session = Depends(get_db)) -> ExerciseRepository:
    """Get exercise repository instance"""
    return ExerciseRepository(db)


def get_attempt_repository(db: Session = Depends(get_db)) -> AttemptRepository:
    """Get attempt repository instance"""
    return AttemptRepository(db)


@router.post(
    "/exercises",
    response_model=ExerciseResponse,
    tags=["exercises"],
    operation_id="create_exercise",
)
def create_exercise(
    request: ExerciseCreateRequest,
    exercise_service: ExerciseService = Depends(get_exercise_service),
    exercise_repo: ExerciseRepository = Depends(get_exercise_repository),
) -> ExerciseResponse:
    """
    Create a new exercise by generating one using the exercise service.
    """
    generated = exercise_service.generate_exercise(
        exercise_type=request.exercise_type, difficulty=request.difficulty
    )

    exercise = exercise_repo.create(
        exercise_type=request.exercise_type,
        difficulty=request.difficulty,
        prompt=generated.prompt,
        correct_answer=generated.correct_answer,
        base_verb=generated.base_verb,
        options=generated.options,
    )

    return ExerciseResponse(
        id=exercise.id,
        exercise_type=request.exercise_type,
        difficulty=exercise.difficulty,
        prompt=exercise.prompt,
        options=exercise.options,
        base_verb=exercise.base_verb,
    )


@router.post(
    "/attempt", response_model=EvaluationResult, tags=["attempts"], operation_id="submit_attempt"
)
def submit_attempt(
    request: AttemptSubmitRequest,
    exercise_service: ExerciseService = Depends(get_exercise_service),
    exercise_repo: ExerciseRepository = Depends(get_exercise_repository),
    attempt_repo: AttemptRepository = Depends(get_attempt_repository),
) -> EvaluationResult:
    """
    Submit an answer attempt for evaluation.
    """
    # Find the exercise using repository
    exercise = exercise_repo.find_by_id(request.exercise_id)

    if not exercise:
        raise HTTPException(status_code=404, detail="Exercise not found")

    # Evaluate the answer using exercise service
    evaluation = exercise_service.evaluate_answer(
        question_prompt=exercise.prompt,
        user_answer=request.user_answer,
        correct_answer=exercise.correct_answer,
        base_verb=exercise.base_verb,
    )

    # Persist the attempt using repository
    attempt = attempt_repo.create(
        exercise_id=exercise.id,
        user_answer=request.user_answer,
        is_correct=evaluation.is_correct,
        corrected_answer=evaluation.corrected_answer,
        explanation=evaluation.explanation,
    )

    # Return evaluation result with attempt ID
    return EvaluationResult(
        is_correct=evaluation.is_correct,
        corrected_answer=evaluation.corrected_answer,
        explanation=evaluation.explanation,
        attempt_id=attempt.id,
    )


@router.get(
    "/progress", response_model=ProgressSummary, tags=["progress"], operation_id="get_progress"
)
def get_progress(
    attempt_repo: AttemptRepository = Depends(get_attempt_repository),
) -> ProgressSummary:
    """
    Get user progress summary.
    """
    return attempt_repo.get_progress_summary()
