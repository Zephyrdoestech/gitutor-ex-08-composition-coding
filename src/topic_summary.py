def best_score(attempts: list[float]):
    """Return the highest score in attempts, or None if empty."""
    raise NotImplementedError("Implement best_score.")


def summarize_topic(title: str, attempts: list[float], passing_score: float = 75) -> dict:
    """Return a summary dict using best_score(attempts)."""
    raise NotImplementedError("Implement summarize_topic composing best_score.")
