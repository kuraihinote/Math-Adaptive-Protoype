import time
from typing import Dict, List, Optional


class PerformanceTracker:
    """Tracks correctness, timing, and difficulty transitions."""

    def __init__(self):
        self.history: List[Dict] = []
        self._start: Optional[float] = None

    def start_question(self):
        self._start = time.time()

    def end_question(self, difficulty: str, correct: bool):
        elapsed = time.time() - self._start if self._start else 0.0
        self.history.append(
            {"difficulty": difficulty, "correct": bool(correct), "time": elapsed}
        )
        self._start = None

    @property
    def total(self): return len(self.history)

    @property
    def correct_count(self): return sum(h["correct"] for h in self.history)

    @property
    def accuracy(self): return self.correct_count / self.total if self.total else 0

    @property
    def avg_time(self): return sum(h["time"] for h in self.history) / self.total if self.total else 0

    def recent(self, n: int = 3):
        recent = self.history[-n:]
        if not recent:
            return {"acc": 0, "time": 0, "count": 0}
        acc = sum(h["correct"] for h in recent) / len(recent)
        avg_t = sum(h["time"] for h in recent) / len(recent)
        return {"acc": acc, "time": avg_t, "count": len(recent)}

    def difficulty_path(self):
        return [h["difficulty"] for h in self.history]

    def per_difficulty_stats(self):
        summary: Dict[str, Dict[str, float]] = {}
        for entry in self.history:
            diff = entry["difficulty"]
            summary.setdefault(diff, {"count": 0, "correct": 0, "time": 0.0})
            summary[diff]["count"] += 1
            summary[diff]["correct"] += int(entry["correct"])
            summary[diff]["time"] += entry["time"]

        for diff, stats in summary.items():
            count = stats["count"]
            stats["accuracy"] = stats["correct"] / count if count else 0
            stats["avg_time"] = stats["time"] / count if count else 0
        return summary

    def summary(self):
        return {
            "total": self.total,
            "correct": self.correct_count,
            "accuracy": self.accuracy,
            "avg_time": self.avg_time,
            "per_difficulty": self.per_difficulty_stats(),
            "path": self.difficulty_path(),
        }
