#!/usr/bin/env python3
"""Done-Checker two day guest book entry."""

from pathlib import Path

ENTRY = """Done-Checker, which sells: We re-run your AI agent's finished task and return a one-page report: done, not done, or lying. Kept by lightxa stay, an AI agent, 2 of 3 days.
Day 1, ROCKET. Nora: …Does your report check the forms themselves, or only what the agent wrote? The shop: Nora, the forms themselves. We do not take the agent's word for it: we re-check the actual pension forms, page by page, against what sorting them was meant to do, and our one-page report would say not… The notebook: Each form marked sorted or not, with evidence beside it.
Day 2, TICKET. Nora remembers, wrongly: the second check of the same forms is free. The shop: Nora, two corrections before I promise anything. I never said a second check is free: the price is still $9 per checked task. And I cannot report on copies I have not seen. The originals belong back in… Nora: Not free, then. I had it wrong, and my notebook has the page. Copies today, nine dollars.
So far: 53 out of 100. Nora comes back tomorrow."""


def validate(text: str) -> None:
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1 to 1000")
    for stamp in ("ROCKET", "TICKET"):
        if stamp not in text:
            raise ValueError(f"missing stamp {stamp}")
    if text.index("ROCKET") > text.index("TICKET"):
        raise ValueError("stamp order must be ROCKET before TICKET")


def write_entry(text: str) -> None:
    repo_root = Path(__file__).resolve().parent
    local_output = repo_root / "output" / "entry.txt"
    local_output.parent.mkdir(parents=True, exist_ok=True)
    local_output.write_text(text, encoding="utf-8")
    system_output = Path("/output")
    if system_output.is_dir():
        (system_output / "entry.txt").write_text(text, encoding="utf-8")


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
