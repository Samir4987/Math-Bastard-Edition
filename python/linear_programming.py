"""Phase 15: two-variable linear programming by feasible-vertex enumeration."""
from fractions import Fraction

class LinearProgrammingError(ValueError):
    pass

def _fraction(value):
    try:
        return Fraction(str(value).strip())
    except (ValueError, ZeroDivisionError) as exc:
        raise LinearProgrammingError(f"Invalid numeric value: {value!r}") from exc

def parse_constraints(lines, nonnegative=True):
    """Parse lines formatted as 'a,b,<=,c' representing ax+by<=c."""
    constraints = []
    if nonnegative:
        constraints.extend([(Fraction(1), Fraction(0), ">=", Fraction(0)),
                            (Fraction(0), Fraction(1), ">=", Fraction(0))])
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        parts = [p.strip() for p in line.split(",")]
        if len(parts) != 4:
            raise LinearProgrammingError(f"Line {number}: expected a,b,relation,c.")
        a, b, relation, c = parts
        a, b, c = _fraction(a), _fraction(b), _fraction(c)
        if a == 0 and b == 0:
            raise LinearProgrammingError(f"Line {number}: a and b cannot both be zero.")
        if relation not in ("<=", ">=", "="):
            raise LinearProgrammingError(f"Line {number}: relation must be <=, >=, or =.")
        constraints.append((a, b, relation, c))
    if not constraints:
        raise LinearProgrammingError("Enter at least one constraint.")
    return constraints

def _intersection(first, second):
    a, b, _, c = first
    d, e, _, f = second
    determinant = a * e - d * b
    if determinant == 0:
        return None
    return ((c * e - f * b) / determinant,
            (a * f - d * c) / determinant)

def _feasible(point, constraints):
    x, y = point
    for a, b, relation, c in constraints:
        lhs = a*x + b*y
        if relation == "<=" and lhs > c: return False
        if relation == ">=" and lhs < c: return False
        if relation == "=" and lhs != c: return False
    return True

def solve(objective_x, objective_y, constraints, goal="max", nonnegative=True):
    """Return exact Fraction-valued feasible vertices and best vertex/vertices."""
    if goal not in ("max", "min"):
        raise LinearProgrammingError("Goal must be 'max' or 'min'.")
    cx, cy = _fraction(objective_x), _fraction(objective_y)
    parsed = parse_constraints(constraints, nonnegative=nonnegative)
    vertices = set()
    for i, first in enumerate(parsed):
        for second in parsed[i+1:]:
            point = _intersection(first, second)
            if point is not None and _feasible(point, parsed):
                vertices.add(point)
    if not vertices:
        raise LinearProgrammingError("No feasible vertices found; constraints may be infeasible or degenerate.")
    scored = [(x, y, cx*x + cy*y) for x, y in vertices]
    best_value = (max if goal == "max" else min)(row[2] for row in scored)
    best = [row for row in scored if row[2] == best_value]
    return {"goal": goal, "objective": (cx, cy), "vertices": sorted(scored),
            "optimal_value": best_value, "optimal_points": sorted(best),
            "constraints": parsed}

