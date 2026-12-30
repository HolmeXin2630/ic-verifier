"""Check the files users get from an actual skills installation."""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = (ROOT / "skills/env-builder", ROOT / "skills/testplan")
ENV_BUILDER_GUIDES = {
    "assertion-verification.md",
    "coding-standards.md",
    "design-patterns.md",
    "review-framework.md",
    "uvc-construction.md",
}


class InstallationTest(unittest.TestCase):
    def test_testplan_method_index(self):
        """Keep the public guide in sync when numbered steps move."""
        guide = ROOT / "docs/testplan/TESTPLAN-METHOD.md"
        method = ROOT / "skills/testplan/references/method.md"
        text = method.read_text(encoding="utf-8")
        titles = re.findall(r"^## (\d+\. .+)$", text, re.MULTILINE)
        self.assertTrue(titles)
        # These headings use plain text, digits and Chinese punctuation.
        fragments = [re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
                     for title in titles]
        method_link = Path(os.path.relpath(method, guide.parent)).as_posix()
        links = re.findall(r"\]\(" + re.escape(method_link) + r"#([^)]+)\)",
                           guide.read_text(encoding="utf-8"))
        self.assertEqual(links, fragments)

    def test_skill_references_resolve_inside_package(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.check_skill_references(skill)

    def check_skill_references(self, skill):
        entry = skill / "SKILL.md"
        self.assertTrue(entry.is_file(), entry)
        for doc in skill.rglob("*.md"):
            text = doc.read_text(encoding="utf-8")
            for old_root in ("<project_root>/knowledge/", "~/.claude/skills/"):
                self.assertNotIn(old_root, text, f"{doc} uses {old_root}")
            references = re.findall(r"`(references/[\w./-]+)`", text)
            guides = re.findall(r"\{knowledge_dir\}/([\w.-]+\.md)", text)
            targets = [skill / path for path in references]
            targets += [skill / "knowledge" / path for path in guides]
            links = re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text)
            targets += [doc.parent / path for path in links if "://" not in path]
            if doc == entry:
                self.assertTrue(
                    any(skill / "references" in path.parents and path.suffix == ".md"
                        for path in targets),
                    f"{entry} should point to a guide in references/",
                )
            for target in targets:
                self.assertTrue(target.is_file(), f"{doc} points to missing {target}")
                self.assertIn(skill, target.resolve().parents, f"{doc} points outside skill")

    def check_install(self, scope, agent, directory):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.check_skill_install(skill, scope, agent, directory)

    def check_skill_install(self, skill, scope, agent, directory):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / "home"
            project = Path(tmp) / "project"
            home.mkdir()
            project.mkdir()
            result = subprocess.run(
                ["skills", "add", str(ROOT), "--skill", skill.name,
                 "--agent", agent, f"--{scope}", "-y"],
                cwd=project,
                env={"HOME": str(home), "PATH": os.environ["PATH"],
                     "XDG_CONFIG_HOME": str(home / ".config"),
                     "DISABLE_TELEMETRY": "1", "DO_NOT_TRACK": "1"},
                text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stdout)
            installed = (home if scope == "global" else project) / directory / "skills"
            names = {p.parent.name for p in installed.glob("*/SKILL.md")}
            self.assertEqual(names, {skill.name}, result.stdout)
            dest = installed / skill.name
            if skill.name == "env-builder":
                guides = {p.name for p in (dest / "knowledge").glob("*.md")}
                self.assertFalse(ENV_BUILDER_GUIDES - guides,
                                 f"Missing {ENV_BUILDER_GUIDES - guides}\n{result.stdout}")
            for source in skill.rglob("*"):
                if not source.is_file():
                    continue
                copy = dest / source.relative_to(skill)
                self.assertIn(dest, copy.resolve().parents, copy)
                self.assertTrue(copy.is_file(), f"Missing {copy}\n{result.stdout}")
                self.assertEqual(source.read_bytes(), copy.read_bytes(), copy)

    def test_codex_project_install(self):
        self.check_install("project", "codex", ".agents")

    def test_codex_global_install(self):
        self.check_install("global", "codex", ".agents")

    def test_claude_project_install(self):
        self.check_install("project", "claude-code", ".claude")

    def test_claude_global_install(self):
        self.check_install("global", "claude-code", ".claude")
