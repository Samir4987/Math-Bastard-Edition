"""Phase 16: Differential equations for selected standard forms.

Supported forms:
- y' = a*x**n*y**m (n > -1), separable.
- y' + p*y = q, with constant p and q; optional y(0)=y0.
- y'' + a*y' + b*y = 0, with constant coefficients; optional y(0), y'(0).

This is an educational solver for these forms, not a general symbolic CAS.
"""
from __future__ import annotations
import math


def _finite(**values):
    for name, value in values.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError(f"{name} must be a finite number.")


def solve_separable(a: float, n: float, m: float) -> dict:
    _finite(a=a, n=n, m=m)
    if n <= -1:
        raise ValueError("This version requires n > -1.")
    if math.isclose(m, 1.0, abs_tol=1e-12):
        coefficient = a / (n + 1)
        solution = f"y = C*exp({coefficient:g}*x^{n + 1:g})"
        steps = [
            "Given y' = a*x^n*y, separate variables: dy/y = a*x^n dx.",
            "Integrate: ln|y| = a*x^(n+1)/(n+1) + C.",
            f"General solution: {solution}.",
        ]
    else:
        coefficient = a / (n + 1)
        solution = f"y^(1-m)/(1-m) = {coefficient:g}*x^{n + 1:g} + C"
        steps = [
            "Given y' = a*x^n*y^m, separate variables: y^(-m) dy = a*x^n dx.",
            "Integrate both sides.",
            f"General implicit solution: {solution}.",
            "For m > 0, y = 0 may also be a solution.",
        ]
    return {"solution": solution, "steps": steps}


def solve_first_order_linear(p: float, q: float, y0: float | None = None) -> dict:
    _finite(p=p, q=q)
    if y0 is not None:
        _finite(y0=y0)
    if math.isclose(p, 0.0, abs_tol=1e-12):
        general = f"y = {q:g}*x + C"
        particular = f"y = {q:g}*x + {y0:g}" if y0 is not None else None
        constant = y0 if y0 is not None else None
        steps = ["Equation reduces to y' = q.", "Integrate: y = q*x + C."]
    else:
        c0 = q / p
        general = f"y = {c0:g} + C*exp({-p:g}*x)"
        constant = y0 - c0 if y0 is not None else None
        particular = f"y = {c0:g} + ({constant:g})*exp({-p:g}*x)" if y0 is not None else None
        steps = [
            f"Integrating factor: mu(x) = exp(integral p dx) = exp({p:g}*x).",
            "Multiply through: (mu*y)' = q*mu.",
            f"General solution: {general}.",
        ]
    if y0 is not None:
        steps.append(f"Apply y(0) = {y0:g}: C = {constant:g}.")
        steps.append(f"Particular solution: {particular}.")
    return {"general_solution": general, "particular_solution": particular,
            "constant": constant, "steps": steps}


def solve_second_order(a: float, b: float, y0: float | None = None,
                       v0: float | None = None) -> dict:
    _finite(a=a, b=b)
    if (y0 is None) != (v0 is None):
        raise ValueError("Provide both y0 and v0 for an initial-value problem.")
    if y0 is not None:
        _finite(y0=y0, v0=v0)
    delta = a * a - 4 * b
    steps = [f"Characteristic equation: r^2 + ({a:g})r + ({b:g}) = 0.",
             f"Discriminant: delta = a^2 - 4b = {delta:g}."]
    if delta > 1e-12:
        root = math.sqrt(delta)
        r1, r2 = (-a + root) / 2, (-a - root) / 2
        kind = "distinct_real"
        general = f"y = C1*exp({r1:g}*x) + C2*exp({r2:g}*x)"
        constants = None
        if y0 is not None:
            c1 = (v0 - r2 * y0) / (r1 - r2)
            c2 = y0 - c1
            constants = (c1, c2)
            particular = f"y = ({c1:g})*exp({r1:g}*x) + ({c2:g})*exp({r2:g}*x)"
        else:
            particular = None
        steps.append(f"Roots: r1 = {r1:g}, r2 = {r2:g}.")
    elif delta >= -1e-12:
        r = -a / 2
        kind = "repeated_real"
        general = f"y = (C1 + C2*x)*exp({r:g}*x)"
        constants = None
        if y0 is not None:
            c1, c2 = y0, v0 - r * y0
            constants = (c1, c2)
            particular = f"y = ({c1:g} + ({c2:g})*x)*exp({r:g}*x)"
        else:
            particular = None
        steps.append(f"Repeated root: r = {r:g}.")
    else:
        alpha, beta = -a / 2, math.sqrt(-delta) / 2
        kind = "complex_roots"
        general = (f"y = exp({alpha:g}*x)*(C1*cos({beta:g}*x) "
                   f"+ C2*sin({beta:g}*x))")
        constants = None
        if y0 is not None:
            c1, c2 = y0, (v0 - alpha * y0) / beta
            constants = (c1, c2)
            particular = (f"y = exp({alpha:g}*x)*(({c1:g})*cos({beta:g}*x) "
                          f"+ ({c2:g})*sin({beta:g}*x))")
        else:
            particular = None
        steps.append(f"Roots: r = {alpha:g} +/- {beta:g}i.")
    steps.append(f"General solution: {general}.")
    if y0 is not None:
        steps.append(f"Apply y(0) = {y0:g}, y'(0) = {v0:g}; constants = {constants}.")
        steps.append(f"Particular solution: {particular}.")
    return {"case": kind, "general_solution": general,
            "particular_solution": particular, "constants": constants,
            "discriminant": delta, "steps": steps}


def solve(mode: str, **kwargs) -> dict:
    """Convenience dispatcher for the browser lab's equation modes."""
    if mode == "separable":
        return solve_separable(kwargs["a"], kwargs["n"], kwargs["m"])
    if mode in ("linear", "linearivp"):
        return solve_first_order_linear(kwargs["p"], kwargs["q"],
                                        kwargs.get("y0") if mode == "linearivp" else None)
    if mode in ("second", "secondivp"):
        return solve_second_order(kwargs["a"], kwargs["b"],
                                  kwargs.get("y0") if mode == "secondivp" else None,
                                  kwargs.get("v0") if mode == "secondivp" else None)
    raise ValueError("Unknown differential-equation mode.")
