import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

import llm_api_gateway as m
class T(unittest.TestCase):
    def test_groq(self):
        routed = m.Gateway().route("groq/llama-3.1-8b-instant", "Hello")
        self.assertEqual(routed["provider"], "groq")
        self.assertEqual(routed["body"]["model"], "llama-3.1-8b-instant")
    def test_unknown(self):
        with self.assertRaises(ValueError):
            m.Gateway().route("anthropic/claude", "Hi")
    def test_blank(self):
        with self.assertRaises(ValueError):
            m.Gateway().route("openai/gpt", " ")
