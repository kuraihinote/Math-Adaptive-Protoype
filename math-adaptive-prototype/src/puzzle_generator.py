import random
from typing import Dict, Tuple

DIFFICULTY_LEVELS = ["easy", "medium", "hard"]


class PuzzleGenerator:
    """Generates math puzzles for each difficulty tier."""

    def generate(self, difficulty: str) -> Dict:
        difficulty = difficulty.lower()
        if difficulty not in DIFFICULTY_LEVELS:
            difficulty = "easy"

        if difficulty == "easy":
            question, answer = self._easy()
        elif difficulty == "medium":
            question, answer = self._medium()
        else:
            question, answer = self._hard()

        return {"question": question, "answer": answer, "difficulty": difficulty}

    def _easy(self) -> Tuple[str, int]:
        # Single-digit addition/subtraction to keep arithmetic gentle.
        a, b = random.randint(0, 9), random.randint(0, 9)
        op = random.choice(["+", "-"])
        if op == "+":
            return f"{a} + {b} = ?", a + b
        a, b = max(a, b), min(a, b)
        return f"{a} - {b} = ?", a - b

    def _medium(self) -> Tuple[str, int]:
        # Two-digit addition/subtraction and slightly larger multiplication.
        mode = random.choice(["add", "sub", "mul"])
        if mode == "add":
            a, b = random.randint(10, 99), random.randint(10, 50)
            return f"{a} + {b} = ?", a + b
        if mode == "sub":
            a, b = random.randint(20, 120), random.randint(5, 40)
            a, b = max(a, b), min(a, b)
            return f"{a} - {b} = ?", a - b
        a, b = random.randint(6, 12), random.randint(3, 9)
        return f"{a} * {b} = ?", a * b

    def _hard(self) -> Tuple[str, int]:
        # Larger multiplication and clean-division problems.
        mode = random.choice(["mul", "div", "add"])
        if mode == "mul":
            a, b = random.randint(12, 25), random.randint(6, 12)
            return f"{a} * {b} = ?", a * b
        if mode == "add":
            a, b = random.randint(80, 199), random.randint(40, 150)
            return f"{a} + {b} = ?", a + b
        divisor = random.randint(6, 12)
        quotient = random.randint(6, 15)
        dividend = divisor * quotient
        return f"{dividend} / {divisor} = ?", quotient
