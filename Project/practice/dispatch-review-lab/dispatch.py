"""Toy proposal, independent review, and recovery for a bike-shop queue."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Job:
    name: str
    minutes: int
    value: int


@dataclass(frozen=True)
class Case:
    name: str
    available: int
    jobs: tuple[Job, ...]


CASES = (
    Case("Varied repairs", 60, (
        Job("wheel", 50, 10), Job("brake", 30, 9), Job("chain", 30, 8),
    )),
    Case("One high-priority repair", 45, (
        Job("hub", 45, 11), Job("light", 12, 3), Job("bell", 12, 3),
    )),
    Case("Last-minute slot", 35, (
        Job("rim", 40, 12), Job("tire", 15, 6), Job("seat", 10, 5),
    )),
)


def propose(jobs: Iterable[Job], budget: int, *, by_density: bool = False) -> tuple[Job, ...]:
    def key(job: Job) -> tuple[float, str]:
        score = job.value / job.minutes if by_density else job.value
        return (-score, job.name)

    selected = []
    for job in sorted(jobs, key=key):
        if job.minutes <= budget:
            selected.append(job)
            budget -= job.minutes
    return tuple(selected)


def review(plan: tuple[Job, ...], case: Case) -> tuple[int, int]:
    if len(set(plan)) != len(plan) or any(job not in case.jobs for job in plan):
        raise ValueError("plan contains duplicate or unknown jobs")
    minutes = sum(job.minutes for job in plan)
    if minutes > case.available:
        raise ValueError("plan exceeds available time")
    return sum(job.value for job in plan), minutes


def compare(case: Case) -> tuple[tuple[Job, ...], tuple[Job, ...], tuple[Job, ...]]:
    highest_value = propose(case.jobs, case.available)
    value_per_minute = propose(case.jobs, case.available, by_density=True)
    def rank(plan: tuple[Job, ...]) -> tuple[int, int]:
        value, minutes = review(plan, case)
        return value, -minutes

    best = max((highest_value, value_per_minute), key=rank)
    return highest_value, value_per_minute, best


def main() -> None:
    for case in CASES:
        selections = []
        for plan in compare(case):
            value, minutes = review(plan, case)
            names = ", ".join(job.name for job in plan) or "none"
            selections.append(f"{names}: {value} pts in {minutes} min")
        print(f"{case.name} ({case.available} min)")
        for label, selection in zip(("highest value", "value/minute", "review choice"), selections):
            print(f"  {label:>13}: {selection}")


if __name__ == "__main__":
    main()
