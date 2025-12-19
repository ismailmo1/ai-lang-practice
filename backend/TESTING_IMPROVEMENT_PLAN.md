# Testing Strategy Improvement Plan

## Current State Analysis

### Test Inventory
**Current tests (2 files):**
1. `tests/test_api.py` - 9 end-to-end API tests (all hitting the database)
2. `tests/test_progress.py` - 3 repository integration tests (all hitting the database)

**Total: 12 tests, all are integration/E2E level**

### Problems with Current Approach
❌ **Test Pyramid Inverted**: 100% integration/E2E tests, 0% unit tests
❌ **Slow test suite**: Every test creates a database, inserts data, and performs I/O
❌ **No isolation**: Business logic is tightly coupled with database operations
❌ **Limited coverage**: Only testing happy paths and basic error cases
❌ **Hard to maintain**: Changes to database schema break many tests

## Test Pyramid Goals

```
      /\
     /E2E\         <- 10% (2-3 tests) - Critical user journeys
    /------\
   / Integ  \      <- 20% (4-6 tests) - Repository & API integration
  /----------\
 /   Unit     \    <- 70% (15-20 tests) - Business logic, services, utilities
/--------------\
```

## Improvement Plan

### Phase 1: Add Unit Tests (Priority: HIGH)
**Goal**: Test business logic without database dependencies

#### 1.1 Service Layer Tests
Create `tests/unit/test_stub_generator.py`:
- ✅ Test `generate_exercise()` for FILL_BLANK type creates correct structure
- ✅ Test `generate_exercise()` for MULTIPLE_CHOICE includes 4 options with correct answer
- ✅ Test `generate_exercise()` for REWRITE varies by difficulty (1, 2, 3)
- ✅ Test `generate_exercise()` uses correct verb forms (past vs past_participle)
- ✅ Test `generate_exercise()` returns different verbs based on difficulty level
- ✅ Test `evaluate_answer()` correctly identifies correct answers
- ✅ Test `evaluate_answer()` correctly identifies incorrect answers
- ✅ Test `evaluate_answer()` is case-insensitive
- ✅ Test `evaluate_answer()` handles whitespace (leading/trailing)

**Estimated tests**: 9-10 fast unit tests
**Speed**: <10ms per test (no I/O)

**Note**: We test public methods only. Private methods like `_select_verb_by_difficulty()`, `_generate_fill_blank()`, etc. are tested implicitly through the public API.

#### 1.2 Repository Logic Tests (Unit-style)
Create `tests/unit/test_progress_calculation.py`:
- ✅ Test progress calculation formulas with mock data
- ✅ Test success rate rounding
- ✅ Test edge cases (division by zero, empty results)
- ✅ Test difficulty enum mapping

**Estimated tests**: 4-5 fast unit tests
**Speed**: <5ms per test

#### 1.3 Schema Validation Tests
**Skip unless custom validators exist**

Only create `tests/unit/test_schemas.py` if schemas have:
- Custom `@model_validator` decorators
- Custom `@field_validator` decorators
- Complex validation logic beyond basic type checking

Current schemas use standard Pydantic validation only, so no custom tests needed.
Basic validation is already covered by E2E/integration tests.

### Phase 2: Refactor Integration Tests (Priority: MEDIUM)
**Goal**: Reduce redundancy and improve focus

#### 2.1 Repository Integration Tests
Consolidate `tests/test_progress.py` (KEEP AS-IS - already good):
- ✅ `test_progress_no_attempts()` - Tests empty state
- ✅ `test_progress_with_attempts()` - Tests calculation logic
- ✅ `test_progress_perfect_score()` - Tests 100% case

Create `tests/integration/test_exercise_repository.py`:
- ✅ Test `create()` persists exercise correctly
- ✅ Test `find_by_id()` retrieves exercise
- ✅ Test `find_by_id()` returns None for non-existent ID
- ✅ Test database constraints (e.g., multiple_choice requires options)

Create `tests/integration/test_attempt_repository.py`:
- ✅ Test `create()` persists attempt
- ✅ Test foreign key relationship to exercises
- ✅ Test cascade behavior (if applicable)

**Estimated tests**: 5-6 integration tests
**Speed**: 50-100ms per test (database I/O)

#### 2.2 Slim Down E2E Tests
Refactor `tests/test_api.py` → `tests/e2e/test_critical_flows.py`:
- ✅ **KEEP**: `test_complete_exercise_flow()` - Full happy path
- ✅ **KEEP**: `test_submit_answer_nonexistent_exercise()` - 404 error handling
- ❌ **REMOVE**: `test_exercise_creation_all_types()` - Move to unit tests
- ❌ **REMOVE**: `test_exercise_creation_all_difficulties()` - Move to unit tests
- ❌ **REMOVE**: `test_submit_answer_wrong_answer()` - Move to unit tests
- ❌ **REMOVE**: `test_progress_empty()` - Move to integration tests
- ❌ **REMOVE**: `test_multiple_attempts_same_exercise()` - Move to integration tests
- ✅ **KEEP**: `test_invalid_exercise_request()` - Validation at API boundary

**Result**: 3 focused E2E tests
**Speed**: 100-200ms per test

### Phase 3: Add Missing Test Coverage (Priority: LOW)
**Goal**: Cover edge cases and error paths

#### 3.1 Unit Tests for Edge Cases
- ✅ Test wrong option generation doesn't include base verb
- ✅ Test option shuffling produces different orders
- ✅ Test all verb forms are used correctly (past, past_participle)
- ✅ Test evaluation explanation messages
- ✅ Test UUID generation and uniqueness

#### 3.2 Integration Tests for Error Handling
- ✅ Test database constraint violations
- ✅ Test transaction rollback on errors
- ✅ Test concurrent attempt creation

## Implementation Checklist

### Immediate Actions (Week 1)
- [ ] Create `tests/unit/` directory
- [ ] Create `tests/integration/` directory
- [ ] Move `tests/test_api.py` → `tests/e2e/test_critical_flows.py`
- [ ] Move `tests/test_progress.py` → `tests/integration/test_attempt_repository.py`
- [ ] Write `tests/unit/test_stub_generator.py` (9-10 tests)

### Follow-up Actions (Week 2)
- [ ] Write `tests/integration/test_exercise_repository.py` (3-4 tests)
- [ ] Write `tests/unit/test_progress_calculation.py` (4-5 tests) - only if we extract pure calculation functions
- [ ] Refactor E2E tests to focus on critical paths only
- [ ] Update `conftest.py` to support unit test fixtures
- [ ] Add tests for LLM service when implemented

### Testing Infrastructure Improvements
- [ ] Add pytest markers: `@pytest.mark.unit`, `@pytest.mark.integration`, `@pytest.mark.e2e`
- [ ] Configure pytest to run unit tests by default: `pytest -m unit`
- [ ] Add GitHub Actions to run unit tests on every commit
- [ ] Add pre-commit hook to run unit tests locally
- [ ] Measure and report test coverage (aim for >80%)

## Expected Outcomes

### Before
- **Total tests**: 12
- **Unit tests**: 0 (0%)
- **Integration tests**: 12 (100%)
- **E2E tests**: 9 (75%)
- **Test suite time**: ~2-3 seconds
- **Coverage**: ~60% (estimated)

### After
- **Total tests**: 25-30
- **Unit tests**: 15-18 (60-70%)
- **Integration tests**: 8-10 (25-30%)
- **E2E tests**: 3 (10%)
- **Test suite time**: ~300ms for unit, ~1-2s for all
- **Coverage**: >80%

## Benefits
1. ✅ **Faster feedback loop**: Unit tests run in <1 second
2. ✅ **Better isolation**: Failures pinpoint exact component
3. ✅ **Easier debugging**: No database state to manage
4. ✅ **Higher confidence**: More comprehensive coverage
5. ✅ **Maintainable**: Changes to one layer don't cascade
6. ✅ **CI/CD friendly**: Fast tests = faster deployments

## Test Organization Structure

```
tests/
├── unit/
│   ├── __init__.py
│   ├── test_stub_generator.py       # Service logic tests (public methods only)
│   └── test_llm_generator.py        # LLM service tests (future)
├── integration/
│   ├── __init__.py
│   ├── test_exercise_repository.py   # DB integration
│   ├── test_attempt_repository.py    # DB integration + progress
│   └── test_database_constraints.py  # Constraint validation
├── e2e/
│   ├── __init__.py
│   └── test_critical_flows.py        # Full user journeys
├── conftest.py                        # Shared fixtures
└── pytest.ini                         # Pytest configuration
```

**Note**: No `test_schemas.py` unless we add custom validators. No tests for private methods (prefix `_`).

## Pytest Configuration

Add to `pytest.ini`:
```ini
[pytest]
markers =
    unit: Fast unit tests with no I/O
    integration: Tests requiring database
    e2e: End-to-end API tests
    slow: Tests that take >100ms

# Run unit tests by default
addopts = -v --strict-markers
testpaths = tests

# Parallel execution for faster runs
# addopts = -n auto  # Enable after pytest-xdist installed
```

## Sample Test Examples

### Unit Test Example
```python
# tests/unit/test_stub_generator.py
from src.services.interface import Difficulty, ExerciseType
from src.services.stub_generator import StubExerciseService


def test_generate_fill_blank_exercise():
    """Test that fill blank exercises use past tense"""
    service = StubExerciseService()

    exercise = service.generate_exercise(
        exercise_type=ExerciseType.FILL_BLANK,
        difficulty=Difficulty.EASY
    )

    assert exercise.prompt is not None
    assert "___" in exercise.prompt
    assert exercise.base_verb in exercise.prompt
    assert exercise.correct_answer is not None
    assert exercise.options is None  # No options for fill blank
    assert "past tense" in exercise.explanation.lower()


def test_generate_multiple_choice_has_four_options():
    """Test that multiple choice exercises have exactly 4 options"""
    service = StubExerciseService()

    exercise = service.generate_exercise(
        exercise_type=ExerciseType.MULTIPLE_CHOICE,
        difficulty=Difficulty.MEDIUM
    )

    assert exercise.options is not None
    assert len(exercise.options) == 4
    assert exercise.correct_answer in exercise.options


def test_evaluate_answer_case_insensitive():
    """Test that answer evaluation ignores case"""
    service = StubExerciseService()

    result = service.evaluate_answer(
        question_prompt="Test prompt",
        user_answer="WENT",
        correct_answer="went",
        base_verb="go"
    )

    assert result.is_correct is True
    assert result.corrected_answer == "went"
```

### Integration Test Example
```python
# tests/integration/test_exercise_repository.py
def test_create_exercise_persists_to_database(test_db: Session):
    """Test that creating an exercise saves it to the database"""
    repo = ExerciseRepository(test_db)

    exercise = repo.create(
        exercise_type=ExerciseType.FILL_BLANK,
        difficulty=Difficulty.EASY,
        prompt="Test prompt",
        correct_answer="went",
        base_verb="go",
    )

    # Verify it was saved
    assert exercise.id is not None

    # Verify we can retrieve it
    retrieved = repo.find_by_id(exercise.id)
    assert retrieved is not None
    assert retrieved.prompt == "Test prompt"
```

### E2E Test Example
```python
# tests/e2e/test_critical_flows.py
def test_complete_user_journey(client: TestClient):
    """Test the complete user flow from exercise creation to progress tracking"""
    # Create exercise
    response = client.post("/api/exercises", json={
        "difficulty": 1,
        "exercise_type": "fill_blank"
    })
    exercise_id = response.json()["id"]

    # Submit answer
    response = client.post("/api/attempt", json={
        "exercise_id": exercise_id,
        "user_answer": "went"
    })
    assert response.status_code == 200

    # Check progress updated
    response = client.get("/api/progress")
    assert response.json()["total_attempts"] == 1
```

## Next Steps
1. Review and approve this plan
2. Create the new directory structure
3. Start with Phase 1 (unit tests for StubExerciseService)
4. Incrementally migrate and refactor existing tests
5. Add CI/CD integration to run test pyramid efficiently
