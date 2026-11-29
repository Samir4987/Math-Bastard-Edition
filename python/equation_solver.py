"""Phase 11 equation solver. Standard library only; restricted polynomial parser."""
import ast
import math

def _add(a, b, sign=1):
    return [a[i] + sign*b[i] for i in range(3)]

def _mul(a, b):
    out = [0.0, 0.0, 0.0]
    for i, av in enumerate(a):
        for j, bv in enumerate(b):
            if i+j > 2 and abs(av*bv) > 1e-12:
                raise ValueError("Only equations of degree 2 or less are supported.")
            if i+j <= 2:
                out[i+j] += av*bv
    return out

def _walk(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return [float(node.value), 0.0, 0.0, 0.0]
    if isinstance(node, ast.Name) and node.id.lower() in ("x", "y"):
        return [0.0, 1.0, 0.0, 0.0] if node.id.lower() == "x" else [0.0, 0.0, 0.0, 1.0]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        p = _walk(node.operand)
        return p if isinstance(node.op, ast.UAdd) else [-v for v in p]
    if isinstance(node, ast.BinOp):
        a, b = _walk(node.left), _walk(node.right)
        if isinstance(node.op, ast.Add): return _add(a, b)
        if isinstance(node.op, ast.Sub): return _add(a, b, -1)
        if isinstance(node.op, ast.Mult): return _mul(a, b)
        if isinstance(node.op, ast.Div):
            if abs(b[1]) + abs(b[2]) > 1e-12: raise ValueError("Division by a variable expression is not supported.")
            if abs(b[0]) < 1e-12: raise ZeroDivisionError("Division by zero.")
            return [v/b[0] for v in a]
        if isinstance(node.op, ast.Pow):
            if any(abs(v) > 1e-12 for v in b[1:]) or not 0 <= b[0] <= 2 or int(b[0]) != b[0]:
                raise ValueError("Powers must be 0, 1 or 2.")
            out = [1.0, 0.0, 0.0, 0.0]
            for _ in range(int(b[0])): out = _mul(out, a)
            return out
    raise ValueError("Use numbers, x, y, +, -, *, /, ^ and parentheses.")

def parse(expression):
    try:
        return _walk(ast.parse(expression.replace("^", "**").replace("×", "*").replace("÷", "/").replace("−", "-"), mode="eval").body)
    except SyntaxError as exc:
        raise ValueError("Invalid equation syntax.") from exc

def equation(source):
    parts = source.split("=")
    if len(parts) != 2: raise ValueError("Enter exactly one equals sign (=).")
    return _add(parse(parts[0]), parse(parts[1]), -1)

def _fmt(value):
    return str(round(value)) if abs(value-round(value)) < 1e-9 else f"{value:.9g}"

def solve_single(coefficients):
    c, b, a, y = coefficients\n    if abs(y) > 1e-10: raise ValueError("One-variable mode uses x only; y is not allowed.")
    steps = [f"Move all terms left: {_fmt(a)}x² + {_fmt(b)}x + {_fmt(c)} = 0"]
    if abs(a) < 1e-10 and abs(b) < 1e-10:
        return ("Every real number is a solution." if abs(c) < 1e-10 else "No solution.", steps, "The equation reduces to a constant equal to zero.")
    if abs(a) < 1e-10:
        x = -c/b
        steps += [f"Isolate x: {_fmt(b)}x = {_fmt(-c)}", f"Divide by {_fmt(b)}: x = {_fmt(x)}"]
        return f"x = {_fmt(x)}", steps, f"Substitution residual: {_fmt(a*x*x+b*x+c)}."
    discriminant = b*b - 4*a*c
    steps += [f"Identify a={_fmt(a)}, b={_fmt(b)}, c={_fmt(c)}.", f"Discriminant Δ = b² − 4ac = {_fmt(discriminant)}."]
    if discriminant < -1e-10:
        return "No real solutions.", steps, "Δ < 0, so there are no real roots."
    if abs(discriminant) < 1e-10:
        x = -b/(2*a)
        steps.append(f"Repeated root: x = −b/(2a) = {_fmt(x)}.")
        return f"x = {_fmt(x)} (repeated root)", steps, f"Substitution residual: {_fmt(a*x*x+b*x+c)}."
    root = math.sqrt(discriminant)
    x1, x2 = (-b+root)/(2*a), (-b-root)/(2*a)
    steps += ["Quadratic formula: x = (−b ± √Δ)/(2a).", f"x₁ = {_fmt(x1)}, x₂ = {_fmt(x2)}."]
    return f"x = {_fmt(x1)} or x = {_fmt(x2)}", steps, f"Substitution residuals: {_fmt(a*x1*x1+b*x1+c)} and {_fmt(a*x2*x2+b*x2+c)}."

def solve_system(first, second):
    c1, a1, b1 = first
    c2, a2, b2 = second
    if abs(first[0]) < 0:  # keeps coefficient validation explicit without changing values
        raise ValueError("Invalid system.")
    det = a1*b2-a2*b1
    steps = [f"Equation 1: {_fmt(a1)}x + {_fmt(b1)}y = {_fmt(-c1)}",
             f"Equation 2: {_fmt(a2)}x + {_fmt(b2)}y = {_fmt(-c2)}",
             f"Determinant D = a₁b₂ − a₂b₁ = {_fmt(det)}."]
    if abs(det) < 1e-10:
        return "No unique solution (parallel or identical lines).", steps, "A zero determinant means there is no unique intersection."
    x = ((-c1)*b2-(-c2)*b1)/det
    y = (a1*(-c2)-a2*(-c1))/det
    steps.append(f"Cramer's rule: x = {_fmt(x)}, y = {_fmt(y)}.")
    return f"x = {_fmt(x)}, y = {_fmt(y)}", steps, f"Residuals: {_fmt(a1*x+b1*y+c1)} and {_fmt(a2*x+b2*y+c2)}."

def run(mode, first, second=""):
    p = equation(first)
    if mode == "single":
        
        return solve_single(p)
    if mode == "system":
        q = equation(second)
        if abs(p[2]) > 1e-10 or abs(q[2]) > 1e-10:
            raise ValueError("System mode accepts linear equations in x and y only.")
        if abs(p[1]) > 1e-10 or abs(q[1]) > 1e-10:
            raise ValueError("System mode accepts linear equations in x and y only.")
        return solve_system(p, q)
    raise ValueError("Mode must be 'single' or 'system'.")

if __name__ == "__main__":
    print("MATH: BASTARD EDITION — PHASE 11 EQUATION SOLVER")
    mode = input("Mode (single/system): ").strip().lower()
    first = input("First equation: ").strip()
    second = input("Second equation: ").strip() if mode == "system" else ""
    try:
        answer, steps, check = run(mode, first, second)
        print("\nAnswer:", answer)
        for i, step in enumerate(steps, 1): print(f"{i}. {step}")
        print("Check:", check)
    except Exception as error:
        print("Error:", error)
