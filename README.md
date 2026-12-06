# GITutor Lesson 8 (Coding): Build a Topic Readiness Report

**Topic:** Function Composition · **Difficulty:** Beginner · **Language:** Python 3  
**Learning Objective:** Compose small helper functions cleanly using `return` values.

---

## Your Task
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

> **Rules:** Do not hard-code test outputs, and do not modify files in `tests/` or `.github/workflows/`.

---

## Repository Structure
- `src/topic_summary.py` — Starter file where you write your solution.
- `tests/test_topic_summary.py` — Automated `pytest` checks (`test_summarizes_passing_topic`, `test_handles_no_attempts`).
- `pytest.ini` — Pytest configuration.
- `.github/workflows/gitutor-report-results.yml` — Runs `pytest` on push and reports verified results to GITutor.

---

## Step-by-Step Instructions

### 1. Prerequisites
- **Python 3.10+** and **Git** installed on your computer.
- Your **GitHub username** linked in your GITutor **Profile** (or via **Connect GitHub**) so automated results are attributed to your account.

### 2. Clone the Repository
```bash
git clone https://github.com/Zephyrdoestech/gitutor-ex-08-composition-coding.git
cd gitutor-ex-08-composition-coding
```

### 3. Complete the Exercise
Open `src/topic_summary.py` in your editor and implement `best_score` and `summarize_topic`.

### 4. Run Automated Tests Locally
```bash
python -m pip install pytest
python -m pytest -v
```
Confirm all tests in `tests/test_topic_summary.py` pass before committing.

### 5. Commit & Push Your Work
```bash
git status
git add src/topic_summary.py
git commit -m "Complete Lesson 8 (coding)"
git push origin main
```

### 6. Verify Your Result in GITutor
1. Open the **Actions** tab in this repository on GitHub and confirm the **GITutor Exercise Grading** workflow passes.
2. Return to GITutor (**Roadmap**, **Lesson Workspace**, or **Learner Records**) to view your verified `PASSED` submission.
3. Both the **Coding** and **Debugging** exercises for Lesson 8 must pass to complete the 8-lesson Python beginner path (`100%`).

---

## Troubleshooting
- **`python` not recognized on Windows:** Try `py -m pip install pytest` and `py -m pytest -v`.
- **Results not showing in GITutor:** Verify your GitHub username in GITutor **Profile** matches the GitHub account that pushed the commit.
- **Tests fail on GitHub Actions after passing locally:** Make sure you did not edit `tests/` or `.github/workflows/` and that you committed and pushed `src/topic_summary.py`.
