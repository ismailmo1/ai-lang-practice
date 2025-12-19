"""
Deterministic exercise service implementation.
Provides consistent, predictable exercises without external API calls.
"""

import random

from src.data.irregular_verbs import IRREGULAR_VERBS, IrregularSentence
from src.services.generator_interface import (
    Difficulty,
    EvaluationResponse,
    ExerciseService,
    ExerciseType,
    GeneratedExercise,
)


class StubExerciseService(ExerciseService):
    """Exercise service that generates deterministic exercises without any external APIs"""

    def _generate_fill_blank(self, sentence: IrregularSentence) -> GeneratedExercise:
        """Generate a fill-in-the-blank exercise using simple past tense"""
        prompt = f"Fill in the blank:\n{sentence.generate_fill_in_blank()}"
        correct_answer = sentence.past
        return GeneratedExercise(
            prompt=prompt,
            correct_answer=correct_answer,
            base_verb=sentence.base,
        )

    def _generate_multiple_choice(self, sentence: IrregularSentence) -> GeneratedExercise:
        """Generate a multiple choice exercise"""
        prompt = f"Rewrite using past tense: {sentence.generate_present_sentence()}"
        correct_answer = sentence.generate_past_sentence()

        # Generate wrong options from other verbs
        wrong_options: list[str] = []
        for v in IRREGULAR_VERBS[random.choice(list(IRREGULAR_VERBS.keys()))]:
            if v.base != sentence.base and len(wrong_options) < 3:
                wrong_options.append(v.past)

        options = [sentence.past] + wrong_options[:3]
        random.shuffle(options)

        return GeneratedExercise(
            prompt=prompt,
            correct_answer=correct_answer,
            base_verb=sentence.base,
            options=options,
        )

    def _generate_rewrite(self, sentence: IrregularSentence) -> GeneratedExercise:
        """Generate a sentence rewrite exercise varying by difficulty"""

        prompt = f"Rewrite using past tense: {sentence.generate_present_sentence()}"
        correct_answer = sentence.generate_past_sentence()

        return GeneratedExercise(
            prompt=prompt,
            correct_answer=correct_answer,
            base_verb=sentence.base,
        )

    def generate_exercise(
        self, exercise_type: ExerciseType, difficulty: Difficulty
    ) -> GeneratedExercise:
        """Generate a deterministic exercise"""
        sentence = random.choice(list(IRREGULAR_VERBS[difficulty]))

        if exercise_type == ExerciseType.FILL_BLANK:
            return self._generate_fill_blank(sentence)
        elif exercise_type == ExerciseType.MULTIPLE_CHOICE:
            return self._generate_multiple_choice(sentence)
        else:  # REWRITE
            return self._generate_rewrite(sentence)

    def evaluate_answer(
        self, question_prompt: str, user_answer: str, correct_answer: str, base_verb: str
    ) -> EvaluationResponse:
        """Evaluate answer using simple string comparison"""
        # Normalize for comparison
        user_normalized = user_answer.strip().lower()
        correct_normalized = correct_answer.strip().lower()

        is_correct = user_normalized == correct_normalized

        if is_correct:
            explanation = "Correct! Well done."
        else:
            explanation = f"The correct answer is '{correct_answer}'."

        return EvaluationResponse(
            is_correct=is_correct, corrected_answer=correct_answer, explanation=explanation
        )
