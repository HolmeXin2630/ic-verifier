"""Compile the actual examples from the skill with small, self-checking benches."""
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


TESTS = Path(__file__).resolve().parent
GUIDES = TESTS.parent / "skills/env-builder/knowledge"


class KnowledgeExamplesTest(unittest.TestCase):
    def example(self, guide, declaration):
        text = (GUIDES / guide).read_text(encoding="utf-8")
        blocks = re.findall(r"^```systemverilog\n(.*?)^```$", text, re.M | re.S)
        matches = [code for code in blocks if declaration in code]
        self.assertEqual(len(matches), 1, f"Expected one {declaration} example in {guide}")
        return matches[0]

    def simulate(self, top, guide, declaration):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp)
            (work / f"{top}.svh").write_text(self.example(guide, declaration), encoding="utf-8")
            build = subprocess.run(
                ["verilator", "--binary", "--timing", "--assert", "-j", "2",
                 "--top-module", top, str(TESTS / "sv" / f"{top}.sv")],
                cwd=work, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                timeout=180,
            )
            self.assertEqual(build.returncode, 0, build.stdout)
            run = subprocess.run(
                [str(work / "obj_dir" / f"V{top}")],
                cwd=work, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                timeout=15,
            )
            self.assertEqual(run.returncode, 0, run.stdout)
            self.assertEqual(run.stdout.splitlines().count(f"PASS {top}"), 1, run.stdout)

    def test_apb_address_stability(self):
        self.simulate("apb", "coding-standards.md", "property apb_stable_addr;")

    def test_scoreboard_matching_and_drain(self):
        self.simulate("scoreboard", "design-patterns.md", "class ooo_scoreboard ")

    def test_width_specializations(self):
        self.simulate("packaging", "uvc-construction.md", "package width_example_pkg;")

    @unittest.skipUnless(os.environ.get("UVM_HOME"), "set UVM_HOME for UVM integration lint")
    def test_uvc_examples_compile_together(self):
        src = Path(os.environ["UVM_HOME"]).resolve() / "src"
        self.assertTrue((src / "uvm_pkg.sv").is_file(), f"Missing {src}/uvm_pkg.sv")
        guide = "uvc-construction.md"
        sources = {"my_uvc_pkg.sv": self.example(guide, "package my_uvc_pkg;"),
                   "my_agent.sv": self.example("design-patterns.md", "`uvm_component_utils(my_agent)")}
        for name in ("transaction", "config", "sequencer", "driver", "monitor", "coverage"):
            sources[f"my_{name}.sv"] = self.example(guide, f"class my_{name} extends")
        sources["my_sequence.sv"] = "\n".join(
            self.example(guide, f"class my_{kind}_sequence extends")
            for kind in ("base", "directed", "random", "error")
        )
        for name in ("ordered_scoreboard", "ooo_scoreboard"):
            sources[f"{name}.sv"] = self.example("design-patterns.md", f"class {name} extends")
        with tempfile.TemporaryDirectory() as tmp:
            for name, contents in sources.items():
                Path(tmp, name).write_text(contents, encoding="utf-8")
            # UVM field and sequence macros expand to width conversions and constant casts.
            subprocess.run(
                ["verilator", "--lint-only", "--timing", "-DUVM_NO_DPI",
                 "-Wno-WIDTHEXPAND", "-Wno-WIDTHTRUNC", "-Wno-CASTCONST",
                 f"-I{src}", str(src / "uvm_pkg.sv"), str(TESTS / "sv/uvc.sv"),
                 "--top-module", "uvc"], cwd=tmp, check=True, timeout=120,
            )
