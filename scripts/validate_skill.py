#!/usr/bin/env python3
"""Validate the structure of an Agent Skill repository.

Checks performed:
  - SKILL.md exists and carries well-formed YAML frontmatter.
  - The frontmatter name is a valid slug and the description is present,
    starts with "Use when", and fits within the 1024-character limit.
  - Every local Markdown link resolves inside the repository.
  - evals/evals.json exists, parses, and contains enough well-formed,
    uniquely identified evaluations.

Uses only the Python standard library. Run with:

    python3 scripts/validate_skill.py [repo-root]
"""

import json
import pathlib
import re
import sys

NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_DESCRIPTION_LENGTH = 1024
MAX_SKILL_BODY_LINES = 500
REQUIRED_EVAL_FIELDS = (
    "id",
    "scenario",
    "pressure",
    "expected_behaviors",
    "forbidden_behaviors",
)
LINK_PATTERN = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SKIP_DIRECTORIES = {".git", ".superpowers", "__pycache__", ".pytest_cache"}


def parse_frontmatter(text):
    """Return (fields, error). fields maps key -> value for simple scalars.

    Only flat ``key: value`` pairs are supported. A key whose value continues
    on following indented lines is reported as unsupported rather than being
    silently truncated, so a skill author is never told a multi-line
    description is shorter than it is.
    """
    if text.startswith("﻿"):
        return {}, (
            "SKILL.md starts with a byte order mark; the file must begin "
            "directly with the '---' frontmatter delimiter"
        )
    if not text.startswith("---\n"):
        return {}, "SKILL.md must start with YAML frontmatter delimited by '---'"

    end = text.find("\n---\n", 3)
    if end == -1:
        if text.rstrip().endswith("\n---"):
            end = len(text.rstrip()) - len("\n---")
        else:
            return {}, "SKILL.md frontmatter is not terminated by a '---' delimiter"

    block = text[4:end]
    fields = {}
    for line in block.splitlines():
        if not line.strip() or line.startswith(("#",)):
            continue
        if line[:1] in (" ", "\t"):
            # A continuation of the previous key. Only simple scalars are
            # supported, so record it rather than silently dropping content.
            key = next(
                (name for name in reversed(list(fields)) if name is not None),
                None,
            )
            if key:
                fields[key] = fields[key] + " " + line.strip()
            continue
        key, separator, value = line.partition(":")
        if not separator:
            continue
        fields[key.strip()] = value.strip().strip('"').strip("'")
    return fields, None


def check_skill_file(root, errors):
    """Validate SKILL.md frontmatter. Returns the parsed fields."""
    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        errors.append("SKILL.md is missing from the repository root")
        return {}

    text = skill_path.read_text(encoding="utf-8")
    fields, error = parse_frontmatter(text)
    if error:
        errors.append(error)
        return fields

    name = fields.get("name", "")
    if not name:
        errors.append("SKILL.md frontmatter is missing the required 'name' field")
    elif not NAME_PATTERN.match(name):
        errors.append(
            "SKILL.md 'name' must contain only lowercase letters, digits and "
            "single hyphens (got: %r)" % name
        )

    description = fields.get("description", "")
    if not description:
        errors.append(
            "SKILL.md frontmatter is missing the required 'description' field"
        )
    else:
        if not description.startswith("Use when"):
            errors.append(
                "SKILL.md 'description' must start with 'Use when' so agents can "
                "recognize when to load the skill"
            )
        if len(description) > MAX_DESCRIPTION_LENGTH:
            errors.append(
                "SKILL.md 'description' is %d characters; the limit is %d"
                % (len(description), MAX_DESCRIPTION_LENGTH)
            )

    body_lines = len(text.splitlines())
    if body_lines > MAX_SKILL_BODY_LINES:
        errors.append(
            "SKILL.md is %d lines; keep the body under %d lines and move detail "
            "into reference files" % (body_lines, MAX_SKILL_BODY_LINES)
        )

    return fields


def iter_markdown_files(root):
    for path in sorted(root.rglob("*.md")):
        if SKIP_DIRECTORIES.intersection(path.relative_to(root).parts):
            continue
        yield path


def is_inside(root, candidate):
    """True when candidate is root or lives under it.

    Written without pathlib.Path.is_relative_to, which requires Python 3.9.
    """
    try:
        candidate.relative_to(root)
    except ValueError:
        return False
    return True


def check_links(root, errors):
    """Every local Markdown link must resolve to a file inside the repository."""
    root = root.resolve()
    for markdown_path in iter_markdown_files(root):
        try:
            text = markdown_path.read_text(encoding="utf-8")
        except UnicodeDecodeError as error:
            errors.append(
                "%s is not valid UTF-8: %s"
                % (markdown_path.relative_to(root), error)
            )
            continue
        for match in LINK_PATTERN.finditer(text):
            target = match.group(1).strip()
            if not target:
                continue
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            relative = target.split("#", 1)[0]
            if not relative:
                continue
            resolved = (markdown_path.parent / relative).resolve()
            if not resolved.exists():
                errors.append(
                    "%s links to a missing file: %s"
                    % (markdown_path.relative_to(root), target)
                )
            elif not resolved.is_file():
                errors.append(
                    "%s links to a directory, not a file: %s"
                    % (markdown_path.relative_to(root), target)
                )
            elif not is_inside(root, resolved):
                errors.append(
                    "%s links outside the repository: %s"
                    % (markdown_path.relative_to(root), target)
                )


def check_evaluations(root, errors):
    """evals/evals.json must exist and contain well-formed unique evaluations."""
    evals_path = root / "evals" / "evals.json"
    if not evals_path.is_file():
        errors.append("evals/evals.json is missing")
        return

    try:
        payload = json.loads(evals_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        errors.append("evals/evals.json is not valid JSON: %s" % error)
        return

    if not isinstance(payload, dict):
        errors.append("evals/evals.json must contain a JSON object")
        return

    minimum = payload.get("minimum_eval_count", 3)
    evaluations = payload.get("evals")
    if not isinstance(evaluations, list):
        errors.append("evals/evals.json must contain an 'evals' list")
        return

    if len(evaluations) < minimum:
        errors.append(
            "evals/evals.json contains %d evaluations; at least %d are required"
            % (len(evaluations), minimum)
        )

    seen_ids = set()
    for index, evaluation in enumerate(evaluations):
        label = "evaluation %d" % index
        if not isinstance(evaluation, dict):
            errors.append("%s in evals/evals.json is not an object" % label)
            continue

        identifier = evaluation.get("id")
        if identifier:
            label = "evaluation %r" % identifier
            if identifier in seen_ids:
                errors.append(
                    "evals/evals.json has a duplicate evaluation id: %r" % identifier
                )
            seen_ids.add(identifier)

        for field in REQUIRED_EVAL_FIELDS:
            if field not in evaluation:
                errors.append("%s in evals/evals.json is missing %r" % (label, field))
                continue
            value = evaluation[field]
            if isinstance(value, str) and not value.strip():
                errors.append("%s in evals/evals.json has an empty %r" % (label, field))
            elif isinstance(value, list) and not value:
                errors.append(
                    "%s in evals/evals.json has an empty %r list" % (label, field)
                )


def validate_repository(root):
    """Return a list of validation errors. An empty list means the repo is valid."""
    root = pathlib.Path(root)
    errors = []
    check_skill_file(root, errors)
    check_links(root, errors)
    check_evaluations(root, errors)
    return errors


def main(argv):
    root = pathlib.Path(argv[1]) if len(argv) > 1 else pathlib.Path.cwd()
    if not root.is_dir():
        print("error: %s is not a directory" % root, file=sys.stderr)
        return 1

    errors = validate_repository(root)
    if errors:
        print("Skill validation failed with %d error(s):" % len(errors))
        for error in errors:
            print("  - %s" % error)
        return 1

    print("Skill validation passed: %s" % root)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
