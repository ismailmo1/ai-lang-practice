"""
AI-powered exercise service implementation using Pydantic AI.
Generates dynamic, varied exercises using GPT models.
"""

import random

from pydantic_ai import Agent

from config import settings
from src.data.irregular_verbs import IRREGULAR_VERBS
from src.services.generator_interface import (
    Difficulty,
    EvaluationResponse,
    ExerciseService,
    ExerciseType,
    GeneratedExercise,
)


class AIExerciseService(ExerciseService):
    """AI-powered exercise service using Pydantic AI and OpenAI"""

    def __init__(self) -> None:
        """Initialize the AI service with Pydantic AI agents"""
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY must be set to use AIExerciseService")

        # Agent for generating exercises with structured output
        self.exercise_generator = Agent(
            settings.OPENAI_MODEL_NAME,
            output_type=GeneratedExercise,
            instructions="""You are a helpful English teacher. Generate exercises about irregular verbs.

For fill_blank: Create a sentence with a blank where the verb should go.
For multiple_choice: Provide 4 options including the correct answer.
For rewrite: Ask to rewrite a sentence in a different tense.""",
        )

        # Agent for evaluating answers with structured output
        self.answer_evaluator = Agent(
            settings.OPENAI_MODEL_NAME,
            output_type=EvaluationResponse,
            instructions="""You are a helpful English teacher evaluating student answers.""",
        )

    def generate_exercise(
        self, exercise_type: ExerciseType, difficulty: Difficulty
    ) -> GeneratedExercise:
        """Generate exercise using Pydantic AI"""
        # Select a random verb
        verbs = IRREGULAR_VERBS[difficulty]
        base_verb = random.choice(verbs).base

        # Create user prompt with exercise requirements
        user_prompt = f"""Generate an exercise about the irregular verb '{base_verb}'.

Exercise type: {exercise_type.value}
Difficulty: {difficulty}/3

Requirements:
- prompt: The exercise prompt/question
- correct_answer: The correct verb form
- base_verb: Must be "{base_verb}"
- options: Array of 4 options (only for multiple_choice type, null otherwise)
- explanation: A brief explanation"""

        # Use Pydantic AI to generate structured output
        result = self.exercise_generator.run_sync(user_prompt)
        return result.output

    def evaluate_answer(
        self, question_prompt: str, user_answer: str, correct_answer: str, base_verb: str
    ) -> EvaluationResponse:
        """Evaluate answer using Pydantic AI"""
        # Create evaluation prompt
        user_prompt = f"""Evaluate this student's answer:

Exercise: {question_prompt}
Student's answer: {user_answer}
Expected answer: {correct_answer}
Base verb: {base_verb}

Provide:
- is_correct: Whether the answer is correct (true/false)
- corrected_answer: The correct form
- explanation: Brief explanation of why it's correct or incorrect"""

        # Use Pydantic AI to evaluate with structured output
        result = self.answer_evaluator.run_sync(user_prompt)
        return result.output
