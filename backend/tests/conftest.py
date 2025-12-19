"""
Test configuration and fixtures for all test types
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app
from src.services import get_exercise_service
from src.services.stub_generator import StubExerciseService


@pytest.fixture
def test_db():
    """Create test database"""
    engine = create_engine(
        "sqlite:///:memory:",
        echo=False,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(bind=engine)

    TestSessionLocal = sessionmaker(
        bind=engine,
        autocommit=False,
        autoflush=False,
    )

    session = TestSessionLocal()
    yield session
    session.close()
    engine.dispose()


@pytest.fixture
def client(test_db: Session):
    """Create test client with database and service overrides"""

    def override_get_db():
        yield test_db

    def override_get_exercise_service():
        return StubExerciseService()

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_exercise_service] = override_get_exercise_service

    with TestClient(app) as client:
        yield client

    app.dependency_overrides.clear()
