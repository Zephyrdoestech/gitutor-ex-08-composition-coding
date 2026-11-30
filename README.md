# GITutor Lesson 8 (Coding): Build a Topic Readiness Report

## Task
Open `src/topic_summary.py` and implement:
1. `best_score(attempts)` — returns the highest score in `attempts`, or `None` if `attempts` is empty.
2. `summarize_topic(title, attempts, passing_score=75)` — composes `best_score(attempts)` and returns:
   ```python
   {
       "title": title,
       "attempts": len(attempts),
       "best_score": top,
       "passed": top is not None and top >= passing_score,
   }
   ```

## Run Tests Locally
```bash
python -m pip install pytest
python -m pytest -q
```
