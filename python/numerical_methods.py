"""Phase 17: Numerical methods for one-variable functions and first-order ODEs.

Expression strings are evaluated by a restricted AST interpreter. Supported
functions: sin, cos, tan, sqrt, log, exp, abs. Supported names: x, y, pi, e.
"""
from __future__ import annotations
import ast
import math
import operator

_BIN = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
        ast.Div: operator.truediv, ast.Pow: operator.pow, ast.Mod: operator.mod}
_UN = {ast.UAdd: operator.pos, ast.USub: operator.neg}
_FUN = {"sin": math.sin, "cos": math.cos, "tan": math.tan,
        "sqrt": math.sqrt, "log": math.log, "exp": math.exp, "abs": abs}


def compile_function(expression: str, variables=("x",)):
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Expression must be a non-empty string.")
    try:
        tree = ast.parse(expression.replace("^", "**"), mode="eval")
    except SyntaxError as exc:
        raise ValueError("Invalid mathematical expression.") from exc
    allowed_names = set(variables) | {"pi", "e"} | set(_FUN)

    def visit(node, values):
        if isinstance(node, ast.Expression):
            return visit(node.body, values)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        if isinstance(node, ast.Name) and node.id in allowed_names:
            if node.id in values:
                return values[node.id]
            if node.id == "pi":
                return math.pi
            if node.id == "e":
                return math.e
            raise ValueError(f"Missing variable: {node.id}")
        if isinstance(node, ast.BinOp) and type(node.op) in _BIN:
            return _BIN[type(node.op)](visit(node.left, values), visit(node.right, values))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UN:
            return _UN[type(node.op)](visit(node.operand, values))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUN and len(node.args) == 1 and not node.keywords:
            return _FUN[node.func.id](visit(node.args[0], values))
        raise ValueError("Unsupported expression syntax.")

    def function(**kwargs):
        if set(kwargs) != set(variables):
            raise ValueError("Provide exactly these variables: " + ", ".join(variables))
        if any(not math.isfinite(float(v)) for v in kwargs.values()):
            raise ValueError("Variable values must be finite.")
        result = visit(tree, kwargs)
        result = float(result)
        if not math.isfinite(result):
            raise ValueError("Expression returned a non-finite value.")
        return result
    return function


def _positive_tolerance(tol):
    if not math.isfinite(tol) or tol <= 0:
        raise ValueError("Tolerance must be positive and finite.")


def bisection(expression, a, b, tol=1e-8, max_iter=100):
    f = compile_function(expression)
    _positive_tolerance(tol)
    if not (math.isfinite(a) and math.isfinite(b) and a < b):
        raise ValueError("Require finite endpoints with a < b.")
    if not isinstance(max_iter, int) or not 1 <= max_iter <= 100000:
        raise ValueError("max_iter must be an integer from 1 to 100000.")
    fa, fb = f(x=a), f(x=b)
    if fa == 0:
        return {"root": a, "iterations": 0, "steps": ["Left endpoint is an exact root."]}
    if fb == 0:
        return {"root": b, "iterations": 0, "steps": ["Right endpoint is an exact root."]}
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs.")
    steps = []
    for i in range(1, max_iter + 1):
        mid = (a + b) / 2
        fm = f(x=mid)
        steps.append({"iteration": i, "midpoint": mid, "f_midpoint": fm})
        if abs(fm) <= tol or (b - a) / 2 <= tol:
            return {"root": mid, "iterations": i, "steps": steps}
        if fa * fm < 0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm
    return {"root": (a + b) / 2, "iterations": max_iter, "steps": steps,
            "converged": False}


def newton_raphson(expression, derivative, x0, tol=1e-8, max_iter=100):
    f, df = compile_function(expression), compile_function(derivative)
    _positive_tolerance(tol)
    if not math.isfinite(x0):
        raise ValueError("Initial guess must be finite.")
    if not isinstance(max_iter, int) or not 1 <= max_iter <= 100000:
        raise ValueError("max_iter must be an integer from 1 to 100000.")
    steps, x = [], float(x0)
    for i in range(1, max_iter + 1):
        fx, dfx = f(x=x), df(x=x)
        if abs(dfx) < 1e-15:
            raise ValueError("Derivative is zero or too small.")
        nxt = x - fx / dfx
        if not math.isfinite(nxt):
            raise ValueError("Iteration diverged to a non-finite value.")
        steps.append({"iteration": i, "x": x, "f_x": fx, "next_x": nxt})
        if abs(nxt - x) <= tol or abs(f(x=nxt)) <= tol:
            return {"root": nxt, "iterations": i, "steps": steps}
        x = nxt
    return {"root": x, "iterations": max_iter, "steps": steps,
            "converged": False}


def integrate_trapezoidal(expression, a, b, n=100):
    f = compile_function(expression)
    if not (math.isfinite(a) and math.isfinite(b)):
        raise ValueError("Bounds must be finite.")
    if not isinstance(n, int) or not 1 <= n <= 1000000:
        raise ValueError("n must be an integer from 1 to 1000000.")
    h = (b - a) / n
    total = (f(x=a) + f(x=b)) / 2
    for i in range(1, n):
        total += f(x=a + i * h)
    return {"value": total * h, "step_size": h, "intervals": n}


def integrate_simpson(expression, a, b, n=100):
    f = compile_function(expression)
    if not (math.isfinite(a) and math.isfinite(b)):
        raise ValueError("Bounds must be finite.")
    if not isinstance(n, int) or not 2 <= n <= 1000000 or n % 2:
        raise ValueError("Simpson's rule requires an even n from 2 to 1000000.")
    h = (b - a) / n
    total = f(x=a) + f(x=b)
    for i in range(1, n):
        total += (4 if i % 2 else 2) * f(x=a + i * h)
    return {"value": total * h / 3, "step_size": h, "intervals": n}


def euler_method(expression, x0, y0, h, steps):
    f = compile_function(expression, variables=("x", "y"))
    if not all(math.isfinite(v) for v in (x0, y0, h)) or h == 0:
        raise ValueError("Initial values and non-zero step size must be finite.")
    if not isinstance(steps, int) or not 1 <= steps <= 100000:
        raise ValueError("steps must be an integer from 1 to 100000.")
    x, y = float(x0), float(y0)
    points = [{"step": 0, "x": x, "y": y}]
    for i in range(1, steps + 1):
        slope = f(x=x, y=y)
        y = y + h * slope
        x = x + h
        if not (math.isfinite(x) and math.isfinite(y)):
            raise ValueError("Euler iteration became non-finite.")
        points.append({"step": i, "x": x, "y": y, "slope": slope})
    return {"x": x, "y": y, "points": points}
