from puzzle_generator import PuzzleGenerator
from tracker import PerformanceTracker
from adaptive_engine import AdaptiveEngine, LEVELS


def ask_int(prompt: str):
    """Read an integer or return None when the learner wants to quit."""
    while True:
        raw = input(prompt).strip()
        if raw.lower() in {"q", "quit", "exit"}:
            return None
        try:
            return int(raw)
        except ValueError:
            print("Please enter a number (or 'q' to stop).")


def choose_initial_level():
    raw = input("Initial difficulty (easy/medium/hard) [easy]: ").strip().lower()
    return raw if raw in LEVELS else "easy"


def run(num_questions: int = 10):
    print("=== Math Adventures ===")
    name = input("Learner name: ").strip() or "Learner"
    choice = choose_initial_level()

    gen = PuzzleGenerator()
    tracker = PerformanceTracker()
    engine = AdaptiveEngine(choice)

    print("\nType 'q' anytime to end the session.")

    for i in range(1, num_questions + 1):
        diff = engine.current
        puzzle = gen.generate(diff)
        print(f"\nQ{i} [{diff.title()}] {puzzle['question']}")

        tracker.start_question()
        ans = ask_int("Your answer: ")
        if ans is None:
            print("Ending session early.")
            break

        correct = ans == puzzle["answer"]
        tracker.end_question(diff, correct)
        print("Great job! Correct." if correct else f"Oops, correct answer is {puzzle['answer']}.")

        next_level = engine.decide(tracker)
        print(f"Next difficulty -> {next_level.title()}")

    print_summary(name, tracker, engine)


def print_summary(name: str, tracker: PerformanceTracker, engine: AdaptiveEngine):
    summary = tracker.summary()
    print("\n--- Session Summary ---")
    print(f"Learner: {name}")
    print(f"Questions answered: {summary['total']}")
    print(f"Accuracy: {round(summary['accuracy'] * 100, 1)}%")
    print(f"Average time/question: {summary['avg_time']:.2f}s")

    if summary["path"]:
        print("Difficulty path:", " -> ".join(summary["path"]))

    if summary["per_difficulty"]:
        print("\nBy difficulty:")
        for diff in LEVELS:
            stats = summary["per_difficulty"].get(diff)
            if not stats:
                continue
            print(
                f"  {diff.title():6} | "
                f"count={stats['count']:2d} "
                f"acc={stats['accuracy']*100:5.1f}% "
                f"avg_t={stats['avg_time']:.2f}s"
            )

    recommended = engine.recommended_next_level(tracker)
    print(f"\nRecommended starting level next time: {recommended.title()}")


if __name__ == "__main__":
    run()
