"""
Abstract base class for exercise generation and evaluation services.
"""

from abc import ABC, abstractmethod
from enum import Enum

from pydantic import BaseModel


class EvaluationResponse(BaseModel):
    """Evaluation response from AI service"""

    is_correct: bool
    corrected_answer: str
    explanation: str | None = None


class GeneratedExercise(BaseModel):
    """Generated exercise from AI service"""

    prompt: str
    correct_answer: str
    base_verb: str
    options: list[str] | None = None


class ExerciseType(str, Enum):
    """Exercise type enumeration"""

    FILL_BLANK = "fill_blank"
    MULTIPLE_CHOICE = "multiple_choice"
    REWRITE = "rewrite"


class Difficulty(int, Enum):
    """Difficulty level enumeration"""

    EASY = 1
    MEDIUM = 2
    HARD = 3


class ExerciseService(ABC):
    """Abstract interface for exercise generation and evaluation"""

    @abstractmethod
    def generate_exercise(
        self, exercise_type: ExerciseType, difficulty: Difficulty
    ) -> GeneratedExercise:
        """
        Generate an exercise based on type and difficulty.

        Args:
            exercise_type: Type of exercise to generate
            difficulty: Difficulty level

        Returns:
            Generated exercise with prompt, correct answer, and optional options
        """
        pass

    @abstractmethod
    def evaluate_answer(
        self, question_prompt: str, user_answer: str, correct_answer: str, base_verb: str
    ) -> EvaluationResponse:
        """
        Evaluate a user's answer.

        Args:
            prompt: The exercise prompt
            user_answer: User's submitted answer
            correct_answer: The correct answer
            base_verb: The base form of the verb

        Returns:
            Evaluation result with correctness, correction, and explanation
        """
        pass
