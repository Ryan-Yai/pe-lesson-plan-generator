"""Command-line interface.

Usage:
    python -m pe_lesson_plan --grade 8 --sport football --lessons 8 --out unit.docx
    python -m pe_lesson_plan --grade 8 --sport football --lessons 8 --format md --out unit.md
    python -m pe_lesson_plan --list-sports
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from pe_lesson_plan import export_docx, generate_unit, list_sports, to_markdown


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="pe-lesson-plan",
        description="Generate a progressive PE unit plan and export it as DOCX / Markdown.",
    )
    parser.add_argument("--grade", type=int, default=8, help="Grade 1-12 (default: 8)")
    parser.add_argument("--sport", default="football",
                        help=f"Sport: {', '.join(list_sports())} (default: football)")
    parser.add_argument("--lessons", type=int, default=8, help="Lesson count 1-20 (default: 8)")
    parser.add_argument("--requirements", default="", help="Teaching requirements, e.g. 'focus on passing accuracy'")
    parser.add_argument("--duration", type=int, default=40, help="Minutes per lesson, 30-60 (default: 40)")
    parser.add_argument("--class-size", type=int, default=40, help="Students per class (default: 40)")
    parser.add_argument("--format", choices=["docx", "md"], default="docx")
    parser.add_argument("--out", default="unit.docx", help="Output file")
    parser.add_argument("--list-sports", action="store_true", help="List supported sports and exit")
    args = parser.parse_args(argv)

    if args.list_sports:
        print("Supported sports:")
        for name in list_sports():
            print(f"  - {name}")
        return 0

    try:
        plan = generate_unit(
            grade=args.grade,
            sport=args.sport,
            lesson_count=args.lessons,
            requirements=args.requirements,
            duration_minutes=args.duration,
            class_size=args.class_size,
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    out = Path(args.out)
    if args.format == "docx":
        export_docx(plan, out)
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(to_markdown(plan), encoding="utf-8")

    print(f"Generated {plan.lesson_count} lessons: {plan.title}")
    print(f"Saved to {out.resolve()}")
    for lesson in plan.lessons:
        print(f"  {lesson.number}. {lesson.topic}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
