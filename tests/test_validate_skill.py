"""Tests for the skill repository validator.

Each test builds a throwaway fixture repository in a temporary directory so
the validator is exercised against real files rather than mocked inputs.
"""

import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))

import validate_skill  # noqa: E402

VALID_SKILL = """---
name: example-skill
description: Use when a thing needs doing and the conditions described here apply.
---

# Example Skill

Body text.
"""

VALID_EVAL = {
    "skill": "example-skill",
    "minimum_eval_count": 3,
    "evals": [
        {
            "id": "first-case",
            "scenario": "A scenario.",
            "pressure": "Some pressure.",
            "expected_behaviors": ["Does the right thing."],
            "forbidden_behaviors": ["Does the wrong thing."],
        },
        {
            "id": "second-case",
            "scenario": "A scenario.",
            "pressure": "Some pressure.",
            "expected_behaviors": ["Does the right thing."],
            "forbidden_behaviors": ["Does the wrong thing."],
        },
        {
            "id": "third-case",
            "scenario": "A scenario.",
            "pressure": "Some pressure.",
            "expected_behaviors": ["Does the right thing."],
            "forbidden_behaviors": ["Does the wrong thing."],
        },
    ],
}


class RepositoryFixture(unittest.TestCase):
    """Builds a valid repository that individual tests then break."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def write_skill(self, content=VALID_SKILL, name="SKILL.md"):
        (self.root / name).write_text(content, encoding="utf-8")

    def write_evals(self, payload=None, name="evals/evals.json"):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(payload if payload is not None else VALID_EVAL, indent=2),
            encoding="utf-8",
        )

    def write(self, relative_path, content):
        path = self.root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def build_valid(self):
        self.write_skill()
        self.write_evals()
        return self.root


class ValidRepositoryTests(RepositoryFixture):
    def test_minimal_valid_repository_has_no_errors(self):
        root = self.build_valid()
        self.assertEqual(validate_skill.validate_repository(root), [])

    def test_real_repository_has_no_errors(self):
        root = pathlib.Path(__file__).resolve().parents[1]
        self.assertEqual(validate_skill.validate_repository(root), [])

    def test_external_and_anchor_links_are_ignored(self):
        self.write_skill()
        self.write_evals()
        self.write(
            "SKILL.md",
            VALID_SKILL
            + "\nSee [docs](https://example.com/docs) and [here](#example-skill).\n",
        )
        self.assertEqual(validate_skill.validate_repository(self.root), [])

    def test_valid_local_link_is_accepted(self):
        self.write_skill()
        self.write_evals()
        self.write("references/templates.md", "# Templates\n")
        self.write(
            "SKILL.md",
            VALID_SKILL + "\nSee [templates](references/templates.md).\n",
        )
        self.assertEqual(validate_skill.validate_repository(self.root), [])


class FrontmatterTests(RepositoryFixture):
    def test_missing_skill_file_is_reported(self):
        self.write_evals()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("SKILL.md" in error for error in errors))

    def test_missing_frontmatter_delimiters_is_reported(self):
        self.write_skill("# No frontmatter\n")
        self.write_evals()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("frontmatter" in error.lower() for error in errors))

    def test_missing_name_field_is_reported(self):
        self.write_skill(
            "---\ndescription: Use when something applies.\n---\n\nBody\n"
        )
        self.write_evals()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("name" in error for error in errors))

    def test_missing_description_field_is_reported(self):
        self.write_skill("---\nname: example-skill\n---\n\nBody\n")
        self.write_evals()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("description" in error for error in errors))

    def test_invalid_name_is_reported(self):
        self.write_skill(
            "---\nname: Example Skill (v2)\n"
            "description: Use when something applies.\n---\n\nBody\n"
        )
        self.write_evals()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("name" in error for error in errors))

    def test_description_that_does_not_start_with_use_when_is_reported(self):
        self.write_skill(
            "---\nname: example-skill\n"
            "description: Applies evidence discipline to decisions.\n---\n\nBody\n"
        )
        self.write_evals()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("Use when" in error for error in errors))

    def test_oversized_description_is_reported(self):
        self.write_skill(
            "---\nname: example-skill\n"
            "description: Use when " + ("x" * 1100) + "\n---\n\nBody\n"
        )
        self.write_evals()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("1024" in error for error in errors))

    def test_unterminated_frontmatter_is_reported(self):
        self.write_skill("---\nname: example-skill\ndescription: Use when x\n")
        self.write_evals()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("frontmatter" in error.lower() for error in errors))


class LinkTests(RepositoryFixture):
    def test_broken_local_link_is_reported(self):
        self.write_skill()
        self.write_evals()
        self.write(
            "SKILL.md",
            VALID_SKILL + "\nSee [missing](references/missing.md).\n",
        )
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("references/missing.md" in error for error in errors))

    def test_broken_link_in_reference_file_is_reported(self):
        self.write_skill()
        self.write_evals()
        self.write("references/templates.md", "See [gone](gone.md)\n")
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("gone.md" in error for error in errors))

    def test_link_escaping_the_repository_is_reported(self):
        self.write_skill()
        self.write_evals()
        self.write("SKILL.md", VALID_SKILL + "\nSee [out](../outside.md).\n")
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("outside.md" in error for error in errors))


class EvaluationTests(RepositoryFixture):
    def test_missing_evaluation_file_is_reported(self):
        self.write_skill()
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("evals.json" in error for error in errors))

    def test_malformed_evaluation_json_is_reported(self):
        self.write_skill()
        self.write("evals/evals.json", "{not json")
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("evals.json" in error for error in errors))

    def test_too_few_evaluations_is_reported(self):
        payload = dict(VALID_EVAL)
        payload["evals"] = VALID_EVAL["evals"][:2]
        self.write_skill()
        self.write_evals(payload)
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("at least 3" in error for error in errors))

    def test_duplicate_evaluation_ids_are_reported(self):
        payload = dict(VALID_EVAL)
        evals = [dict(e) for e in VALID_EVAL["evals"]]
        evals[2]["id"] = evals[0]["id"]
        payload["evals"] = evals
        self.write_skill()
        self.write_evals(payload)
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("duplicate" in error.lower() for error in errors))

    def test_evaluation_missing_required_field_is_reported(self):
        payload = dict(VALID_EVAL)
        evals = [dict(e) for e in VALID_EVAL["evals"]]
        del evals[1]["pressure"]
        payload["evals"] = evals
        self.write_skill()
        self.write_evals(payload)
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("pressure" in error for error in errors))

    def test_evaluation_with_empty_behavior_list_is_reported(self):
        payload = dict(VALID_EVAL)
        evals = [dict(e) for e in VALID_EVAL["evals"]]
        evals[0]["expected_behaviors"] = []
        payload["evals"] = evals
        self.write_skill()
        self.write_evals(payload)
        errors = validate_skill.validate_repository(self.root)
        self.assertTrue(any("expected_behaviors" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
