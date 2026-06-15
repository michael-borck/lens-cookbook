"""Compute summary statistics for a set of student grades.

Task: read a list of (name, score) pairs and report the class average, the
highest and lowest scorer, and how many students passed (>= 50).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ClassSummary:
    average: float
    top: str
    bottom: str
    passed: int
    total: int


def summarise(grades: dict[str, float], pass_mark: float = 50.0) -> ClassSummary:
    """Summarise a name -> score mapping. Raises ValueError on an empty class."""
    if not grades:
        raise ValueError("no grades to summarise")
    average = sum(grades.values()) / len(grades)
    top = max(grades, key=grades.__getitem__)
    bottom = min(grades, key=grades.__getitem__)
    passed = sum(1 for score in grades.values() if score >= pass_mark)
    return ClassSummary(average, top, bottom, passed, len(grades))


def main() -> None:
    grades = {"Ada": 82.0, "Ben": 64.0, "Cleo": 48.0, "Dan": 91.0}
    summary = summarise(grades)
    print(f"Average: {summary.average:.1f}")
    print(f"Top: {summary.top}, Bottom: {summary.bottom}")
    print(f"Passed: {summary.passed}/{summary.total}")


if __name__ == "__main__":
    main()
