# MATH: BASTARD EDITION — MULTILANGUAGE

## Phase 1: Arithmetic
- Python touchscreen calculator: python/math_bastard.py
- Offline browser calculator: web/index.html

## Phase 2: Algebra Lab
- Browser Algebra Lab: open web/algebra.html
- Python algebra engine: python/algebra_engine.py

### Phase 2 modes
- Equation: linear and quadratic equations in x.
- Simultaneous: two linear equations in x and y.
- Simplify: combine like terms in supported polynomials.
- Factor: factor supported single-variable quadratics when the roots are integers.

### Supported syntax
Use explicit multiplication (2*x; browser also accepts 2x). Use ^ for powers. Parentheses are supported. Polynomials are limited to total degree 2. Division is only supported by a non-zero constant.

### Run Python algebra engine
python algebra_engine.py
The Python edition uses only the standard library.

## Current limitations
This is an incremental calculator project, not a universal computer algebra system. It does not support inequalities, nonlinear systems, symbolic denominators, complex roots, or arbitrary-degree polynomials. Calculus, matrices, statistics and number-system conversions remain future phases.
