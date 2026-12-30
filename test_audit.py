from io import StringIO
import unittest
from audit import audit


class AuditTest(unittest.TestCase):
    def test_duplicates(self):
        result = list(audit(StringIO('name,email\n"A,B",a@example.org\nC,A@example.org')))
        self.assertEqual(result[-1]["clean"], 1)
        self.assertNotIn("@", str(result))

    def test_empty(self):
        self.assertEqual(list(audit(StringIO("name,email\n")))[0]["rows"], 0)

    def test_wrong_header(self):
        with self.assertRaises(ValueError):
            list(audit(StringIO("email,email\n")))
