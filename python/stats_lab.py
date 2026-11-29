"""Phase 6 descriptive statistics and counting engine; Python standard library only."""
from collections import Counter
from math import factorial, sqrt, isfinite

def _data(values):
    result=[float(x) for x in values]
    if not result: raise ValueError("Enter at least one data value.")
    if len(result)>10000: raise ValueError("Datasets are limited to 10,000 values.")
    if any(not isfinite(x) for x in result): raise ValueError("Data values must be finite.")
    return result

def mean(values):
    a=_data(values); return sum(a)/len(a)

def median(values):
    a=sorted(_data(values)); n=len(a); m=n//2
    return a[m] if n%2 else (a[m-1]+a[m])/2

def mode(values):
    counts=Counter(_data(values)); high=max(counts.values())
    return sorted([x for x,count in counts.items() if count==high]) if high>1 else []

def data_range(values):
    a=_data(values); return max(a)-min(a)

def variance(values,sample=False):
    a=_data(values)
    if sample and len(a)<2: raise ValueError("Sample variance requires at least two values.")
    m=sum(a)/len(a)
    return sum((x-m)**2 for x in a)/(len(a)-1 if sample else len(a))

def standard_deviation(values,sample=False):
    return sqrt(variance(values,sample))

def quartiles(values):
    a=sorted(_data(values)); n=len(a); mid=n//2
    lower=a[:mid]; upper=a[(mid+1 if n%2 else mid):]
    return {"q1":median(lower) if lower else median(a),
            "q2":median(a),"q3":median(upper) if upper else median(a),
            "iqr":(median(upper) if upper else median(a))-(median(lower) if lower else median(a))}

def frequency(values):
    return dict(sorted(Counter(_data(values)).items()))

def permutations(n,r):
    if not isinstance(n,int) or not isinstance(r,int) or n<0 or r<0 or r>n:
        raise ValueError("Require integers with 0 <= r <= n.")
    return factorial(n)//factorial(n-r)

def combinations(n,r):
    if not isinstance(n,int) or not isinstance(r,int) or n<0 or r<0 or r>n:
        raise ValueError("Require integers with 0 <= r <= n.")
    return factorial(n)//(factorial(r)*factorial(n-r))

def summary(values):
    a=_data(values); q=quartiles(a); v=variance(a)
    return {"count":len(a),"mean":mean(a),"median":median(a),"mode":mode(a),
            "minimum":min(a),"maximum":max(a),"range":data_range(a),
            "population_variance":v,"population_standard_deviation":sqrt(v),
            "sample_variance":variance(a,True) if len(a)>1 else None,
            "sample_standard_deviation":standard_deviation(a,True) if len(a)>1 else None,
            **q}

if __name__=="__main__":
    print("MATH: BASTARD EDITION — PHASE 6 STATISTICS")
    try:
        values=[float(x.strip()) for x in input("Enter values separated by commas: ").split(",")]
        print("\nDESCRIPTIVE SUMMARY")
        for key,value in summary(values).items(): print(f"{key}: {value}")
        print("\nFrequency table")
        for value,count in frequency(values).items(): print(f"{value}: {count}")
    except Exception as error: print("Error:",error)
