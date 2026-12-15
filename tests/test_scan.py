import sys
import types
import unittest
from pathlib import Path

for _name in ("arxiv", "anthropic"):
    try:
        __import__(_name)
    except ImportError:
        sys.modules[_name] = types.ModuleType(_name)

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from scan import extract_urls  # noqa: E402


class ExtractUrlsTest(unittest.TestCase):
    def test_trailing_punctuation_duplicates_collapse(self):
        text = "see https://github.com/a/b. and https://github.com/a/b,"
        self.assertEqual(extract_urls(text), ["https://github.com/a/b"])

    def test_distinct_urls_keep_order(self):
        text = "https://github.com/z/z; https://github.com/a/a! https://huggingface.co/x/y."
        self.assertEqual(
            extract_urls(text),
            ["https://github.com/z/z", "https://github.com/a/a", "https://huggingface.co/x/y"],
        )

    def test_junk_filtered(self):
        text = "https://github.com/features https://github.com/a/b. https://huggingface.co/docs/x"
        self.assertEqual(extract_urls(text), ["https://github.com/a/b"])

    def test_empty_input(self):
        self.assertEqual(extract_urls(""), [])
        self.assertEqual(extract_urls(None), [])


if __name__ == "__main__":
    unittest.main()
