"""Phase 8 trigonometry engine. Angles use degrees by default."""
import math

def _finite(value,name):
    value=float(value)
    if not math.isfinite(value): raise ValueError(f"{name} must be finite.")
    return value

def _unit(unit):
    if unit not in ("degrees","radians"): raise ValueError("Unit must be 'degrees' or 'radians'.")
    return unit

def _radians(angle,unit):
    angle=_finite(angle,"Angle"); _unit(unit)
    return math.radians(angle) if unit=="degrees" else angle

def sin(angle,unit="degrees"): return math.sin(_radians(angle,unit))
def cos(angle,unit="degrees"): return math.cos(_radians(angle,unit))
def tan(angle,unit="degrees"):
    r=_radians(angle,unit)
    if abs(math.cos(r))<1e-12: raise ValueError("Tangent is undefined when cosine is zero.")
    return math.tan(r)

def asin(value,unit="degrees"):
    x=_finite(value,"Input")
    if not -1<=x<=1: raise ValueError("Inverse sine input must be between -1 and 1.")
    r=math.asin(x)
    return math.degrees(r) if _unit(unit)=="degrees" else r

def acos(value,unit="degrees"):
    x=_finite(value,"Input")
    if not -1<=x<=1: raise ValueError("Inverse cosine input must be between -1 and 1.")
    r=math.acos(x)
    return math.degrees(r) if _unit(unit)=="degrees" else r

def atan(value,unit="degrees"):
    x=_finite(value,"Input"); r=math.atan(x)
    return math.degrees(r) if _unit(unit)=="degrees" else r

def degrees_to_radians(degrees): return math.radians(_finite(degrees,"Degrees"))
def radians_to_degrees(radians): return math.degrees(_finite(radians,"Radians"))

def calculate(operation,value,unit="degrees"):
    functions={"sin":sin,"cos":cos,"tan":tan,"asin":asin,"acos":acos,"atan":atan}
    if operation in functions: return functions[operation](value,unit)
    if operation=="deg2rad": return degrees_to_radians(value)
    if operation=="rad2deg": return radians_to_degrees(value)
    if operation=="all": return {"sin":sin(value,unit),"cos":cos(value,unit),"tan":tan(value,unit)}
    raise ValueError("Unknown trigonometry operation.")

if __name__=="__main__":
    print("MATH: BASTARD EDITION — PHASE 8 TRIGONOMETRY")
    try:
        op=input("Operation (sin/cos/tan/asin/acos/atan/all): ").strip().lower()
        value=float(input("Angle or ratio value: "))
        unit=input("Angle unit (degrees/radians) [degrees]: ").strip().lower() or "degrees"
        print("Result:",calculate(op,value,unit))
    except Exception as error: print("Error:",error)
