"""Phase 13 scientific calculator. Safe expression parser; no eval/exec."""
import ast
import math
import operator

BINARY = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
          ast.Div: operator.truediv, ast.Pow: operator.pow}
UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}
FUNCTIONS = {
    "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "asin": math.asin, "acos": math.acos, "atan": math.atan,
    "sqrt": math.sqrt, "cbrt": lambda x: math.copysign(abs(x) ** (1/3), x),
    "log": math.log10, "ln": math.log, "exp": math.exp,
    "abs": abs, "floor": math.floor, "ceil": math.ceil, "round": round,
}

class ScientificError(ValueError):
    pass

def calculate(expression, angle="deg", ans=0):
    """Evaluate a numeric expression. Trig input/output follows angle mode."""
    if angle not in ("deg", "rad"):
        raise ScientificError("Angle mode must be 'deg' or 'rad'.")
    try:
        tree = ast.parse(expression.replace("^", "**"), mode="eval")
        def visit(node):
            if isinstance(node, ast.Expression): return visit(node.body)
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return float(node.value)
            if isinstance(node, ast.Name):
                names = {"pi": math.pi, "e": math.e, "Ans": float(ans)}
                if node.id not in names: raise ScientificError(f"Unknown constant: {node.id}")
                return names[node.id]
            if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
                a, b = visit(node.left), visit(node.right)
                if isinstance(node.op, ast.Div) and b == 0: raise ScientificError("Division by zero.")
                if isinstance(node.op, ast.Pow) and abs(b) > 1000: raise ScientificError("Exponent magnitude is limited to 1000.")
                return BINARY[type(node.op)](a, b)
            if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
                return UNARY[type(node.op)](visit(node.operand))
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords and len(node.args) == 1:
                name, x = node.func.id, visit(node.args[0])
                if name == "factorial":
                    if not x.is_integer() or not 0 <= x <= 170: raise ScientificError("factorial requires an integer from 0 to 170.")
                    return float(math.factorial(int(x)))
                if name not in FUNCTIONS: raise ScientificError(f"Unknown function: {name}")
                if name in ("sin", "cos", "tan") and angle == "deg": x = math.radians(x)
                if name in ("asin", "acos", "atan"):
                    result = FUNCTIONS[name](x)
                    return math.degrees(result) if angle == "deg" else result
                return FUNCTIONS[name](x)
            raise ScientificError("Unsupported expression. Use numbers, operators, constants and listed functions.")
        value = float(visit(tree))
        if not math.isfinite(value): raise ScientificError("Result is not finite.")
        return value
    except ScientificError:
        raise
    except (SyntaxError, ZeroDivisionError, ValueError, OverflowError) as exc:
        raise ScientificError(str(exc) or "Invalid expression.") from exc

def format_result(value, precision=8):
    if not isinstance(precision, int) or not 0 <= precision <= 15:
        raise ScientificError("Precision must be an integer from 0 to 15.")
    return f"{value:.{precision}f}".rstrip("0").rstrip(".") if precision else str(round(value))
