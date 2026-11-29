"""Phase 7 probability engine. Counts are integers; fractions are exact."""
from fractions import Fraction

def _count(value,name,minimum=0,maximum=None):
    if isinstance(value,bool) or not isinstance(value,int):
        raise ValueError(f"{name} must be an integer.")
    if value<minimum or (maximum is not None and value>maximum):
        limit=f" and at most {maximum}" if maximum is not None else ""
        raise ValueError(f"{name} must be at least {minimum}{limit}.")
    return value

def single_event(total,favourable):
    total=_count(total,"Total outcomes",1)
    favourable=_count(favourable,"Favourable outcomes",0,total)
    return Fraction(favourable,total)

def complement(total,favourable):
    p=single_event(total,favourable)
    return 1-p

def union(total,a,b,overlap):
    total=_count(total,"Total outcomes",1)
    a=_count(a,"A outcomes",0,total); b=_count(b,"B outcomes",0,total)
    overlap=_count(overlap,"Intersection",0,min(a,b))
    if a+b-overlap>total: raise ValueError("The union count cannot exceed the total outcomes.")
    return Fraction(a+b-overlap,total)

def intersection(total,a,b,overlap):
    total=_count(total,"Total outcomes",1)
    a=_count(a,"A outcomes",0,total); b=_count(b,"B outcomes",0,total)
    overlap=_count(overlap,"Intersection",0,min(a,b))
    return Fraction(overlap,total)

def conditional_a_given_b(total,a,b,overlap):
    total=_count(total,"Total outcomes",1)
    a=_count(a,"A outcomes",0,total); b=_count(b,"B outcomes",0,total)
    overlap=_count(overlap,"Intersection",0,min(a,b))
    if b==0: raise ValueError("Conditional probability is undefined when B has zero outcomes.")
    return Fraction(overlap,b)

def experimental(trials,successes):
    trials=_count(trials,"Trials",1); successes=_count(successes,"Successes",0,trials)
    return Fraction(successes,trials)

def calculate(operation,**values):
    functions={"single":single_event,"complement":complement,"union":union,
               "intersection":intersection,"conditional":conditional_a_given_b,
               "empirical":experimental}
    if operation not in functions: raise ValueError("Unknown probability operation.")
    return functions[operation](**values)

if __name__=="__main__":
    print("MATH: BASTARD EDITION — PHASE 7 PROBABILITY")
    try:
        total=int(input("Total equally likely outcomes: "))
        favourable=int(input("Favourable outcomes for A: "))
        p=single_event(total,favourable)
        print(f"P(A) = {p} = {float(p):.6g} = {float(p)*100:.4g}%")
        print(f"P(not A) = {complement(total,favourable)}")
    except Exception as error:
        print("Error:",error)
