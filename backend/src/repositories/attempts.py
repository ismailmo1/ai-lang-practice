"""
Repository for Attempt model operations.
Abstracts all database operations for attempts and progress tracking.
"""

from uuid import UUID

from sqlalchemy import case, func
from sqlalchemy.orm import Session

from src.models import Attempt, Exercise
from src.schemas import DifficultyStats, ProgressSummary
from src.services.generator_interface import Difficulty


class AttemptRepository:
    """Repository for managing attempt persistence and progress statistics"""

    def __init__(self, db: Session):
        self.db = db

    def create(
        self,
        exercise_id: UUID,
        user_answer: str,
        is_correct: bool,
        corrected_answer: str,
        explanation: str | None = None,
    ) -> Attempt:
        """
        Create and persist a new attempt.

        Args:
            exercise_id: ID of the exercise being attempted
            user_answer: User's submitted answer
            is_correct: Whether the answer was correct
            corrected_answer: The correct answer
            explanation: Explanation of the evaluation (optional)

        Returns:
            Created attempt instance
        """
        attempt = Attempt(
            exercise_id=exercise_id,
            user_answer=user_answer,
            is_correct=is_correct,
            corrected_answer=corrected_answer,
            explanation=explanation,
        )

        self.db.add(attempt)
        self.db.commit()
        self.db.refresh(attempt)

        return attempt

    def get_progress_summary(self) -> ProgressSummary:
        """
        Get comprehensive progress statistics.

        Returns:
            Progress summary with overall stats and per-difficulty breakdown
        """
        # Get overall stats
        overall_result = self.db.query(
            func.count(Attempt.id).label("total"),
            func.sum(case((Attempt.is_correct, 1), else_=0)).label("correct"),
        ).first()

        if overall_result is None:
            total_attempts = 0
            correct_answers = 0
        else:
            total_attempts = overall_result.total or 0
            correct_answers = int(overall_result.correct or 0)

        overall_success_rate = (
            (correct_answers / total_attempts * 100) if total_attempts > 0 else 0.0
        )

        # Get stats by difficulty
        difficulty_result = (
            self.db.query(
                Exercise.difficulty,
                func.count(Attempt.id).label("total"),
                func.sum(case((Attempt.is_correct, 1), else_=0)).label("correct"),
            )
            .join(Attempt, Exercise.id == Attempt.exercise_id)
            .group_by(Exercise.difficulty)
            .order_by(Exercise.difficulty)
            .all()
        )

        difficulty_stats = []
        for row in difficulty_result:
            difficulty = row.difficulty
            total = row.total or 0
            correct = int(row.correct or 0)
            success_rate = (correct / total * 100) if total > 0 else 0.0

            difficulty_stats.append(
                DifficultyStats(
                    difficulty=difficulty,
                    total_attempts=total,
                    correct_answers=correct,
                    success_rate=round(success_rate, 2),
                )
            )

        # Ensure all difficulties are represented (1, 2, 3)
        existing_difficulties = {stat.difficulty for stat in difficulty_stats}
        for diff in Difficulty:
            if diff not in existing_difficulties:
                difficulty_stats.append(
                    DifficultyStats(
                        difficulty=diff, total_attempts=0, correct_answers=0, success_rate=0.0
                    )
                )

        # Sort by difficulty
        difficulty_stats.sort(key=lambda x: x.difficulty.value)

        return ProgressSummary(
            total_attempts=total_attempts,
            correct_answers=correct_answers,
            overall_success_rate=round(overall_success_rate, 2),
            by_difficulty=difficulty_stats,
        )
