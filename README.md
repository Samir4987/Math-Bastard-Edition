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
This is an incremental calculator project, not a universal computer algebra system. The algebra engine is limited to degree-2 polynomials. Number-system conversion and arithmetic currently support bases 2, 5, 8, 10 and 16. Repeating fractional results are truncated to 16 fractional digits. 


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


## Phase 6: Statistics Lab
- Browser lab: web/statistics.html
- Python engine: python/stats_lab.py
- Descriptive statistics: mean, median, mode, range, population/sample variance and standard deviation.
- Quartiles (median-of-halves convention), interquartile range, and frequency tables.
- Counting: permutations (nPr) and combinations (nCr).
- Dataset input supports comma-, semicolon-, or whitespace-separated finite numbers; maximum 10,000 values.
- Browser lab includes a touchscreen keypad and step-by-step explanations.

### Run Phase 6 tests
From the python folder:
`python -m unittest test_stats_lab.py`

### Phase 6 limitations
This phase covers descriptive statistics and basic counting only. It does not yet include probability distributions, hypothesis testing, regression, correlation, or graphing. Sample variance and sample standard deviation require at least two observations. Quartiles use the median-of-halves convention.


## Phase 7: Probability Lab
- Browser lab: web/probability.html
- Python engine: python/probability.py
- Operations: single-event probability, complements, unions, intersections, conditional probability, and experimental probability.
- Browser lab includes a touchscreen keypad and step-by-step formula explanations.
- Python uses exact fractions through the standard-library `fractions.Fraction` module.

### Run Phase 7 tests
From the python folder:
`python -m unittest test_probability.py`

### Phase 7 limitations
Classical probability calculations assume equally likely outcomes. Event A/B calculations use counts from one shared sample space; the user must supply a valid overlap count. This phase does not yet include probability distributions, random simulations, Bayes' theorem, or hypothesis testing.


## Phase 8: Trigonometry Lab
- Browser lab: web/trigonometry.html
- Python engine: python/trigonometry.py
- Functions: sine, cosine, tangent, inverse sine, inverse cosine, and inverse tangent.
- Supports degree and radian angle modes, plus degree/radian conversion.
- Browser lab includes a touchscreen keypad, selectable decimal precision, and step-by-step explanations.
- Python uses the standard-library `math` module.

### Run Phase 8 tests
From the python folder:
`python -m unittest test_trigonometry.py`

### Phase 8 limitations
This phase evaluates standard trigonometric functions and converts angle units. It does not yet solve triangles, graph trigonometric functions, simplify symbolic trigonometric expressions, or solve trigonometric equations. Inverse sine and cosine accept inputs from -1 to 1; tangent is undefined when cosine is zero.


## Phase 9: Geometry Lab
- Browser lab: web/geometry.html
- Python engine: python/geometry.py
- 2D: square, rectangle, triangle (base-height and Heron's formula), and circle calculations.
- 3D: cube, cuboid, sphere, cylinder, and cone volume/surface-area calculations.
- Right-triangle calculations: hypotenuse and missing leg using the Pythagorean theorem.
- Coordinate geometry: distance and midpoint between two points.
- Browser lab includes a touchscreen keypad and selectable decimal precision.

### Run Phase 9 tests
From the python folder:
`python -m unittest test_geometry.py`

### Phase 9 limitations
This phase covers common formula-based geometry. It does not yet include polygon angle calculations, arcs and sectors, vector geometry, geometric constructions, or interactive shape diagrams. Results use floating-point arithmetic.


## Phase 10: Graphing Lab
- Browser lab: web/graphing.html
- Python engine: python/graphing.py
- Plot single-variable functions of x on a configurable coordinate window.
- Supported operators: addition, subtraction, multiplication, division, powers and parentheses.
- Supported names: x, pi, e.
- Supported functions: sin, cos, tan, sqrt, abs, log/ln and exp.
- Browser graph uses SVG, with adjustable x/y ranges and 250–2000 plot samples.
- Browser includes a touchscreen keypad and function sample details.
- Python provides a restricted expression parser, point sampling and evaluation at a chosen x-value.

### Run Phase 10 tests
From the python folder:
`python -m unittest test_graphing.py`

### Phase 10 limitations
This version plots one function at a time. It does not yet provide implicit equations, parametric or polar graphs, multiple functions on one graph, graph tracing, intersections, or automatic axis scaling. The expression parser intentionally supports a limited mathematical syntax and does not execute Python or JavaScript code.


## Phase 11: Equation Solver Lab
- Browser lab: web/equation-solver.html
- Python engine: python/equation_solver.py
- Solve one-variable linear and quadratic equations, including repeated roots and equations with no real roots.
- Solve 2 × 2 systems of linear equations using Cramer's rule.
- Shows working steps and checks numerical solutions by substitution/residuals.
- Browser lab includes a touchscreen keypad.

### Run Phase 11 tests
From the python folder:
`python -m unittest test_equation_solver.py`

### Phase 11 limitations
The solver uses floating-point arithmetic and reports real roots only. Single-variable equations are limited to degree 2; systems must be linear in x and y. It does not solve inequalities, higher-degree equations, variable denominators, or symbolic/complex roots.

## Phase 12: Mathematics Formula Handbook
- Browser reference: docs/formula-handbook.html
- Offline copy: web/formula-handbook.html
- A broad school-to-introductory-college reference covering arithmetic, percentages, algebra, equations, sequences and series, 2D/3D geometry, coordinate geometry, trigonometry, vectors, matrices, calculus, statistics, probability, counting, growth and interest.
- Each topic includes key formulas and worked numerical examples, with important conditions and notation notes.
- This is a curated core reference, not an exhaustive encyclopedia of every school curriculum or university specialization.


## Phase 13: Scientific Calculator
- Browser lab: web/scientific.html
- Python engine: python/scientific_calculator.py
- Operations: trigonometric and inverse trigonometric functions, square/cube roots, logarithms, exponentials, absolute value, floor, ceiling, rounding, and factorial.
- Constants: pi and e. The previous answer can be reused with Ans.
- Degree/radian modes for trigonometric functions; configurable display precision in the browser.
- Browser touchscreen keypad; Python uses a restricted AST evaluator and never uses eval/exec.

### Run Phase 13 tests
From the python folder:
`python -m unittest test_scientific_calculator.py`

### Phase 13 limitations
This is a numerical scientific calculator, not a symbolic algebra system. It does not simplify expressions symbolically, solve arbitrary equations, support complex numbers, or provide programmable memory/history. Factorial is limited to integer inputs from 0 to 170. Floating-point rounding applies.


## Phase 14: Complex Numbers Lab
- Browser lab: web/complex.html
- Python engine: python/complex_numbers.py
- Operations: addition, subtraction, multiplication, division, conjugate, modulus, argument, polar form, square roots, and integer powers.
- Uses the standard form a + bi, where i² = −1. Argument is shown in radians and degrees in the browser.
- Browser lab includes responsive real/imaginary input fields and configurable display precision.
- Python uses the standard-library complex-number support.

### Run Phase 14 tests
From the python folder:
`python -m unittest test_complex_numbers.py`

### Phase 14 limitations
This is numerical complex arithmetic, not a symbolic complex algebra system. Integer powers are limited to exponents from −10000 to 10000. The browser displays principal square-root pair values using floating-point arithmetic. It does not yet include complex equation solving, complex graphs, or symbolic simplification.


## Phase 15: Linear Programming Lab
- Browser lab: web/linear-programming.html
- Python engine: python/linear_programming.py
- Optimize a two-variable linear objective (maximum or minimum) subject to linear constraints.
- Constraint format: one per line as `a,b,<=,c`, meaning ax + by <= c. Also supports >= and =.
- Assumes x >= 0 and y >= 0 by default.
- Enumerates pairwise boundary intersections, filters feasible vertices, evaluates the objective at each vertex, and reports the best candidate(s).
- Browser includes a feasible-vertex plot; Python uses exact fractions with the standard-library fractions module.

### Run Phase 15 tests
From the python folder:
`python -m unittest test_linear_programming.py`

### Phase 15 limitations
This is a two-variable vertex-enumeration solver, not a general simplex or interior-point optimizer. It reports the best value among feasible vertices and does not certify unboundedness or handle feasible regions without vertices. Floating-point plotting in the browser may have small rounding tolerances; Python calculations use exact rational values for decimal/fraction inputs.


## Phase 16: Differential Equations Lab
- Browser lab: web/differential-equations.html
- Python engine: python/differential_equations.py
- Solve separable equations of the form y' = a*x^n*y^m (with n > -1).
- Solve first-order linear equations y' + p*y = q for constant p and q, including y(0)=y0 initial-value problems.
- Solve homogeneous second-order constant-coefficient equations y'' + a*y' + b*y = 0, including initial-value problems with y(0) and y'(0).
- Second-order solutions cover distinct real roots, repeated real roots, and complex-conjugate roots.
- Browser lab includes a touchscreen keypad and step-by-step derivations.

### Run Phase 16 tests
From the python folder:
`python -m unittest test_differential_equations.py`

### Phase 16 limitations
This is a focused educational solver, not a general-purpose symbolic differential-equation system. The separable form requires n > -1; the first-order linear solver uses constant p and q; the second-order solver handles homogeneous equations with constant coefficients only. It does not yet solve arbitrary variable-coefficient equations, non-homogeneous second-order equations, systems of differential equations, Laplace transforms, or partial differential equations. Numerical floating-point coefficients are used.


## Phase 17: Numerical Methods Lab
- Browser lab: docs/numerical-methods.html
- Offline copy: web/numerical-methods.html
- Python engine: python/numerical_methods.py
- Root finding: bisection and Newton–Raphson methods.
- Numerical integration: composite trapezoidal rule and composite Simpson's 1/3 rule.
- First-order ODE approximation: explicit Euler method.
- Browser supports a touchscreen keypad and step-by-step iteration output.
- Python uses a restricted AST expression evaluator; it does not execute arbitrary Python expressions.

### Run Phase 17 tests
From the python folder:
`python -m unittest test_numerical_methods.py`

### Phase 17 limitations
Numerical methods produce approximations, not guaranteed exact answers. Bisection requires a sign-changing bracket (or an endpoint root); Newton–Raphson requires a suitable initial guess and a nonzero derivative. Simpson's 1/3 rule requires an even number of intervals. Euler's method can accumulate error and may be unstable for some problems. The browser and Python expression parsers support only basic arithmetic, powers, x/y variables, pi/e, and sin, cos, tan, sqrt, log, exp, abs. This phase does not include adaptive step sizing, Runge–Kutta methods, multivariable optimization, or automatic symbolic differentiation.


## Phase 18: Optimization Lab
- Browser lab: docs/optimization.html
- Offline copy: web/optimization.html
- Python engine: python/optimization.py
- Golden-section search for one-variable bounded minimum or maximum.
- Finite-difference gradient descent for one- or two-variable objective functions.
- Uses a backtracking step-size search to help reduce the objective during gradient descent.
- Browser interface includes a touchscreen keypad and iteration output.
- Python uses a restricted AST evaluator; arbitrary Python expressions are not executed.

### Run Phase 18 tests
From the python folder:
`python -m unittest test_optimization.py`

### Phase 18 limitations
Optimization is numerical. Golden-section search assumes a suitable unimodal objective over the supplied interval; it does not prove a global optimum for arbitrary functions. Gradient descent seeks a local minimum and depends on the starting point, learning rate, and tolerance. Gradients are estimated by finite differences. The browser edition supports only the listed elementary functions and one or two variables. Constraints, integer programming, global optimization, Hessian/Newton optimization, and higher-dimensional optimization are not included yet.


## Phase 19: Operations Research Lab
- Browser lab: docs/operations-research.html
- Offline copy: web/operations-research.html
- Python engine: python/operations_research.py
- Assignment optimization: Hungarian algorithm for rectangular cost matrices, with zero-cost dummy assignments where needed.
- Transportation optimization: minimum-cost flow with automatic balancing through a dummy source or destination when supply and demand differ.
- Integer programming: bounded enumeration of feasible integer (x,y) points under linear constraints, with maximum/minimum objective selection.

### Run Phase 19 tests
From the python folder:
`python -m unittest test_operations_research.py`

### Phase 19 limitations
This is an introductory Operations Research toolkit, not a full commercial solver. Integer programming is restricted to two variables and finite user-supplied integer bounds (at most 2,000,000 candidate points). The transportation solver uses numeric costs and capacities. Assignment uses zero-cost dummy rows or columns to handle rectangular matrices; dummy assignments are not real jobs or agents. It does not yet include a general simplex implementation, mixed-integer branch-and-bound, multi-commodity flow, scheduling, or stochastic optimization.


## Phase 20: Account & Study Workspace (Final Phase)
- Browser workspace: docs/workspace.html
- Offline copy: web/workspace.html
- Shared interface assets: workspace.css and workspace.js in both web/ and docs/.
- Create and switch between local browser profiles (display name and username).
- Save, edit, search, and delete equations, answers, worked steps, and study notes.
- Export a profile backup as JSON and import/merge a previous backup.
- Data is stored in the browser's localStorage on the current device; no password is collected and no server account or cloud synchronization is provided.

### Important account and storage limitations
These are local profiles, not secure online accounts. Anyone with access to the same browser profile may be able to open the saved workspace or inspect browser storage. Clearing site data/browser storage can erase profiles and saved work. Export backups regularly. For real authentication, cross-device synchronization, and private cloud storage, a trusted backend with server-side authentication and database access controls would be required.

## Final UI development (not a new phase)
- Added a collapsible shared sidebar across all 20 phase pages, with direct navigation and a highlighted current page.
- Added an account/workspace shortcut in the sidebar.
- Added local profile editing for display name and username, including username validation and duplicate checks.
- Shared sidebar assets are `docs/sidebar.css` / `docs/sidebar.js` and offline copies in `web/`.
- The account system remains local-browser storage; this UI update does not add online authentication or cloud sync.
