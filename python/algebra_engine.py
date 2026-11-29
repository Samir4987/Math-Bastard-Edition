"""Phase 2 algebra engine. Standard-library only; supports degree <= 2 polynomials."""
import ast, math
def clean(p): return {k:v for k,v in p.items() if abs(v)>1e-10}
def add(a,b,sign=1):
 r=dict(a)
 for k,v in b.items(): r[k]=r.get(k,0)+sign*v
 return clean(r)
def mul(a,b):
 r={}
 for (x,y),av in a.items():
  for (u,v),bv in b.items():
   if x+y+u+v>2: raise ValueError("Only total degree 2 or less is supported.")
   key=(x+u,y+v); r[key]=r.get(key,0)+av*bv
 return clean(r)
def div(a,b):
 if any(k!=(0,0) for k in b): raise ValueError("Division by a variable expression is not supported.")
 d=b.get((0,0),0)
 if not d: raise ZeroDivisionError("Division by zero.")
 return {k:v/d for k,v in a.items()}
def walk(n):
 if isinstance(n,ast.Constant) and type(n.value) in (int,float): return {(0,0):n.value}
 if isinstance(n,ast.Name) and n.id.lower() in ("x","y"): return {(1,0):1} if n.id.lower()=="x" else {(0,1):1}
 if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.UAdd,ast.USub)):
  p=walk(n.operand); return p if isinstance(n.op,ast.UAdd) else {k:-v for k,v in p.items()}
 if isinstance(n,ast.BinOp):
  a,b=walk(n.left),walk(n.right)
  if isinstance(n.op,ast.Add): return add(a,b)
  if isinstance(n.op,ast.Sub): return add(a,b,-1)
  if isinstance(n.op,ast.Mult): return mul(a,b)
  if isinstance(n.op,ast.Div): return div(a,b)
  if isinstance(n.op,ast.Pow):
   if len(b)!=1 or (0,0) not in b or int(b[(0,0)])!=b[(0,0)] or not 0<=b[(0,0)]<=2: raise ValueError("Powers must be 0, 1 or 2.")
   out={(0,0):1}
   for _ in range(int(b[(0,0)])): out=mul(out,a)
   return out
 raise ValueError("Unsupported syntax. Use numbers, x, y, +, -, *, /, ^ and parentheses.")
def parse(s): return walk(ast.parse(s.replace("^","**").replace("×","*").replace("÷","/").replace("−","-"),mode="eval").body)
def fmt(n): return str(round(n)) if abs(n-round(n))<1e-9 else f"{n:.8g}"
def format_poly(p):
 terms=[]
 for (x,y),c in sorted(clean(p).items(),key=lambda kv:(-sum(kv[0]),-kv[0][0])):
  vars=("x"+(f"^{x}" if x>1 else "") if x else "")+("y"+(f"^{y}" if y>1 else "") if y else "")
  mag=abs(c); body=(("" if abs(mag-1)<1e-10 else fmt(mag))+vars) if vars else fmt(mag)
  terms.append((" - " if c<0 else " + ")+body)
 return "".join(terms).lstrip(" +").replace("+ -","- ") or "0"
def equation(s):
 parts=s.split("=")
 if len(parts)!=2: raise ValueError("Enter exactly one equals sign (=).")
 return add(parse(parts[0]),parse(parts[1]),-1)
def solve_one(p):
 if any(y and abs(v)>1e-10 for (x,y),v in p.items()): raise ValueError("Single-equation mode uses x only.")
 c,b,a=p.get((0,0),0),p.get((1,0),0),p.get((2,0),0); steps=["Move all terms left: "+format_poly(p)+" = 0"]
 if abs(a)<1e-10 and abs(b)<1e-10:return ("Infinitely many solutions" if abs(c)<1e-10 else "No solution",steps)
 if abs(a)<1e-10:
  x=-c/b; steps.append("x = -c / b = "+fmt(x)); return "x = "+fmt(x),steps
 d=b*b-4*a*c; steps.append("Discriminant: Δ = b² - 4ac = "+fmt(d))
 if d< -1e-10:return "No real solutions",steps+["The discriminant is negative."]
 if abs(d)<1e-10:
  x=-b/(2*a); steps.append("x = -b / (2a) = "+fmt(x)); return "x = "+fmt(x),steps
 x1=(-b+math.sqrt(d))/(2*a); x2=(-b-math.sqrt(d))/(2*a)
 steps.extend(["x₁ = (-b + √Δ) / (2a) = "+fmt(x1),"x₂ = (-b - √Δ) / (2a) = "+fmt(x2)])
 return "x = "+fmt(x1)+" or x = "+fmt(x2),steps
def solve_system(p,q):
 for z in (p,q):
  if any(x+y>1 and abs(v)>1e-10 for (x,y),v in z.items()): raise ValueError("Simultaneous mode accepts linear equations only.")
 a1,b1,c1=p.get((1,0),0),p.get((0,1),0),p.get((0,0),0); a2,b2,c2=q.get((1,0),0),q.get((0,1),0),q.get((0,0),0)
 det=a1*b2-a2*b1; steps=["Equation 1: "+format_poly(p)+" = 0","Equation 2: "+format_poly(q)+" = 0","Determinant D = "+fmt(det)]
 if abs(det)<1e-10:return "No unique solution (parallel or same line)",steps
 x=(b1*c2-b2*c1)/det; y=(a2*c1-a1*c2)/det; steps.extend(["x = "+fmt(x),"y = "+fmt(y)])
 return "x = "+fmt(x)+", y = "+fmt(y),steps
def factor(p):
 if any(y and abs(v)>1e-10 for (x,y),v in p.items()): raise ValueError("Factor mode currently supports x-polynomials only.")
 c,b,a=p.get((0,0),0),p.get((1,0),0),p.get((2,0),0)
 if abs(a)<1e-10:
  if abs(b)<1e-10:return "Constant: "+fmt(c),["No variable factor to extract."]
  return fmt(b)+"(x "+("- " if c/b>=0 else "+ ")+fmt(abs(c/b))+")",["Take out the common coefficient."]
 d=b*b-4*a*c
 if d<0:return "No real linear factors",["The discriminant is negative."]
 r1=(-b+math.sqrt(d))/(2*a); r2=(-b-math.sqrt(d))/(2*a)
 if abs(r1-round(r1))>1e-8 or abs(r2-round(r2))>1e-8:return "Roots: "+fmt(r1)+", "+fmt(r2),["Roots are not both integers; integer factorisation is not shown."]
 def term(r): return "(x "+("- " if r>=0 else "+ ")+fmt(abs(r))+")"
 return fmt(a)+term(r1)+term(r2),["Find roots: "+fmt(r1)+" and "+fmt(r2)+".","Build factors from the roots."]
def run(mode,first,second=""):
 if mode=="simplify":
  p=parse(first); return format_poly(p),["Collect like terms.","Simplified: "+format_poly(p)]
 if mode=="factor": return factor(parse(first))
 if mode=="simultaneous": return solve_system(equation(first),equation(second))
 return solve_one(equation(first))
if __name__=="__main__":
 print("MATH: BASTARD EDITION — PHASE 2 ALGEBRA")
 print("Modes: equation, simultaneous, simplify, factor")
 mode=input("Mode: ").strip().lower(); first=input("Expression / first equation: ").strip()
 second=input("Second equation: ").strip() if mode=="simultaneous" else ""
 try:
  answer,steps=run(mode,first,second); print("\\nAnswer:",answer)
  for i,s in enumerate(steps,1): print(f"{i}. {s}")
 except Exception as e: print("Error:",e)
