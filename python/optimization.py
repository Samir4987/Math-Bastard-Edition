"""Phase 18: Numerical optimization tools.

Provides golden-section search for bounded one-dimensional extrema and
finite-difference gradient descent for one- or two-variable objectives.
Expressions are evaluated with a restricted AST interpreter.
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


def compile_objective(expression: str, variables=("x",)):
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Expression must be a non-empty string.")
    try:
        tree = ast.parse(expression.replace("^", "**"), mode="eval")
    except SyntaxError as exc:
        raise ValueError("Invalid mathematical expression.") from exc
    allowed = set(variables) | {"pi", "e"} | set(_FUN)

    def evaluate(node, values):
        if isinstance(node, ast.Expression):
            return evaluate(node.body, values)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        if isinstance(node, ast.Name) and node.id in allowed:
            if node.id in values:
                return values[node.id]
            if node.id == "pi":
                return math.pi
            if node.id == "e":
                return math.e
            raise ValueError(f"Missing variable: {node.id}")
        if isinstance(node, ast.BinOp) and type(node.op) in _BIN:
            return _BIN[type(node.op)](evaluate(node.left, values), evaluate(node.right, values))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _UN:
            return _UN[type(node.op)](evaluate(node.operand, values))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUN and len(node.args) == 1 and not node.keywords:
            return _FUN[node.func.id](evaluate(node.args[0], values))
        raise ValueError("Unsupported expression syntax.")

    def objective(**kwargs):
        if set(kwargs) != set(variables):
            raise ValueError("Provide exactly: " + ", ".join(variables))
        if any(not math.isfinite(float(v)) for v in kwargs.values()):
            raise ValueError("Variables must be finite.")
        result = float(evaluate(tree, kwargs))
        if not math.isfinite(result):
            raise ValueError("Objective returned a non-finite value.")
        return result
    return objective


def golden_section_search(expression, a, b, goal="min", tol=1e-8, max_iter=1000):
    f = compile_objective(expression)
    if not (math.isfinite(a) and math.isfinite(b) and a < b):
        raise ValueError("Require finite bounds with a < b.")
    if goal not in ("min", "max"):
        raise ValueError("goal must be 'min' or 'max'.")
    if not math.isfinite(tol) or tol <= 0:
        raise ValueError("Tolerance must be positive and finite.")
    if not isinstance(max_iter, int) or not 1 <= max_iter <= 100000:
        raise ValueError("max_iter must be an integer from 1 to 100000.")
    sign = 1 if goal == "min" else -1
    ratio = (math.sqrt(5) - 1) / 2
    left, right = float(a), float(b)
    c, d = right - ratio * (right - left), left + ratio * (right - left)
    fc, fd = sign * f(x=c), sign * f(x=d)
    steps = []
    for i in range(1, max_iter + 1):
        steps.append({"iteration": i, "left": left, "right": right,
                      "x1": c, "x2": d})
        if right - left <= tol:
            break
        if fc < fd:
            right, d, fd = d, c, fc
            c = right - ratio * (right - left)
            fc = sign * f(x=c)
        else:
            left, c, fc = c, d, fd
            d = left + ratio * (right - left)
            fd = sign * f(x=d)
    x = (left + right) / 2
    return {"x": x, "value": f(x=x), "goal": goal,
            "iterations": len(steps), "interval": (left, right),
            "converged": right - left <= tol, "steps": steps}


def _gradient(f, point):
    result = []
    for i, value in enumerate(point):
        h = 1e-5 * max(1.0, abs(value))
        plus, minus = list(point), list(point)
        plus[i] += h
        minus[i] -= h
        result.append((f(*plus) - f(*minus)) / (2 * h))
    return result


def gradient_descent(expression, start, learning_rate=0.1, tol=1e-7,
                     max_iter=10000):
    if len(start) not in (1, 2):
        raise ValueError("Gradient descent supports one or two variables.")
    if any(not math.isfinite(v) for v in start):
        raise ValueError("Starting coordinates must be finite.")
    if not math.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("Learning rate must be positive and finite.")
    if not math.isfinite(tol) or tol <= 0:
        raise ValueError("Tolerance must be positive and finite.")
    if not isinstance(max_iter, int) or not 1 <= max_iter <= 1000000:
        raise ValueError("max_iter must be an integer from 1 to 1000000.")
    variables = ("x",) if len(start) == 1 else ("x", "y")
    raw = compile_objective(expression, variables)

    def f(*point):
        return raw(**dict(zip(variables, point)))

    point = [float(v) for v in start]
    steps = [{"iteration": 0, "point": tuple(point), "value": f(*point)}]
    converged = False
    for iteration in range(1, max_iter + 1):
        grad = _gradient(f, point)
        norm = math.sqrt(sum(g * g for g in grad))
        if norm <= tol:
            converged = True
            break
        old_value = f(*point)
        rate = learning_rate
        candidate = None
        for _ in range(60):
            trial = [v - rate * g for v, g in zip(point, grad)]
            try:
                trial_value = f(*trial)
            except (ValueError, OverflowError, ZeroDivisionError):
                trial_value = math.inf
            if trial_value < old_value:
                candidate = trial
                break
            rate *= 0.5
        if candidate is None or rate < 1e-15:
            break
        delta = math.sqrt(sum((u - v) ** 2 for u, v in zip(candidate, point)))
        point = candidate
        if iteration <= 50 or iteration % 25 == 0:
            steps.append({"iteration": iteration, "point": tuple(point),
                          "value": f(*point), "gradient_norm": norm,
                          "learning_rate": rate})
        if delta <= tol:
            converged = True
            break
    return {"point": tuple(point), "value": f(*point),
            "iterations": iteration if 'iteration' in locals() else 0,
            "converged": converged, "steps": steps}
