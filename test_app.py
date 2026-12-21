import unittest
import app


class TestCases(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(app.register({},"a"," Tea ") == {"a":"tea"})

    def test_case_2(self):
        self.assertTrue(app.register({"a":"tea"},"a","TEA") == {"a":"tea"})

    def test_case_3(self):
        self.assertTrue(len(app.register({"a":"tea"},"b","coffee")) == 2)

    def test_rejection(self):
        with self.assertRaises(ValueError):
            app.register({"a":"tea"},"b","TEA")
