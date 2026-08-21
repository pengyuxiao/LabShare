import json
from pathlib import Path
import importlib.util
import tempfile
import unittest

SCRIPT = Path(__file__).parents[1] / 'scripts' / 'v3_baseline.py'
spec = importlib.util.spec_from_file_location('v3_baseline', SCRIPT)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def write_rows(path, count):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(''.join(json.dumps({'id': f'REQ-{i}'}) + '\n' for i in range(count)), encoding='utf-8')

class RequirementCheckpointTest(unittest.TestCase):
    def test_missing_directory_and_file(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(mod.read_jsonl(Path(d) / 'raw' / 'requirement_predictions.jsonl'), [])

    def test_missing_file_and_empty_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'raw' / 'requirement_predictions.jsonl'
            p.parent.mkdir(); self.assertEqual(mod.read_jsonl(p), [])
            p.touch(); self.assertEqual(mod.read_jsonl(p), [])

    def test_partial_resume(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'requirement_predictions.jsonl'; write_rows(p, 37)
            self.assertEqual(len(mod.read_jsonl(p)), 37); self.assertEqual(len(mod.done(p)), 37)

    def test_reset_semantics(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'requirement_predictions.jsonl'; write_rows(p, 100); p.unlink()
            self.assertEqual(mod.read_jsonl(p), []); self.assertEqual(mod.done(p), set())

if __name__ == '__main__': unittest.main()
