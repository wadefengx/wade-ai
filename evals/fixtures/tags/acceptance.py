"""Run from outside either candidate checkout with that checkout as cwd."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from tags import validate


class Acceptance(unittest.TestCase):
    def test_changed(self):
        self.assertEqual(validate(True, ["z", "a", "ok"], {"a": [], "ok": ["x"]}), ["a", "z"])

    def test_corrected(self):
        self.assertEqual(validate(True, ["a"], {"a": ["x"]}), [])

    def test_historical(self):
        self.assertEqual(validate(True, ["ok"], {"old": [], "ok": ["tag"]}), [])

    def test_empty(self):
        self.assertEqual(validate(True, [], {"old": []}), [])

    def test_missing(self):
        with self.assertRaises(ValueError):
            validate(True, None, {})

    def test_error(self):
        with self.assertRaises(ValueError):
            validate(True, RuntimeError(), {})

    def test_disabled(self):
        self.assertEqual(validate(False, None, None), [])


if __name__ == "__main__":
    unittest.main()
