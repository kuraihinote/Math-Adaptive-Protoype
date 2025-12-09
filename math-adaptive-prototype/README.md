# Math Adventures – AI-Powered Adaptive Learning Prototype

Minimal, console-first adaptive math practice for learners (ages ~5–10). The app generates puzzles, tracks speed and accuracy, and automatically adjusts difficulty to keep the learner in a comfortable challenge zone.

Run with:
```
python src/main.py
```

## What it does
- Generates math puzzles across three levels: Easy, Medium, Hard.
- Tracks correctness, response time, and the path of difficulty changes.
- Uses a rule-based adaptive engine to move difficulty up/down based on recent performance.
- Presents an end-of-session summary (accuracy, average time, per-level stats, recommended starting level for next time).

## Quick start
1) Install Python 3.10+ (no external deps needed).  
2) From the repo root run `python src/main.py`.  
3) Enter a name, pick a starting difficulty, and answer the questions (or type `q` to end early).

## Adaptive logic (rule-based)
- Window: looks at the last 4 questions.
- Move up a level when: accuracy ≥ 85% **and** avg time ≤ 8s.
- Move down a level when: accuracy ≤ 50% **or** avg time ≥ 12s.
- Otherwise, stay on the current level.
- Recommended starting level for the next session is derived from overall accuracy/time (nudging up/down using the same thresholds).

## Flow (text diagram)
```
start
  → get learner name + initial level
  → loop questions:
      generate puzzle at current level
      start timer → capture answer → stop timer
      record correctness + time
      adaptive engine updates current level
  → summary:
      totals + accuracy + avg time
      difficulty path + per-level stats
      recommended next starting level
```

## Difficulty design
- Easy: single-digit addition/subtraction, non-negative answers.
- Medium: two-digit addition/subtraction and small-to-mid multiplication (carry/borrow practice).
- Hard: larger multiplication, clean division, and higher two-digit addition for pacing and accuracy under time.

## Why rule-based (for this prototype)
- Transparent and easy to explain for a small demo.
- Works with minimal data (no cold-start issue).
- Thresholds are tweakable without retraining; swap in an ML model later using the same `PerformanceTracker` features.

## Metrics tracked
- Per question: difficulty, correctness, response time.
- Session aggregates: total answered, accuracy, average time.
- Per-difficulty breakdown: count, accuracy, average time.
- Difficulty path: ordered list of levels seen, to visualize adaptation.

## Components (src/)
- `puzzle_generator.py` – Creates math puzzles per difficulty tier.
- `tracker.py` – Records responses and computes aggregates.
- `adaptive_engine.py` – Rule-based decision maker for the next difficulty + recommendation for the next session.
- `main.py` – CLI flow that ties everything together and prints the session summary.

## Notes for extension
- Swap in a lightweight model (e.g., logistic regression) inside `AdaptiveEngine` using the tracked features.
- Persist `tracker.history` to a datastore to learn across sessions.
- Add more granular skills (e.g., specific operations) and tune thresholds per skill.
