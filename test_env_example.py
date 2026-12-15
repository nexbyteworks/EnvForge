import unittest
from env_example import template


class TemplateTests(unittest.TestCase):
    def test_remove_values(self):
        self.assertEqual(template("# comment\nexport TOKEN=a=b\n PORT = 3000\nTOKEN=x"), "TOKEN=\nPORT=\n")

    def test_invalid_line(self):
        with self.assertRaisesRegex(ValueError, "^Unsupported entry on line 2$"):
            template("A=b\nprivate text")

    def test_empty(self):
        self.assertEqual(template(""), "")
