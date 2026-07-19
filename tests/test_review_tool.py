import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "review_tool.py"
SPEC = importlib.util.spec_from_file_location("review_tool", SCRIPT)
TOOL = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(TOOL)


class ReviewToolTests(unittest.TestCase):
    def test_safe_request_id_accepts_normal_id(self):
        self.assertEqual(TOOL.safe_request_id("FY28-example_1"), "FY28-example_1")

    def test_safe_request_id_rejects_path_traversal(self):
        with self.assertRaises(ValueError):
            TOOL.safe_request_id("../outside")

    def test_complete_output_passes(self):
        fixture = Path(__file__).parent / "fixtures" / "complete_review.md"
        self.assertEqual(TOOL.check_output(str(fixture)), [])

    def test_incomplete_output_reports_missing_sections(self):
        fixture = Path(__file__).parent / "fixtures" / "incomplete_review.md"
        self.assertGreater(len(TOOL.check_output(str(fixture))), 0)

    def test_output_without_lenses_fails(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False) as handle:
            handle.write("\n".join(f"## {heading}" for heading in TOOL.REQUIRED_HEADINGS))
            path = handle.name
        try:
            issues = TOOL.check_output(path)
            self.assertTrue(any("Missing lens" in issue for issue in issues))
        finally:
            Path(path).unlink()

    def test_packet_build_contains_core_layers(self):
        with tempfile.TemporaryDirectory() as temp:
            original_requests = TOOL.REQUESTS
            original_template = TOOL.TEMPLATE
            try:
                TOOL.REQUESTS = Path(temp) / "requests"
                TOOL.TEMPLATE = TOOL.ROOT / "requests" / "_template"
                TOOL.REQUESTS.mkdir()
                TOOL.new_request("FY28-mock")
                packet = TOOL.build_packet("FY28-mock")
                text = packet.read_text(encoding="utf-8")
                self.assertIn("REVIEWER INSTRUCTIONS", text)
                self.assertIn("STANDARD OUTPUT", text)
                self.assertIn("REQUEST INTAKE", text)
            finally:
                TOOL.REQUESTS = original_requests
                TOOL.TEMPLATE = original_template


if __name__ == "__main__":
    unittest.main()
