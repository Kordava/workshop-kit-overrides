"""Verify workshop-kit-overrides through the installed command."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class CommandTests(unittest.TestCase):
    """Compare command results with independently specified cases."""

    def test_examples(self):
        """Check valid outputs and diagnostic failures through JSON and process status."""
        cases = [('unchanged optional slot', {'template': {'id': 'clay-basic', 'slots': {'tool': 'loop', 'holder': None, 'consumables': 'clay'}}, 'overrides': {}}, {'template': 'clay-basic'}, None), ('one replacement', {'template': {'id': 'clay-basic', 'slots': {'tool': 'loop', 'holder': 'stand', 'consumables': 'clay'}}, 'overrides': {'tool': 'knife'}}, {'items': {'tool': 'knife', 'holder': 'stand', 'consumables': 'clay'}}, None), ('matching explicit selection', {'template': {'id': 'clay-basic', 'slots': {'tool': 'loop', 'holder': 'stand', 'consumables': 'clay'}}, 'overrides': {'tool': 'loop'}}, {'template': 'clay-basic'}, None), ('unknown slot', {'template': {'id': 'clay-basic', 'slots': {'tool': 'loop', 'holder': 'stand', 'consumables': 'clay'}}, 'overrides': {'shelf': 'one'}}, None, 'unknown slot: shelf')]
        with tempfile.TemporaryDirectory() as work:
            scenario = Path(work) / "scenario.json"
            for name, payload, expected, diagnostic in cases:
                with self.subTest(case=name):
                    scenario.write_text(json.dumps(payload), encoding="utf-8")
                    result = subprocess.run(["workshop-kit-overrides", scenario], capture_output=True,
                                            text=True, timeout=8)
                    if diagnostic is None:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(json.loads(result.stdout), expected)
                    else:
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, "")
                        self.assertIn(diagnostic, result.stderr)
