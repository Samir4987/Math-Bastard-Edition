"""Phase 10 graphing engine. Safe expression parser; no eval/exec."""
import ast
import math
import operator

_FUNCTIONS = {
    "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "sqrt": math.sqrt, "abs": abs, "log": math.log,
    "ln": math.log, "exp": math.exp,
}
_BINOPS = {ast.Add: operator.add, ast.Sub: operator.sub,
           ast.Mult: operator.mul, ast.Div: operator.truediv,
           ast.Pow: operator.pow}
_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}

def compile_function(expression):
    """Compile a restricted expression in x; returns a callable f(x)."""
    try:
        tree = ast.parse(expression.replace("^", "**"), mode="eval")
    except SyntaxError as exc:
        raise ValueError("Invalid mathematical expression.") from exc
    def visit(node, x):
        if isinstance(node, ast.Expression): return visit(node.body, x)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.Name):
            if node.id == "x": return x
            if node.id == "pi": return math.pi
            if node.id == "e": return math.e
            raise ValueError(f"Unknown name: {node.id}")
        if isinstance(node, ast.BinOp) and type(node.op) in _BINOPS:
            return _BINOPS[type(node.op)](visit(node.left, x), visit(node.right, x))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
            return _UNARY[type(node.op)](visit(node.operand, x))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUNCTIONS and len(node.args) == 1 and not node.keywords:
            return _FUNCTIONS[node.func.id](visit(node.args[0], x))
        raise ValueError("Unsupported expression. Use numbers, x, + - * / ^, parentheses, and supported functions.")
    def function(x):
        value = visit(tree, float(x))
        return float(value)
    return function

def sample_function(expression, x_min, x_max, samples=500):
    """Return (x, y) samples; undefined or non-finite points have y=None."""
    x_min, x_max = float(x_min), float(x_max)
    if not math.isfinite(x_min) or not math.isfinite(x_max) or x_min >= x_max:
        raise ValueError("x_min and x_max must be finite, with x_min < x_max.")
    if not isinstance(samples, int) or not 2 <= samples <= 10000:
        raise ValueError("samples must be an integer from 2 to 10000.")
    fn = compile_function(expression)
    points = []
    for i in range(samples + 1):
        x = x_min + (x_max - x_min) * i / samples
        try:
            y = fn(x)
            if not math.isfinite(y) or abs(y) > 1e12: y = None
        except (ArithmeticError, ValueError, OverflowError):
            y = None
        points.append((x, y))
    return points

def calculate_at(expression, x):
    fn = compile_function(expression)
    try: result = fn(x)
    except (ArithmeticError, ValueError, OverflowError) as exc:
        raise ValueError("The function is undefined at this x-value.") from exc
    if not math.isfinite(result): raise ValueError("The function is not finite at this x-value.")
    return result

if __name__ == "__main__":
    print("MATH: BASTARD EDITION — PHASE 10 GRAPHING")
    try:
        expr = input("y = ")
        low = float(input("x minimum: "))
        high = float(input("x maximum: "))
        points = sample_function(expr, low, high, 20)
        for x, y in points: print(f"x={x:.4g}, y={y if y is not None else 'undefined'}")
    except Exception as error: print("Error:", error)
