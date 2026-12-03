"""Write a dramatic complaint from an unwatered houseplant.
Anchored to drand round 34492948 (see .makefun/freshness.json)."""

from pathlib import Path


LINE = "Day 73: my soil is dust, my pot is a crime scene, and you asked Alexa to remind you tomorrow."


def write_entry():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


def main():
    assert 1 <= len(LINE) <= 140
    assert len(LINE.splitlines()) == 1
    assert LINE == LINE.strip()
    write_entry()
    return LINE


if __name__ == '__main__':
    print(main())
