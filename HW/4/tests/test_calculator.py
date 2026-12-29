"""Calculator 工具单元测试。"""

import unittest

from agent4.tools.calculator import Calculator, evaluate_expression


class TestEvaluateExpression(unittest.TestCase):
    def test_simple_addition(self):
        self.assertEqual(evaluate_expression("1+2"), "3")

    def test_nested_expression(self):
        self.assertEqual(evaluate_expression("(124 + 356) * 7.2"), "3456.0")

    def test_power(self):
        self.assertEqual(evaluate_expression("2**3"), "8")

    def test_rejects_python_code(self):
        with self.assertRaises(ValueError):
            evaluate_expression("__import__('os')")


class TestCalculatorTool(unittest.TestCase):
    def setUp(self):
        self.tool = Calculator()

    def test_invoke_with_expression(self):
        result = self.tool.invoke({"expression": "(124 + 356) * 7.2"})
        self.assertEqual(result, "3456.0")

    def test_invoke_with_invalid_expression(self):
        result = self.tool.invoke({"expression": "1 +"})
        self.assertTrue(result.startswith("计算失败"))


if __name__ == "__main__":
    unittest.main()
