"""Command-line interface for the CoChem-CURE course profiles & pathways registry."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from typing import Any

from cochem_cure.provider import (
    cure_provider,
    get_course_milestones,
    get_course_pathway,
    get_course_profile,
    list_courses,
    validate_course_id,
)


def _dump_json(payload: Any) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="cochem-cure",
        description=(
            "CoChem-CURE canonical course profiles, milestones, and pathways CLI."
        ),
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        default=False,
        help="Emit machine-readable JSON output.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    def _add_json_flag(subparser: argparse.ArgumentParser) -> None:
        subparser.add_argument(
            "--json",
            action="store_true",
            dest="as_json",
            default=argparse.SUPPRESS,
            help="Emit machine-readable JSON output.",
        )

    p_info = subparsers.add_parser(
        "info",
        help="Show CoChem-CURE course provider metadata and operations.",
    )
    _add_json_flag(p_info)

    p_list = subparsers.add_parser(
        "list-courses",
        help="List all registered CoChem-CURE courses.",
    )
    _add_json_flag(p_list)

    p_show = subparsers.add_parser(
        "show-course",
        help="Show the full profile for a specific course.",
    )
    p_show.add_argument("course_id", help="Course ID or alias (e.g., CHEM312L).")
    _add_json_flag(p_show)

    p_pathway = subparsers.add_parser(
        "pathway",
        help="Show the ordered pathway modules and guide metadata for a course.",
    )
    p_pathway.add_argument("course_id", help="Course ID or alias (e.g., CHEM490).")
    _add_json_flag(p_pathway)

    p_milestones = subparsers.add_parser(
        "milestones",
        help="Show structured FactLedger milestones for a course.",
    )
    p_milestones.add_argument("course_id", help="Course ID or alias (e.g., CHEM311).")
    _add_json_flag(p_milestones)

    p_guide = subparsers.add_parser(
        "guide",
        help="Print the bundled step-by-step Markdown guide for a course.",
    )
    p_guide.add_argument("course_id", help="Course ID or alias (e.g., CHEM311).")
    _add_json_flag(p_guide)

    p_validate = subparsers.add_parser(
        "validate-course-id",
        help="Validate and normalize a course ID to its canonical identifier.",
    )
    p_validate.add_argument("course_id", help="Course ID or alias to validate.")
    _add_json_flag(p_validate)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the `cochem-cure` CLI and return a POSIX exit status code."""
    parser = _build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    as_json: bool = bool(getattr(args, "as_json", False))

    if args.command == "info":
        payload = cure_provider()
        if as_json:
            print(_dump_json(payload))
        else:
            print(
                f"{payload['distribution']} {payload['version']} "
                f"({payload['schema']})"
            )
            print(f"Repository: {payload['repository']}")
            print(f"Courses: {', '.join(payload['allowed_course_ids'])}")
            print(f"Operations: {', '.join(payload['operations'])}")
        return 0

    if args.command == "list-courses":
        courses = list_courses()
        if as_json:
            print(_dump_json(courses))
        else:
            for course in courses:
                print(
                    f"{course['course_id']} ({course['display_code']}): "
                    f"{course['title']} — {course['institution']}"
                )
        return 0

    if args.command == "show-course":
        try:
            profile = get_course_profile(args.course_id)
        except KeyError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        if as_json:
            print(_dump_json(profile))
        else:
            print(f"{profile['course_id']} — {profile['title']}")
            print(f"Institution: {profile['institution']}")
            print(f"Collaborator: {profile['collaborator_institution']}")
            print(f"Summary: {profile['summary']}")
            print(f"Guide: {profile['guide_filename']}")
        return 0

    if args.command == "pathway":
        try:
            pathway = get_course_pathway(args.course_id)
        except KeyError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        if as_json:
            print(_dump_json(pathway))
        else:
            print(f"{pathway['course_id']} Pathway — {pathway['title']}")
            for mod in pathway["modules"]:
                print(f"  - [{mod['id']}] {mod['title']}: {mod['objective']}")
            print(f"Guide: {pathway['guide_filename']}")
        return 0

    if args.command == "milestones":
        try:
            milestones = get_course_milestones(args.course_id)
        except KeyError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        if as_json:
            print(_dump_json(milestones))
        else:
            for item in milestones:
                weeks = f" ({item['weeks']})" if "weeks" in item else ""
                print(f"- {item['milestone_id']}{weeks}: {item['title']}")
        return 0

    if args.command == "guide":
        try:
            pathway = get_course_pathway(args.course_id)
        except KeyError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        if as_json:
            print(
                _dump_json(
                    {
                        "course_id": pathway["course_id"],
                        "guide_filename": pathway["guide_filename"],
                        "guide_markdown": pathway["guide_markdown"],
                    }
                )
            )
        else:
            print(pathway["guide_markdown"], end="")
        return 0

    if args.command == "validate-course-id":
        try:
            canonical = validate_course_id(args.course_id)
        except ValueError as exc:
            if as_json:
                print(
                    _dump_json(
                        {
                            "valid": False,
                            "input": args.course_id,
                            "course_id": None,
                            "error": str(exc),
                        }
                    )
                )
            else:
                print(f"Error: {exc}", file=sys.stderr)
            return 1
        if as_json:
            print(
                _dump_json(
                    {
                        "valid": True,
                        "input": args.course_id,
                        "course_id": canonical,
                    }
                )
            )
        else:
            print(canonical)
        return 0

    parser.error(f"Unsupported command: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
