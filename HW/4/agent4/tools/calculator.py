"""Calculator 工具：安全求解算术表达式（仅允许数字运算，拒绝任意 Python 代码）。"""

import ast
import operator
from collections.abc import Callable

from langchain_core.tools import ArgsSchema, BaseTool
from pydantic import BaseModel, Field

_ALLOWED_BINOPS: dict[type, Callable] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}


class CalculatorInput(BaseModel):
    """Calculator 工具入参：expression。"""

    expression: str = Field(description="算术表达式，例如 (124 + 356) * 7.2")


def _eval_node(node: ast.AST) -> int | float:
    """递归求值 AST 节点；只允许数字常量、二元运算与一元正负号。"""
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError("仅支持数字常量")
        return node.value
    if isinstance(node, ast.BinOp):
        op_type = type(node.op)
        if op_type not in _ALLOWED_BINOPS:
            raise ValueError(f"不支持的运算: {op_type.__name__}")
        return _ALLOWED_BINOPS[op_type](_eval_node(node.left), _eval_node(node.right))
    if isinstance(node, ast.UnaryOp):
        if not isinstance(node.op, (ast.UAdd, ast.USub)):
            raise ValueError("不支持的一元运算")
        operand = _eval_node(node.operand)
        return +operand if isinstance(node.op, ast.UAdd) else -operand
    raise ValueError(f"不支持的表达式节点: {type(node).__name__}")


def evaluate_expression(expression: str) -> str:
    """安全求值算术表达式，返回字符串形式的结果。"""
    tree = ast.parse(expression, mode="eval")
    value = _eval_node(tree)
    return str(value)


class Calculator(BaseTool):
    """Calculator 工具：执行算术表达式，例如 (124 + 356) * 7.2 -> 3456.0。"""

    name: str = "calculator"
    description: str = "执行算术表达式并返回结果，例如 (124 + 356) * 7.2 -> 3456.0"
    args_schema: ArgsSchema | None = CalculatorInput

    def _run(self, expression: str) -> str:
        try:
            return evaluate_expression(expression)
        except Exception as exc:  # noqa: BLE001 - 任何求值错误都返回错误字符串
            return f"计算失败: {exc}"
