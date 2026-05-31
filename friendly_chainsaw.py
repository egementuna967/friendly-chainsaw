#!/usr/bin/env python3
"""A tiny, dependency-free CLI that chops big goals into friendly steps."""

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass
from typing import Iterable


DEFAULT_GOALS = (
    "Write down the desired outcome in one sentence",
    "List the smallest next action that moves it forward",
    "Set a 15-minute timer and do only that action",
    "Record what changed and pick the next small step",
)

ENCOURAGEMENTS = (
    "Small cuts beat giant swings.",
    "Progress likes sharp focus and kind pacing.",
    "A friendly plan is easier to start than a perfect one.",
    "One clean cut at a time.",
)


@dataclass(frozen=True)
class Plan:
    """A friendly action plan for a goal."""

    goal: str
    steps: tuple[str, ...]
    encouragement: str

    def render(self) -> str:
        """Return the plan as readable Markdown-like text."""
        numbered_steps = "\n".join(
            f"{index}. {step}" for index, step in enumerate(self.steps, start=1)
        )
        return "\n".join(
            (
                f"Goal: {self.goal}",
                "",
                "Friendly cuts:",
                numbered_steps,
                "",
                self.encouragement,
            )
        )


def normalize_steps(steps: Iterable[str]) -> tuple[str, ...]:
    """Trim empty step strings and return a tuple."""
    cleaned = tuple(step.strip() for step in steps if step.strip())
    return cleaned or DEFAULT_GOALS


def build_plan(goal: str, steps: Iterable[str] = (), *, seed: int | None = None) -> Plan:
    """Build a deterministic-friendly plan when a seed is supplied."""
    rng = random.Random(seed)
    return Plan(
        goal=goal.strip() or "Make something better",
        steps=normalize_steps(steps),
        encouragement=rng.choice(ENCOURAGEMENTS),
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Chop a goal into a few friendly, actionable steps."
    )
    parser.add_argument("goal", nargs="?", default="Build something useful")
    parser.add_argument(
        "--step",
        action="append",
        default=[],
        help="Add a custom step. Repeat this flag for multiple steps.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Seed the encouragement picker for reproducible output.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    print(build_plan(args.goal, args.step, seed=args.seed).render())


if __name__ == "__main__":
    main()
