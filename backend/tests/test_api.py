"""
End-to-end API tests using stub mode
"""

import uuid

from fastapi.testclient import TestClient


def test_complete_exercise_flow(client: TestClient):
    """
    Test complete flow: create exercise -> submit answer -> check progress
    Uses AI stub mode for deterministic results
    """
    # Step 1: Create a new exercise
    exercise_response = client.post(
        "/api/exercises", json={"difficulty": 1, "exercise_type": "fill_blank"}
    )

    assert exercise_response.status_code == 200
    exercise_data = exercise_response.json()

    assert "id" in exercise_data
    assert exercise_data["exercise_type"] == "fill_blank"
    assert exercise_data["difficulty"] == 1
    assert "prompt" in exercise_data
    assert len(exercise_data["prompt"]) > 0

    exercise_id = exercise_data["id"]

    # Step 2: Submit a correct answer
    # For stub mode, we know the pattern - let's submit "went" for "go" verb
    attempt_response = client.post(
        "/api/attempt", json={"exercise_id": exercise_id, "user_answer": "went"}
    )

    assert attempt_response.status_code == 200
    evaluation_data = attempt_response.json()

    assert "is_correct" in evaluation_data
    assert "corrected_answer" in evaluation_data
    assert "explanation" in evaluation_data
    assert "attempt_id" in evaluation_data

    # Step 3: Check progress
    progress_response = client.get("/api/progress")

    assert progress_response.status_code == 200
    progress_data = progress_response.json()

    assert progress_data["total_attempts"] == 1
    assert "correct_answers" in progress_data
    assert "overall_success_rate" in progress_data
    assert "by_difficulty" in progress_data
    assert len(progress_data["by_difficulty"]) == 3

    # Find difficulty 1 stats
    difficulty_1_stats = next(
        stat for stat in progress_data["by_difficulty"] if stat["difficulty"] == 1
    )
    assert difficulty_1_stats["total_attempts"] == 1


def test_exercise_creation_all_types(client: TestClient):
    """Test creating exercises with different exercise types"""
    exercise_types = ["fill_blank", "multiple_choice", "rewrite"]

    for ex_type in exercise_types:
        response = client.post("/api/exercises", json={"difficulty": 2, "exercise_type": ex_type})

        assert response.status_code == 200
        data = response.json()
        assert data["exercise_type"] == ex_type
        assert data["difficulty"] == 2

        # Multiple choice should have options
        if ex_type == "multiple_choice":
            assert "options" in data
            assert isinstance(data["options"], list)
            assert len(data["options"]) > 0


def test_exercise_creation_all_difficulties(client: TestClient):
    """Test creating exercises with different difficulties"""
    for difficulty in [1, 2, 3]:
        response = client.post(
            "/api/exercises", json={"difficulty": difficulty, "exercise_type": "fill_blank"}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["difficulty"] == difficulty


def test_submit_answer_wrong_answer(client: TestClient):
    """Test submitting an incorrect answer"""
    # Create exercise
    exercise_response = client.post(
        "/api/exercises", json={"difficulty": 1, "exercise_type": "fill_blank"}
    )
    exercise_id = exercise_response.json()["id"]

    # Submit wrong answer
    attempt_response = client.post(
        "/api/attempt", json={"exercise_id": exercise_id, "user_answer": "wrong answer"}
    )

    assert attempt_response.status_code == 200
    evaluation_data = attempt_response.json()

    assert evaluation_data["is_correct"] is False
    assert "corrected_answer" in evaluation_data
    assert len(evaluation_data["corrected_answer"]) > 0


def test_submit_answer_nonexistent_exercise(client: TestClient):
    """Test submitting answer for non-existent exercise"""
    response = client.post(
        "/api/attempt", json={"exercise_id": str(uuid.uuid4()), "user_answer": "test"}
    )

    assert response.status_code == 404


def test_progress_empty(client: TestClient):
    """Test progress with no attempts"""
    response = client.get("/api/progress")

    assert response.status_code == 200
    data = response.json()

    assert data["total_attempts"] == 0
    assert data["correct_answers"] == 0
    assert data["overall_success_rate"] == 0.0
    assert len(data["by_difficulty"]) == 3


def test_multiple_attempts_same_exercise(client: TestClient):
    """Test multiple attempts on the same exercise"""
    # Create exercise
    exercise_response = client.post(
        "/api/exercises", json={"difficulty": 2, "exercise_type": "fill_blank"}
    )
    exercise_id = exercise_response.json()["id"]

    # Submit multiple attempts
    for _ in range(3):
        client.post("/api/attempt", json={"exercise_id": exercise_id, "user_answer": "test"})

    # Check progress
    progress_response = client.get("/api/progress")
    progress_data = progress_response.json()

    assert progress_data["total_attempts"] == 3


def test_invalid_exercise_request(client: TestClient):
    """Test creating exercise with invalid data"""
    # Invalid difficulty
    response = client.post(
        "/api/exercises",
        json={
            "difficulty": 5,  # Should be 1-3
            "exercise_type": "fill_blank",
        },
    )
    assert response.status_code == 422

    # Invalid exercise type
    response = client.post(
        "/api/exercises", json={"difficulty": 1, "exercise_type": "invalid_type"}
    )
    assert response.status_code == 422
