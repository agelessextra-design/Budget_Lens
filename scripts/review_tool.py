#!/usr/bin/env python3
"""Local, provider-neutral helper for Civic Budget Second Lens.

This script never calls an AI service. It creates request folders, assembles
Markdown review packets, and checks completed reviews for required headings.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUESTS = ROOT / "requests"
TEMPLATE = REQUESTS / "_template"

REQUIRED_HEADINGS = [
    "1. Review status",
    "2. What the idea is trying to accomplish",
    "3. Strongest parts",
    "4. Alignment map",
    "5. Seven-lens findings",
    "6. Highest-value improvements",
    "7. Alternatives and trade-offs to examine",
    "8. Claims requiring verification",
    "9. Questions to carry forward",
    "10. Human and expert reviews still needed",
    "11. Closing reminder",
]

REQUIRED_LENSES = [
    "Need and evidence",
    "Strategic alignment",
    "Public value, access, and equity",
    "Financial stewardship",
    "Feasibility and capacity",
    "Risk, compliance, and resilience",
    "Support and decision readiness",
]

ALLOWED_READINESS = [
    "Well supported",
    "Developing",
    "Weakly supported",
    "Not enough information",
]


def safe_request_id(value: str) -> str:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{1,79}", value):
        raise ValueError(
            "Request ID must be 2-80 characters using letters, numbers, dots, "
            "underscores, or hyphens. Do not use spaces or sensitive information."
        )
    if value == "_template":
        raise ValueError("'_template' is reserved.")
    return value


def request_path(request_id: str) -> Path:
    return REQUESTS / safe_request_id(request_id)


def new_request(request_id: str) -> Path:
    destination = request_path(request_id)
    if destination.exists():
        raise FileExistsError(f"Request already exists: {destination}")
    shutil.copytree(TEMPLATE, destination)
    intake = destination / "REQUEST_INTAKE.md"
    text = intake.read_text(encoding="utf-8")
    intake.write_text(text.replace("- Request ID:", f"- Request ID: {request_id}", 1), encoding="utf-8")
    return destination


def read_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(path)
    return path.read_text(encoding="utf-8")


def build_packet(request_id: str) -> Path:
    request = request_path(request_id)
    if not request.is_dir():
        raise FileNotFoundError(f"Unknown request: {request_id}")

    parts = [
        ("START PROMPT", ROOT / "prompts" / "START_REVIEW.md"),
        ("REVIEWER INSTRUCTIONS", ROOT / "prompts" / "REVIEWER_INSTRUCTIONS.md"),
        ("STANDARD OUTPUT", ROOT / "output" / "STANDARD_OUTPUT.md"),
        ("ORGANIZATION PROFILE", ROOT / "organization_context" / "ORGANIZATION_PROFILE.md"),
        ("ORGANIZATION SOURCE REGISTER", ROOT / "organization_context" / "SOURCE_REGISTER.csv"),
        ("REQUEST INTAKE", request / "REQUEST_INTAKE.md"),
        ("REQUEST EVIDENCE REGISTER", request / "EVIDENCE_REGISTER.csv"),
    ]

    rendered = [
        "# Civic Budget Second Lens Review Packet",
        "",
        f"Request: `{request_id}`",
        "",
        "> This packet contains indexes and instructions. Referenced source files must also be attached or accessible. Do not claim to have reviewed an unavailable source.",
    ]
    for label, path in parts:
        rendered.extend(["", f"---\n\n## {label}\n", read_text(path).rstrip()])

    output = request / "outputs" / "REVIEW_PACKET.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(rendered) + "\n", encoding="utf-8")
    return output


def check_output(path_string: str) -> list[str]:
    path = Path(path_string).resolve()
    text = read_text(path)
    issues = [
        f"Missing heading: {heading}"
        for heading in REQUIRED_HEADINGS
        if heading.lower() not in text.lower()
    ]
    issues.extend(
        f"Missing lens: {lens}"
        for lens in REQUIRED_LENSES
        if lens.lower() not in text.lower()
    )
    if not any(term.lower() in text.lower() for term in ALLOWED_READINESS):
        issues.append("No allowed readiness term found")
    closing = "This review is a second lens, not a recommendation for approval or denial."
    if closing.lower() not in text.lower():
        issues.append("Required closing reminder is missing")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    new_parser = sub.add_parser("new", help="Create a request folder from the template")
    new_parser.add_argument("request_id")

    build_parser = sub.add_parser("build", help="Build a combined Markdown review packet")
    build_parser.add_argument("request_id")

    check_parser = sub.add_parser("check", help="Check a completed review for required headings")
    check_parser.add_argument("review_file")

    args = parser.parse_args()
    try:
        if args.command == "new":
            print(new_request(args.request_id))
        elif args.command == "build":
            print(build_packet(args.request_id))
        elif args.command == "check":
            missing = check_output(args.review_file)
            if missing:
                print("Output check failed:")
                for issue in missing:
                    print(f"- {issue}")
                return 1
            print("PASS: all required headings are present.")
    except (ValueError, FileExistsError, FileNotFoundError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
