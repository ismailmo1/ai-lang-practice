"""
Repository for Exercise model operations.
Abstracts all database operations for exercises.
"""

from uuid import UUID

from sqlalchemy.orm import Session

from src.models import Exercise
from src.services.generator_interface import ExerciseType


class ExerciseRepository:
    """Repository for managing exercise persistence"""

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        exercise_type: ExerciseType,
        difficulty: int,
        prompt: str,
        correct_answer: str,
        base_verb: str,
        options: list[str] | None = None,
    ) -> Exercise:
        """
        Create and persist a new exercise.

        Args:
            exercise_type: Type of exercise
            difficulty: Difficulty level (1-3)
            prompt: Exercise prompt text
            correct_answer: The correct answer
            base_verb: Base form of the verb
            options: Multiple choice options (optional)

        Returns:
            Created exercise instance
        """
        exercise = Exercise(
            exercise_type=exercise_type.value,
            difficulty=difficulty,
            prompt=prompt,
            correct_answer=correct_answer,
            base_verb=base_verb,
            options=options,
        )

        self.db.add(exercise)
        self.db.commit()
        self.db.refresh(exercise)

        return exercise

    def find_by_id(self, exercise_id: UUID) -> Exercise | None:
        """
        Find an exercise by ID.

        Args:
            exercise_id: The exercise ID to search for

        Returns:
            Exercise if found, None otherwise
        """
        return self.db.query(Exercise).filter(Exercise.id == exercise_id).first()
