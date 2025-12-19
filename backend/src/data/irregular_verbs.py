"""
Common English irregular verbs with their past and past participle forms
"""

from dataclasses import dataclass

from src.services.generator_interface import Difficulty


@dataclass
class IrregularSentence:
    base: str
    past: str
    present: str
    sentence: str

    def generate_past_sentence(self) -> str:
        return self.sentence.replace("<base_verb>", self.past)

    def generate_present_sentence(self) -> str:
        return self.sentence.replace("<base_verb>", self.present)

    def generate_fill_in_blank(self) -> str:
        return self.sentence.replace("<base_verb>", "___")


IRREGULAR_VERBS: dict[Difficulty, list[IrregularSentence]] = {
    Difficulty.EASY: [
        IrregularSentence(
            base="go",
            past="went",
            present="goes",
            sentence="I <base_verb> to the park every weekend.",
        ),
        IrregularSentence(
            base="eat",
            past="ate",
            present="eats",
            sentence="She <base_verb> breakfast at 8 AM.",
        ),
        IrregularSentence(
            base="see",
            past="saw",
            present="sees",
            sentence="They <base_verb> the mountains from their house.",
        ),
    ],
    Difficulty.MEDIUM: [
        IrregularSentence(
            base="speak",
            past="spoke",
            present="speaks",
            sentence="He <base_verb> three languages fluently.",
        ),
        IrregularSentence(
            base="write",
            past="wrote",
            present="writes",
            sentence="I <base_verb> in my journal every night.",
        ),
        IrregularSentence(
            base="take",
            past="took",
            present="takes",
            sentence="She <base_verb> the bus to work daily.",
        ),
    ],
    Difficulty.HARD: [
        IrregularSentence(
            base="choose",
            past="chose",
            present="chooses",
            sentence="He <base_verb> his words carefully.",
        ),
        IrregularSentence(
            base="seek",
            past="sought",
            present="seeks",
            sentence="They <base_verb> adventure in every trip.",
        ),
        IrregularSentence(
            base="throw",
            past="threw",
            present="throws",
            sentence="She <base_verb> the ball with great accuracy.",
        ),
    ],
}
