"""Phase 3 number-system engine: exact conversions and arithmetic for bases 2, 5, 8, 10 and 16."""
from fractions import Fraction

BASES = (2, 5, 8, 10, 16)
DIGITS = "0123456789ABCDEF"

def parse_number(value, base):
    if base not in BASES:
        raise ValueError("Base must be 2, 5, 8, 10 or 16.")
    s = str(value).strip().upper()
    if not s:
        raise ValueError("Enter a number.")
    sign = -1 if s.startswith("-") else 1
    if s[:1] in "+-":
        s = s[1:]
    if not s or s.count(".") > 1:
        raise ValueError("Invalid number format.")
    whole, dot, frac = s.partition(".")
    if not whole and not frac:
        raise ValueError("Enter at least one digit.")
    whole = whole or "0"
    if not dot and not whole:
        raise ValueError("Enter a number.")
    def digits_to_int(part):
        n = 0
        for ch in part:
            if ch not in DIGITS[:base]:
                raise ValueError(f"Digit {ch} is not valid in base {base}.")
            n = n * base + DIGITS.index(ch)
        return n
    numerator = digits_to_int(whole)
    denominator = 1
    if frac:
        denominator = base ** len(frac)
        numerator = numerator * denominator + digits_to_int(frac)
    return Fraction(sign * numerator, denominator)

def format_number(value, base, precision=16):
    value = Fraction(value)
    sign = "-" if value < 0 else ""
    value = abs(value)
    whole, rem = divmod(value.numerator, value.denominator)
    if whole == 0:
        whole_text = "0"
    else:
        out = []
        while whole:
            whole, digit = divmod(whole, base)
            out.append(DIGITS[digit])
        whole_text = "".join(reversed(out))
    if not rem:
        return sign + whole_text
    frac = []
    for _ in range(precision):
        rem *= base
        digit, rem = divmod(rem, value.denominator)
        frac.append(DIGITS[digit])
        if not rem:
            break
    return sign + whole_text + "." + "".join(frac).rstrip("0")

def convert(value, from_base, to_base):
    number = parse_number(value, from_base)
    result = format_number(number, to_base)
    return result, [f"Interpret the digits in base {from_base}.",
                    f"Convert the exact value to base {to_base}: {result}."]

def calculate(first, second, operator, base):
    a = parse_number(first, base)
    b = parse_number(second, base)
    if operator == "+":
        result = a + b
    elif operator == "-":
        result = a - b
    elif operator in ("*", "×"):
        result = a * b
    elif operator == "/":
        if not b:
            raise ZeroDivisionError("Division by zero is undefined.")
        result = a / b
    else:
        raise ValueError("Choose +, -, * or /.")
    rendered = format_number(result, base)
    steps = [f"First operand = {a}", f"Second operand = {b}",
             f"Apply {operator} exactly in base {base}.",
             f"Result in base {base} = {rendered}"]
    return rendered, steps

if __name__ == "__main__":
    print("MATH: BASTARD EDITION — PHASE 3 NUMBER SYSTEMS")
    mode = input("Mode (convert / calculate): ").strip().lower()
    try:
        if mode == "convert":
            value = input("Number: ")
            source = int(input("From base (2, 5, 8, 10, 16): "))
            target = int(input("To base (2, 5, 8, 10, 16): "))
            answer, steps = convert(value, source, target)
        elif mode == "calculate":
            base = int(input("Base (2, 5, 8, 10, 16): "))
            first = input("First number: ")
            operator = input("Operator (+, -, *, /): ").strip()
            second = input("Second number: ")
            answer, steps = calculate(first, second, operator, base)
        else:
            raise ValueError("Choose convert or calculate.")
        print("\\nAnswer:", answer)
        for index, step in enumerate(steps, 1):
            print(f"{index}. {step}")
    except Exception as error:
        print("Error:", error)
