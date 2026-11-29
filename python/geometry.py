"""Phase 9 geometry engine: common 2D, 3D, coordinate and right-triangle calculations."""
import math

def _positive(*values):
    vals=[float(v) for v in values]
    if any(not math.isfinite(v) or v<=0 for v in vals):
        raise ValueError("Lengths and dimensions must be finite and greater than zero.")
    return vals

def _triangle(a,b,c):
    a,b,c=_positive(a,b,c)
    if a+b<=c or a+c<=b or b+c<=a:
        raise ValueError("These lengths do not form a valid triangle.")
    return a,b,c

def square_area(side):
    s,=_positive(side); return s*s
def square_perimeter(side):
    s,=_positive(side); return 4*s
def rectangle_area(length,width):
    l,w=_positive(length,width); return l*w
def rectangle_perimeter(length,width):
    l,w=_positive(length,width); return 2*(l+w)
def triangle_area(base,height):
    b,h=_positive(base,height); return b*h/2
def triangle_perimeter(a,b,c):
    a,b,c=_triangle(a,b,c); return a+b+c
def heron_area(a,b,c):
    a,b,c=_triangle(a,b,c); s=(a+b+c)/2
    return math.sqrt(s*(s-a)*(s-b)*(s-c))
def circle_area(radius):
    r,=_positive(radius); return math.pi*r*r
def circle_circumference(radius):
    r,=_positive(radius); return 2*math.pi*r
def cube_volume(edge):
    a,=_positive(edge); return a**3
def cube_surface_area(edge):
    a,=_positive(edge); return 6*a*a
def cuboid_volume(length,width,height):
    l,w,h=_positive(length,width,height); return l*w*h
def cuboid_surface_area(length,width,height):
    l,w,h=_positive(length,width,height); return 2*(l*w+w*h+l*h)
def sphere_volume(radius):
    r,=_positive(radius); return 4*math.pi*r**3/3
def sphere_surface_area(radius):
    r,=_positive(radius); return 4*math.pi*r*r
def cylinder_volume(radius,height):
    r,h=_positive(radius,height); return math.pi*r*r*h
def cylinder_surface_area(radius,height):
    r,h=_positive(radius,height); return 2*math.pi*r*(r+h)
def cone_volume(radius,height):
    r,h=_positive(radius,height); return math.pi*r*r*h/3
def cone_surface_area(radius,slant_height):
    r,l=_positive(radius,slant_height)
    if l<r: raise ValueError("Cone slant height cannot be shorter than its radius.")
    return math.pi*r*(r+l)
def hypotenuse(a,b):
    a,b=_positive(a,b); return math.hypot(a,b)
def missing_leg(hypotenuse_length,known_leg):
    h,k=_positive(hypotenuse_length,known_leg)
    if k>=h: raise ValueError("Known leg must be shorter than the hypotenuse.")
    return math.sqrt(h*h-k*k)
def distance(x1,y1,x2,y2):
    values=[float(v) for v in (x1,y1,x2,y2)]
    if not all(math.isfinite(v) for v in values): raise ValueError("Coordinates must be finite.")
    return math.hypot(values[2]-values[0],values[3]-values[1])
def midpoint(x1,y1,x2,y2):
    values=[float(v) for v in (x1,y1,x2,y2)]
    if not all(math.isfinite(v) for v in values): raise ValueError("Coordinates must be finite.")
    return ((values[0]+values[2])/2,(values[1]+values[3])/2)

def calculate(operation,*args):
    operations={
        "square_area":square_area,"square_perimeter":square_perimeter,
        "rectangle_area":rectangle_area,"rectangle_perimeter":rectangle_perimeter,
        "triangle_area":triangle_area,"triangle_perimeter":triangle_perimeter,"heron_area":heron_area,
        "circle_area":circle_area,"circle_circumference":circle_circumference,
        "cube_volume":cube_volume,"cube_surface_area":cube_surface_area,
        "cuboid_volume":cuboid_volume,"cuboid_surface_area":cuboid_surface_area,
        "sphere_volume":sphere_volume,"sphere_surface_area":sphere_surface_area,
        "cylinder_volume":cylinder_volume,"cylinder_surface_area":cylinder_surface_area,
        "cone_volume":cone_volume,"cone_surface_area":cone_surface_area,
        "hypotenuse":hypotenuse,"missing_leg":missing_leg,"distance":distance,"midpoint":midpoint}
    if operation not in operations: raise ValueError("Unknown geometry operation.")
    return operations[operation](*args)

if __name__=="__main__":
    print("MATH: BASTARD EDITION — PHASE 9 GEOMETRY")
    print("Examples: circle_area 5 | rectangle_area 4 6 | hypotenuse 3 4")
    try:
        operation=input("Operation: ").strip().lower()
        values=[float(v) for v in input("Numbers (space-separated): ").split()]
        print("Result:",calculate(operation,*values))
    except Exception as error:
        print("Error:",error)
