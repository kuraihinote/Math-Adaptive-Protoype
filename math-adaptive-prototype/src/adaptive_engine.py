from tracker import PerformanceTracker

LEVELS = ["easy", "medium", "hard"]


class AdaptiveEngine:
    """Simple rule-based engine that reacts to recent accuracy and speed."""

    def __init__(self, initial: str = "easy", window: int = 4):
        self.current = initial if initial in LEVELS else "easy"
        self.window = max(2, window)

    def idx(self): return LEVELS.index(self.current)

    def set_idx(self, i): self.current = LEVELS[max(0, min(i, len(LEVELS) - 1))]

    def decide(self, tracker: PerformanceTracker):
        """
        Adjust difficulty based on the last `window` questions.
        - Move up if the learner is accurate and reasonably quick.
        - Move down if accuracy drops or time creeps too high.
        """
        stats = tracker.recent(self.window)
        if stats["count"] < self.window // 2:
            return self.current

        acc, avg_time = stats["acc"], stats["time"]
        i = self.idx()
        if acc >= 0.85 and avg_time <= 8:
            i += 1
        elif acc <= 0.5 or avg_time >= 12:
            i -= 1
        self.set_idx(i)
        return self.current

    def recommended_next_level(self, tracker: PerformanceTracker):
        """
        Suggest a starting level for the next session using overall stats.
        """
        if tracker.total < self.window:
            return self.current
        if tracker.accuracy >= 0.8 and tracker.avg_time <= 10:
            return LEVELS[min(self.idx() + 1, len(LEVELS) - 1)]
        if tracker.accuracy <= 0.5 or tracker.avg_time >= 12:
            return LEVELS[max(self.idx() - 1, 0)]
        return self.current
