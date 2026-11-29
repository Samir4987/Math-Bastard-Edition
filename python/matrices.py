"""Phase 4 matrix engine for MATH: BASTARD EDITION. Uses Python's standard library only."""
def _matrix(A):
    rows=[list(map(float,row)) for row in A]
    if not rows or not rows[0] or any(len(r)!=len(rows[0]) for r in rows): raise ValueError("Matrix must be non-empty and rectangular.")
    if len(rows)>12 or len(rows[0])>12: raise ValueError("Matrices are limited to 12 x 12.")
    return rows

def transpose(A):
    A=_matrix(A); return [list(row) for row in zip(*A)]

def add(A,B):
    A=_matrix(A); B=_matrix(B)
    if (len(A),len(A[0]))!=(len(B),len(B[0])): raise ValueError("Addition requires equal dimensions.")
    return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]

def subtract(A,B):
    A=_matrix(A); B=_matrix(B)
    if (len(A),len(A[0]))!=(len(B),len(B[0])): raise ValueError("Subtraction requires equal dimensions.")
    return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]

def multiply(A,B):
    A=_matrix(A); B=_matrix(B)
    if len(A[0])!=len(B): raise ValueError("Columns of A must equal rows of B.")
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def rref(A, tol=1e-12):
    M=_matrix(A); lead=0; row=0
    while row<len(M) and lead<len(M[0]):
        pivot_row=row
        while pivot_row<len(M) and abs(M[pivot_row][lead])<tol: pivot_row+=1
        if pivot_row==len(M):
            lead+=1
            continue
        M[pivot_row],M[row]=M[row],M[pivot_row]
        pivot=M[row][lead]; M[row]=[x/pivot for x in M[row]]
        for k in range(len(M)):
            if k!=row:
                factor=M[k][lead]; M[k]=[x-factor*y for x,y in zip(M[k],M[row])]
        row+=1; lead+=1
    return [[0.0 if abs(x)<tol*100 else x for x in row] for row in M]

def determinant(A):
    M=_matrix(A); n=len(M)
    if len(M[0])!=n: raise ValueError("Determinant requires a square matrix.")
    det=1.0
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c]))
        if abs(M[p][c])<1e-12: return 0.0
        if p!=c: M[p],M[c]=M[c],M[p]; det=-det
        pivot=M[c][c]; det*=pivot
        for r in range(c+1,n):
            f=M[r][c]/pivot
            for j in range(c+1,n): M[r][j]-=f*M[c][j]
    return det

def inverse(A):
    A=_matrix(A); n=len(A)
    if len(A[0])!=n: raise ValueError("Inverse requires a square matrix.")
    R=rref([row+[1.0 if i==j else 0.0 for j in range(n)] for i,row in enumerate(A)])
    if any(abs(R[i][j]-(1.0 if i==j else 0.0))>1e-8 for i in range(n) for j in range(n)):
        raise ValueError("Matrix is singular; inverse does not exist.")
    return [row[n:] for row in R]

def solve(A,B):
    A=_matrix(A); B=_matrix(B); n=len(A)
    if len(A[0])!=n: raise ValueError("A must be square.")
    if len(B)!=n or len(B[0])!=1: raise ValueError("B must be a matching single-column matrix.")
    R=rref([a+[b[0]] for a,b in zip(A,B)])
    if any(all(abs(x)<1e-9 for x in row[:n]) and abs(row[n])>1e-9 for row in R):
        raise ValueError("System is inconsistent.")
    if any(abs(R[i][i]-1)>1e-8 for i in range(n)): raise ValueError("System does not have a unique solution.")
    return [[row[n]] for row in R]

def calculate(A, operation, B=None):
    funcs={"add":lambda:add(A,B),"subtract":lambda:subtract(A,B),"multiply":lambda:multiply(A,B),
           "transpose":lambda:transpose(A),"determinant":lambda:determinant(A),
           "inverse":lambda:inverse(A),"rref":lambda:rref(A),"solve":lambda:solve(A,B)}
    if operation not in funcs: raise ValueError("Unknown matrix operation.")
    result=funcs[operation]()
    return result, [f"Operation: {operation}.", "Apply the corresponding matrix rules and dimension checks.", f"Result: {result}"]

if __name__=="__main__":
    print("MATH: BASTARD EDITION — PHASE 4 MATRICES")
    print("Enter rows as space-separated values; finish with a blank line.")
    def read_matrix(name):
        print(name); rows=[]
        while True:
            line=input()
            if not line.strip(): break
            rows.append([float(x) for x in line.replace(","," ").split()])
        return rows
    try:
        A=read_matrix("Matrix A")
        op=input("Operation (add/subtract/multiply/transpose/determinant/inverse/rref/solve): ").strip().lower()
        B=read_matrix("Matrix B") if op in ("add","subtract","multiply","solve") else None
        answer,steps=calculate(A,op,B)
        print("\nAnswer:",answer)
        for i,s in enumerate(steps,1): print(f"{i}. {s}")
    except Exception as error: print("Error:",error)
