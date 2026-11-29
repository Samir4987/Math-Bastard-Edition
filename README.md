# MATH: BASTARD EDITION — MULTILANGUAGE

## Phase 1: Arithmetic
- Python touchscreen calculator: python/math_bastard.py
- Offline browser calculator: web/index.html

## Phase 2: Algebra Lab
- Browser Algebra Lab: web/algebra.html
- Python algebra engine: python/algebra_engine.py

### Phase 2 modes
- Equation: linear and quadratic equations in x.
- Simultaneous: two linear equations in x and y.
- Simplify: combine like terms in supported polynomials.
- Factor: factor supported single-variable quadratics when the roots are integers.

### Supported syntax
Use explicit multiplication (2*x; browser also accepts 2x). Use ^ for powers. Parentheses are supported. Polynomials are limited to total degree 2. Division is only supported by a non-zero constant.

## Phase 3: Number Systems Lab
- Browser lab: web/number-systems.html
- Python engine: python/number_systems.py
- Supported bases: binary (2), quinary (5), octal (8), decimal (10), hexadecimal (16).
- Convert whole numbers and fractional values between supported bases.
- Add, subtract, multiply and divide values in any one supported base.
- Exact rational arithmetic is used internally; repeating fractional outputs are displayed to up to 16 base digits.

### Run Python number systems engine
From the python folder:
python number_systems.py

### Run Phase 3 tests
From the python folder:
python -m unittest test_number_systems.py

## Current limitations
This is an incremental calculator project, not a universal computer algebra system. The algebra engine is limited to degree-2 polynomials. Number-system conversion and arithmetic currently support bases 2, 5, 8, 10 and 16. Repeating fractional results are truncated to 16 fractional digits. Statistics remains a future phase.


## Phase 4: Matrices Lab
- Browser lab: web/matrices.html
- Python engine: python/matrices.py
- Operations: addition, subtraction, multiplication, transpose, determinant, inverse, RREF and solving square linear systems with a single-column right-hand side.
- Matrix dimensions are checked; matrices are limited to 12 × 12.
- Browser lab includes a touchscreen keypad and configurable display precision.
- Calculations use floating-point arithmetic; displayed values are rounded to the selected precision.

### Run Phase 4 tests
From the python folder:
python -m unittest test_matrices.py

## Current limitations
Matrix calculations use floating-point numbers, so tiny rounding errors may occur. The solver currently handles square coefficient matrices with a unique solution.

## Phase 5: Calculus Lab
- Browser lab: web/calculus.html
- Python engine: python/calculus.py
- Operations: polynomial differentiation, indefinite integration, definite integration, and evaluating a derivative at a chosen x-value.
- Enter coefficients from lowest power to highest, separated by commas. Example: `3, 0, 2` represents `3 + 2x²`.
- Polynomials are limited to degree 20. The browser lab includes a touchscreen keypad.

### Run Phase 5 tests
From the python folder:
`python -m unittest test_calculus.py`

### Phase 5 limitations
This first calculus version handles polynomials only. It does not yet support trigonometric, exponential, logarithmic, limit, or differential-equation operations. Floating-point arithmetic is used, so displayed results may contain small rounding differences.
