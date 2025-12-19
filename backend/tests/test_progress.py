"""
Tests for progress calculation logic
"""

from sqlalchemy.orm import Session

from src.models import Attempt, Exercise
from src.repositories import AttemptRepository
from src.services.generator_interface import Difficulty


def test_progress_no_attempts(test_db: Session):
    """Test progress summary with no attempts"""
    repo = AttemptRepository(test_db)
    progress = repo.get_progress_summary()

    assert progress.total_attempts == 0
    assert progress.correct_answers == 0
    assert progress.overall_success_rate == 0.0
    assert len(progress.by_difficulty) == 3

    # All difficulties should be represented
    difficulties = {stat.difficulty for stat in progress.by_difficulty}
    assert difficulties == {1, 2, 3}

    # All should have zero attempts
    for stat in progress.by_difficulty:
        assert stat.total_attempts == 0
        assert stat.correct_answers == 0
        assert stat.success_rate == 0.0


def test_progress_with_attempts(test_db: Session):
    """Test progress calculation with various attempts"""
    # Create exercises
    ex1 = Exercise(
        exercise_type="fill_blank",
        difficulty=1,
        prompt="Test 1",
        correct_answer="went",
        base_verb="go",
    )
    ex2 = Exercise(
        exercise_type="fill_blank",
        difficulty=1,
        prompt="Test 2",
        correct_answer="ate",
        base_verb="eat",
    )
    ex3 = Exercise(
        exercise_type="fill_blank",
        difficulty=2,
        prompt="Test 3",
        correct_answer="spoken",
        base_verb="speak",
    )
    ex4 = Exercise(
        exercise_type="multiple_choice",
        difficulty=3,
        prompt="Test 4",
        correct_answer="chosen",
        base_verb="choose",
    )

    test_db.add_all([ex1, ex2, ex3, ex4])
    test_db.commit()
    test_db.refresh(ex1)
    test_db.refresh(ex2)
    test_db.refresh(ex3)
    test_db.refresh(ex4)

    # Create attempts
    # Difficulty 1: 3 attempts, 2 correct (66.67%)
    attempt1 = Attempt(
        exercise_id=ex1.id, user_answer="went", is_correct=True, corrected_answer="went"
    )
    attempt2 = Attempt(
        exercise_id=ex1.id, user_answer="goes", is_correct=False, corrected_answer="went"
    )
    attempt3 = Attempt(
        exercise_id=ex2.id, user_answer="ate", is_correct=True, corrected_answer="ate"
    )

    # Difficulty 2: 2 attempts, 1 correct (50%)
    attempt4 = Attempt(
        exercise_id=ex3.id, user_answer="spoken", is_correct=True, corrected_answer="spoken"
    )
    attempt5 = Attempt(
        exercise_id=ex3.id, user_answer="spoke", is_correct=False, corrected_answer="spoken"
    )

    # Difficulty 3: 1 attempt, 0 correct (0%)
    attempt6 = Attempt(
        exercise_id=ex4.id, user_answer="chose", is_correct=False, corrected_answer="chosen"
    )

    test_db.add_all([attempt1, attempt2, attempt3, attempt4, attempt5, attempt6])
    test_db.commit()

    # Get progress
    repo = AttemptRepository(test_db)
    progress = repo.get_progress_summary()

    # Overall stats: 6 attempts, 3 correct (50%)
    assert progress.total_attempts == 6
    assert progress.correct_answers == 3
    assert progress.overall_success_rate == 50.0

    # By difficulty
    assert len(progress.by_difficulty) == 3

    difficulty_stats = {stat.difficulty: stat for stat in progress.by_difficulty}

    # Difficulty 1: 3 attempts, 2 correct
    assert difficulty_stats[Difficulty.EASY].total_attempts == 3
    assert difficulty_stats[Difficulty.EASY].correct_answers == 2
    assert abs(difficulty_stats[Difficulty.EASY].success_rate - 66.67) < 0.01

    # Difficulty 2: 2 attempts, 1 correct
    assert difficulty_stats[Difficulty.MEDIUM].total_attempts == 2
    assert difficulty_stats[Difficulty.MEDIUM].correct_answers == 1
    assert difficulty_stats[Difficulty.MEDIUM].success_rate == 50.0

    # Difficulty 3: 1 attempt, 0 correct
    assert difficulty_stats[Difficulty.HARD].total_attempts == 1
    assert difficulty_stats[Difficulty.HARD].correct_answers == 0
    assert difficulty_stats[Difficulty.HARD].success_rate == 0.0


def test_progress_perfect_score(test_db: Session):
    """Test progress with perfect score"""
    # Create exercise and correct attempt
    exercise = Exercise(
        exercise_type="fill_blank",
        difficulty=2,
        prompt="Test",
        correct_answer="went",
        base_verb="go",
    )
    test_db.add(exercise)
    test_db.commit()
    test_db.refresh(exercise)

    attempt = Attempt(
        exercise_id=exercise.id, user_answer="went", is_correct=True, corrected_answer="went"
    )
    test_db.add(attempt)
    test_db.commit()

    repo = AttemptRepository(test_db)
    progress = repo.get_progress_summary()

    assert progress.total_attempts == 1
    assert progress.correct_answers == 1
    assert progress.overall_success_rate == 100.0

    difficulty_2 = next(s for s in progress.by_difficulty if s.difficulty == 2)
    assert difficulty_2.total_attempts == 1
    assert difficulty_2.correct_answers == 1
    assert difficulty_2.success_rate == 100.0
