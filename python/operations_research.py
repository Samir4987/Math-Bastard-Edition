"""Phase 19: Operations Research tools.

Includes a Hungarian assignment solver, a minimum-cost transportation solver
using successive shortest augmenting paths, and bounded two-variable integer
linear optimization by exhaustive enumeration.
"""
from __future__ import annotations
from math import inf, isfinite


class OperationsResearchError(ValueError):
    pass


def _number(value, label="value"):
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise OperationsResearchError(f"Invalid {label}: {value!r}") from exc
    if not isfinite(result):
        raise OperationsResearchError(f"{label} must be finite.")
    return result


def _rectangular(matrix, label="matrix"):
    if not matrix or not isinstance(matrix, (list, tuple)):
        raise OperationsResearchError(f"{label} must not be empty.")
    width = len(matrix[0])
    if width == 0 or any(not isinstance(row, (list, tuple)) or len(row) != width for row in matrix):
        raise OperationsResearchError(f"{label} must be rectangular and non-empty.")
    return [[_number(v, label) for v in row] for row in matrix]


def hungarian(costs):
    """Minimum-cost assignment. Rectangular matrices are padded with zero-cost dummies."""
    costs = _rectangular(costs, "cost matrix")
    rows, cols = len(costs), len(costs[0])
    n = max(rows, cols)
    a = [[0.0] * (n + 1) for _ in range(n + 1)]
    for i in range(rows):
        for j in range(cols):
            a[i + 1][j + 1] = costs[i][j]
    u, v = [0.0] * (n + 1), [0.0] * (n + 1)
    p, way = [0] * (n + 1), [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv, used = [inf] * (n + 1), [False] * (n + 1)
        while True:
            used[j0] = True
            i0, delta, j1 = p[j0], inf, 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = a[i0][j] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j], way[j] = cur, j0
                    if minv[j] < delta:
                        delta, j1 = minv[j], j
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break
    assignment = []
    for j in range(1, n + 1):
        if p[j] and p[j] <= rows and j <= cols:
            assignment.append((p[j] - 1, j - 1, costs[p[j] - 1][j - 1]))
    assignment.sort()
    return {"assignments": assignment, "total_cost": sum(item[2] for item in assignment),
            "unassigned_rows": [i for i in range(rows) if all(x[0] != i for x in assignment)],
            "unused_columns": [j for j in range(cols) if all(x[1] != j for x in assignment)]}


def transportation(costs, supply, demand):
    """Minimum-cost balanced/unbalanced transportation using min-cost flow."""
    costs = _rectangular(costs, "cost matrix")
    m, n = len(costs), len(costs[0])
    if len(supply) != m or len(demand) != n:
        raise OperationsResearchError("Supply/demand lengths must match cost matrix dimensions.")
    s = [_number(x, "supply") for x in supply]
    d = [_number(x, "demand") for x in demand]
    if any(x < 0 for x in s + d):
        raise OperationsResearchError("Supply and demand must be non-negative.")
    # Balance with a zero-cost dummy source or destination.
    if sum(s) < sum(d):
        costs.append([0.0] * n)
        s.append(sum(d) - sum(s))
        m += 1
    elif sum(s) > sum(d):
        costs = [row + [0.0] for row in costs]
        d.append(sum(s) - sum(d))
        n += 1
    source, supply0, demand0, sink = 0, 1, 1 + m, 1 + m + n
    size = sink + 1
    graph = [[] for _ in range(size)]

    def add_edge(u, v, cap, cost):
        graph[u].append([v, cap, cost, len(graph[v])])
        graph[v].append([u, 0.0, -cost, len(graph[u]) - 1])

    for i, amount in enumerate(s):
        add_edge(source, supply0 + i, amount, 0.0)
    edge_refs = {}
    for i in range(m):
        for j in range(n):
            u, idx = supply0 + i, len(graph[supply0 + i])
            add_edge(u, demand0 + j, inf, costs[i][j])
            edge_refs[(i, j)] = (u, idx)
    for j, amount in enumerate(d):
        add_edge(demand0 + j, sink, amount, 0.0)

    required = sum(s)
    sent = total = 0.0
    while sent < required - 1e-9:
        dist, prev = [inf] * size, [None] * size
        in_queue = [False] * size
        from collections import deque
        q = deque([source])
        dist[source], in_queue[source] = 0.0, True
        while q:
            u = q.popleft()
            in_queue[u] = False
            for ei, edge in enumerate(graph[u]):
                vtx, cap, cost, _ = edge
                if cap > 1e-9 and dist[vtx] > dist[u] + cost + 1e-12:
                    dist[vtx] = dist[u] + cost
                    prev[vtx] = (u, ei)
                    if not in_queue[vtx]:
                        q.append(vtx)
                        in_queue[vtx] = True
        if prev[sink] is None:
            raise OperationsResearchError("Transportation problem has no feasible route.")
        amount = required - sent
        vtx = sink
        while vtx != source:
            u, ei = prev[vtx]
            amount = min(amount, graph[u][ei][1])
            vtx = u
        vtx = sink
        while vtx != source:
            u, ei = prev[vtx]
            edge = graph[u][ei]
            edge[1] -= amount
            graph[vtx][edge[3]][1] += amount
            vtx = u
        sent += amount
        total += amount * dist[sink]

    plan = [[0.0] * n for _ in range(m)]
    for (i, j), (u, idx) in edge_refs.items():
        edge = graph[u][idx]
        plan[i][j] = graph[edge[0]][edge[3]][1]
    return {"plan": plan, "total_cost": total,
            "balanced_supply": s, "balanced_demand": d,
            "dummy_source": m > len(supply), "dummy_destination": n > len(demand)}


def integer_programming(objective, constraints, x_bounds, y_bounds, goal="max"):
    """Enumerate integer (x,y) points within inclusive finite bounds."""
    if goal not in ("max", "min"):
        raise OperationsResearchError("goal must be 'max' or 'min'.")
    if len(objective) != 2 or len(x_bounds) != 2 or len(y_bounds) != 2:
        raise OperationsResearchError("Objective and bounds must each contain two values.")
    cx, cy = (_number(v, "objective coefficient") for v in objective)
    try:
        xmin, xmax = map(int, x_bounds)
        ymin, ymax = map(int, y_bounds)
    except (TypeError, ValueError) as exc:
        raise OperationsResearchError("Bounds must be integers.") from exc
    if xmin > xmax or ymin > ymax:
        raise OperationsResearchError("Each lower bound must be <= its upper bound.")
    if (xmax - xmin + 1) * (ymax - ymin + 1) > 2_000_000:
        raise OperationsResearchError("Search box is too large (maximum 2,000,000 points).")
    from fractions import Fraction
    parsed = []
    for line_no, line in enumerate(constraints, 1):
        if not line.strip():
            continue
        parts = [p.strip() for p in line.split(",")]
        if len(parts) != 4 or parts[2] not in ("<=", ">=", "="):
            raise OperationsResearchError(f"Constraint {line_no}: use a,b,<=,c.")
        try:
            a, b, c = map(Fraction, (parts[0], parts[1], parts[3]))
        except (ValueError, ZeroDivisionError) as exc:
            raise OperationsResearchError(f"Constraint {line_no}: invalid number.") from exc
        parsed.append((a, b, parts[2], c))
    if not parsed:
        raise OperationsResearchError("Enter at least one constraint.")
    feasible = []
    for x in range(xmin, xmax + 1):
        for y in range(ymin, ymax + 1):
            ok = True
            for a, b, rel, c in parsed:
                lhs = a*x + b*y
                if (rel == "<=" and lhs > c) or (rel == ">=" and lhs < c) or (rel == "=" and lhs != c):
                    ok = False
                    break
            if ok:
                feasible.append((x, y, cx*x + cy*y))
    if not feasible:
        raise OperationsResearchError("No feasible integer points in the supplied bounds.")
    best_value = (max if goal == "max" else min)(p[2] for p in feasible)
    best = [p for p in feasible if p[2] == best_value]
    return {"goal": goal, "optimal_value": best_value, "optimal_points": best,
            "feasible_count": len(feasible), "feasible_points": feasible}
