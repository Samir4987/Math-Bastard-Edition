"""Phase 14 complex-number operations using Python's standard complex type."""
import cmath
import math

class ComplexLabError(ValueError):
    pass

def _z(real, imag):
    try:
        z = complex(float(real), float(imag))
    except (TypeError, ValueError, OverflowError) as exc:
        raise ComplexLabError("Real and imaginary parts must be finite numbers.") from exc
    if not math.isfinite(z.real) or not math.isfinite(z.imag):
        raise ComplexLabError("Real and imaginary parts must be finite numbers.")
    return z

def calculate(operation, a_real, a_imag, b_real=0, b_imag=0, exponent=2):
    """Return a result dictionary with numeric value and explanatory steps."""
    a, b = _z(a_real, a_imag), _z(b_real, b_imag)
    steps = []
    if operation == "add":
        value = a + b
        steps = ["Add real parts and imaginary parts separately."]
    elif operation == "subtract":
        value = a - b
        steps = ["Subtract corresponding real and imaginary parts."]
    elif operation == "multiply":
        value = a * b
        steps = ["Expand (a+bi)(c+di), using i² = −1."]
    elif operation == "divide":
        if b == 0:
            raise ComplexLabError("Cannot divide by zero complex number.")
        value = a / b
        steps = ["Multiply numerator and denominator by the conjugate of the divisor."]
    elif operation == "conjugate":
        value = a.conjugate()
        steps = ["Change the sign of the imaginary part."]
    elif operation == "modulus":
        value = abs(a)
        steps = ["Use |a+bi| = √(a²+b²)."]
    elif operation == "argument":
        value = cmath.phase(a)
        steps = ["Use atan2(imaginary part, real part); result is in radians."]
    elif operation == "polar":
        value = {"modulus": abs(a), "argument_radians": cmath.phase(a),
                 "argument_degrees": math.degrees(cmath.phase(a))}
        steps = ["Write z = r(cos θ + i sin θ), with r = |z| and θ = arg(z)."]
    elif operation == "square_roots":
        roots = cmath.sqrt(a)
        value = (roots, -roots)
        steps = ["Find one square root; the other is its negative."]
    elif operation == "power":
        if isinstance(exponent, bool) or int(exponent) != exponent or abs(int(exponent)) > 10000:
            raise ComplexLabError("Exponent must be an integer from −10000 to 10000.")
        if a == 0 and exponent < 0:
            raise ComplexLabError("Zero cannot have a negative power.")
        value = a ** int(exponent)
        steps = ["Evaluate the integer power using complex multiplication."]
    else:
        raise ComplexLabError("Unknown operation.")
    steps.append("Remember: i² = −1.")
    return {"value": value, "steps": steps}

def format_complex(z, precision=8):
    if not isinstance(precision, int) or not 0 <= precision <= 15:
        raise ComplexLabError("Precision must be an integer from 0 to 15.")
    z = complex(z)
    real, imag = round(z.real, precision), round(z.imag, precision)
    if real == 0: real = 0.0
    if imag == 0: imag = 0.0
    if imag == 0: return str(real)
    if real == 0: return f"{'-' if imag < 0 else ''}{abs(imag)}i"
    return f"{real} {'-' if imag < 0 else '+'} {abs(imag)}i"
