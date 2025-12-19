"""
Unit tests for StubExerciseService.

These tests verify business logic without any database dependencies.
Tests focus on public methods only - private methods are tested implicitly.
"""

from src.services.generator_interface import Difficulty, ExerciseType
from src.services.stub_generator import StubExerciseService


class TestGenerateExercise:
    """Tests for the generate_exercise method"""

    def test_generate_fill_blank_exercise(self):
        """Test that fill blank exercises use past tense and have correct structure"""
        service = StubExerciseService()

        exercise = service.generate_exercise(
            exercise_type=ExerciseType.FILL_BLANK, difficulty=Difficulty.EASY
        )

        assert exercise.prompt is not None
        assert "___" in exercise.prompt
        assert exercise.base_verb in exercise.prompt
        assert exercise.correct_answer is not None
        assert exercise.options is None  # No options for fill blank

    def test_generate_multiple_choice(self):
        """Test that multiple choice exercises have options"""
        service = StubExerciseService()

        exercise = service.generate_exercise(
            exercise_type=ExerciseType.MULTIPLE_CHOICE, difficulty=Difficulty.MEDIUM
        )

        assert exercise.options is not None
        assert len(exercise.options) == 4
        assert exercise.correct_answer in exercise.options

    def test_generate_rewrite(self):
        """Test that rewrite exercises use simple past tense"""
        service = StubExerciseService()

        exercise = service.generate_exercise(
            exercise_type=ExerciseType.REWRITE, difficulty=Difficulty.EASY
        )

        assert "past tense" in exercise.prompt.lower()
        assert exercise.correct_answer is not None
        assert exercise.base_verb is not None
        assert exercise.options is None

    def test_generate_exercise_returns_different_verbs_by_difficulty(self):
        """Test that different difficulty levels use different verb pools"""
        service = StubExerciseService()

        # Generate multiple exercises for each difficulty
        easy_verbs = set()
        medium_verbs = set()
        hard_verbs = set()

        for _ in range(10):
            easy_ex = service.generate_exercise(ExerciseType.FILL_BLANK, Difficulty.EASY)
            easy_verbs.add(easy_ex.base_verb)

            medium_ex = service.generate_exercise(ExerciseType.FILL_BLANK, Difficulty.MEDIUM)
            medium_verbs.add(medium_ex.base_verb)

            hard_ex = service.generate_exercise(ExerciseType.FILL_BLANK, Difficulty.HARD)
            hard_verbs.add(hard_ex.base_verb)

        # Verify each difficulty has its own verb pool
        expected_easy = {"go", "eat", "see", "come", "get"}
        expected_medium = {"speak", "write", "take", "give", "know"}
        expected_hard = {"choose", "seek", "throw", "forget", "understand"}

        assert easy_verbs.issubset(expected_easy)
        assert medium_verbs.issubset(expected_medium)
        assert hard_verbs.issubset(expected_hard)

    def test_generate_exercise_always_has_base_verb(self):
        """Test that all generated exercises include a base verb"""
        service = StubExerciseService()

        for exercise_type in ExerciseType:
            for difficulty in Difficulty:
                exercise = service.generate_exercise(exercise_type, difficulty)
                assert exercise.base_verb is not None
                assert len(exercise.base_verb) > 0


class TestEvaluateAnswer:
    """Tests for the evaluate_answer method"""

    def test_evaluate_answer_correct(self):
        """Test that correct answers are identified"""
        service = StubExerciseService()

        result = service.evaluate_answer(
            question_prompt="Test prompt",
            user_answer="went",
            correct_answer="went",
            base_verb="go",
        )

        assert result.is_correct is True
        assert result.corrected_answer == "went"

    def test_evaluate_answer_incorrect(self):
        """Test that incorrect answers are identified"""
        service = StubExerciseService()

        result = service.evaluate_answer(
            question_prompt="Test prompt",
            user_answer="goed",
            correct_answer="went",
            base_verb="go",
        )

        assert result.is_correct is False
        assert result.corrected_answer == "went"

    def test_evaluate_answer_case_insensitive(self):
        """Test that answer evaluation ignores case"""
        service = StubExerciseService()

        result = service.evaluate_answer(
            question_prompt="Test prompt",
            user_answer="WENT",
            correct_answer="went",
            base_verb="go",
        )

        assert result.is_correct is True
        assert result.corrected_answer == "went"

    def test_evaluate_answer_handles_leading_whitespace(self):
        """Test that leading whitespace is stripped"""
        service = StubExerciseService()

        result = service.evaluate_answer(
            question_prompt="Test prompt",
            user_answer="  went",
            correct_answer="went",
            base_verb="go",
        )

        assert result.is_correct is True

    def test_evaluate_answer_handles_trailing_whitespace(self):
        """Test that trailing whitespace is stripped"""
        service = StubExerciseService()

        result = service.evaluate_answer(
            question_prompt="Test prompt",
            user_answer="went  ",
            correct_answer="went",
            base_verb="go",
        )

        assert result.is_correct is True

    def test_evaluate_answer_handles_mixed_case_and_whitespace(self):
        """Test that evaluation normalizes both case and whitespace"""
        service = StubExerciseService()

        result = service.evaluate_answer(
            question_prompt="Test prompt",
            user_answer="  WENT  ",
            correct_answer="went",
            base_verb="go",
        )

        assert result.is_correct is True

    def test_evaluate_answer_preserves_original_correct_answer(self):
        """Test that corrected_answer uses original casing"""
        service = StubExerciseService()

        result = service.evaluate_answer(
            question_prompt="Test prompt",
            user_answer="WENT",
            correct_answer="went",
            base_verb="go",
        )

        assert result.corrected_answer == "went"
