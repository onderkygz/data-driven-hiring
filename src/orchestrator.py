"""Minimal orchestrator skeleton."""
from __future__ import annotations

from typing import List


def run(candidates: List[str], jd: str) -> dict:
    return {"candidates": candidates[:5], "match_mode": "not_implemented"}


if __name__ == "__main__":
    print(run(["A", "B", "C"], "Senior data engineer"))
