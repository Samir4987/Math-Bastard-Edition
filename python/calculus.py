"""Phase 5 polynomial calculus engine. Coefficients are ordered from x^0 upward."""
def _clean(coefficients):
    if not coefficients:
        raise ValueError("Enter at least one coefficient.")
    values=[float(value) for value in coefficients]
    if any(not __import__("math").isfinite(v) for v in values):
        raise ValueError("Coefficients must be finite numbers.")
    if len(values)>21:
        raise ValueError("Polynomials are limited to degree 20.")
    while len(values)>1 and abs(values[-1])<1e-14:
        values.pop()
    return values

def derivative(coefficients):
    c=_clean(coefficients)
    return [c[i]*i for i in range(1,len(c))] or [0.0]

def antiderivative(coefficients):
    c=_clean(coefficients)
    return [0.0]+[v/(i+1) for i,v in enumerate(c)]

def evaluate(coefficients,x):
    c=_clean(coefficients); x=float(x)
    result=0.0
    for value in reversed(c):
        result=result*x+value
    return result

def definite_integral(coefficients,a,b):
    F=antiderivative(coefficients)
    return evaluate(F,b)-evaluate(F,a)

def format_polynomial(coefficients, integration_constant=False):
    c=list(coefficients); terms=[]
    start=1 if integration_constant else 0
    for power in range(start,len(c)):
        value=c[power]
        if abs(value)<1e-12: continue
        actual_power=power-1 if integration_constant else power
        magnitude=abs(value)
        if actual_power==0: body=f"{magnitude:g}"
        else:
            coeff="" if abs(magnitude-1)<1e-12 else f"{magnitude:g}·"
            body=coeff+"x"+(f"^{actual_power}" if actual_power!=1 else "")
        terms.append((value<0,body))
    if not terms: return "0"
    result=""
    for i,(negative,body) in enumerate(terms):
        result+=("−" if negative else "")+body if i==0 else (" − " if negative else " + ")+body
    return result

def calculate(coefficients,operation,x=None,a=None,b=None):
    c=_clean(coefficients)
    if operation=="derivative":
        result=derivative(c)
        return result,["Apply d/dx [a·x^n] = n·a·x^(n−1).","Differentiate each term; constants become zero."]
    if operation=="integral":
        result=antiderivative(c)
        return result,["Apply ∫a·x^n dx = a·x^(n+1)/(n+1) + C.","Increase each power by one and divide by the new power."]
    if operation=="slope":
        if x is None: raise ValueError("Provide x to evaluate the derivative.")
        d=derivative(c); result=evaluate(d,x)
        return result,["Differentiate the polynomial using the power rule.",f"Substitute x = {x} into f'(x)."]
    if operation=="definite":
        if a is None or b is None: raise ValueError("Provide both integration bounds.")
        result=definite_integral(c,a,b)
        return result,["Find an antiderivative F(x).","Apply the Fundamental Theorem of Calculus: F(b) − F(a)."]
    raise ValueError("Unknown calculus operation.")

if __name__=="__main__":
    print("MATH: BASTARD EDITION — PHASE 5 CALCULUS")
    print("Enter coefficients from constant term upward, separated by commas.")
    try:
        c=[float(v.strip()) for v in input("Coefficients: ").split(",")]
        op=input("Operation (derivative/integral/definite/slope): ").strip().lower()
        if op=="slope": result,steps=calculate(c,op,x=float(input("x = ")))
        elif op=="definite": result,steps=calculate(c,op,a=float(input("a = ")),b=float(input("b = ")))
        else: result,steps=calculate(c,op)
        if op=="derivative": print("f'(x) =",format_polynomial(result))
        elif op=="integral": print("Integral =",format_polynomial(result,True),"+ C")
        else: print("Answer =",result)
        for i,line in enumerate(steps,1): print(f"{i}. {line}")
    except Exception as error: print("Error:",error)
