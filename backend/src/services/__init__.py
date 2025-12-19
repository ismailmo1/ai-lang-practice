from config import settings
from src.services.generator_interface import ExerciseService
from src.services.llm_generator import AIExerciseService
from src.services.stub_generator import StubExerciseService


def get_exercise_service() -> ExerciseService:
    """Get exercise service instance"""
    if settings.USE_STUB_SERVICE:
        return StubExerciseService()
    else:
        return AIExerciseService()
