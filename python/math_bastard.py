"""
MATH: BASTARD EDITION — MULTILANGUAGE
Phase 1: Python touch calculator
Requirements: Python 3.8+ (standard library only)
Run: python math_bastard.py
"""
import ast
import math
import tkinter as tk

BG, PANEL, BTN, ACCENT, TEXT, MUTED = "#10131c", "#1a2030", "#293247", "#7c5cff", "#f4f6ff", "#aab2c8"

class MathEngine:
    OPS = {
        ast.Add: ("+", lambda a,b: a+b), ast.Sub: ("-", lambda a,b: a-b),
        ast.Mult: ("×", lambda a,b: a*b), ast.Div: ("÷", lambda a,b: a/b),
        ast.FloorDiv: ("//", lambda a,b: a//b), ast.Mod: ("%", lambda a,b: a%b),
        ast.Pow: ("^", lambda a,b: a**b),
    }
    UNARY = {ast.UAdd: ("+", lambda a:+a), ast.USub: ("-", lambda a:-a)}

    @staticmethod
    def fmt(v):
        if isinstance(v, float) and v.is_integer(): return str(int(v))
        return f"{v:.12g}" if isinstance(v, float) else str(v)

    def calculate(self, expression):
        expression = expression.replace("×","*").replace("÷","/").replace("^","**").replace("−","-")
        tree = ast.parse(expression, mode="eval")
        steps = []
        result = self.walk(tree.body, steps)
        if isinstance(result, complex) or not math.isfinite(float(result)):
            raise ValueError("Result is outside the supported range.")
        return result, steps

    def walk(self, node, steps):
        if isinstance(node, ast.Constant) and type(node.value) in (int,float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in self.OPS:
            a, b = self.walk(node.left,steps), self.walk(node.right,steps)
            symbol, fn = self.OPS[type(node.op)]
            if isinstance(node.op,(ast.Div,ast.FloorDiv,ast.Mod)) and b == 0:
                raise ZeroDivisionError("Division by zero is undefined.")
            value = fn(a,b)
            steps.append(f"{self.fmt(a)} {symbol} {self.fmt(b)} = {self.fmt(value)}")
            return value
        if isinstance(node, ast.UnaryOp) and type(node.op) in self.UNARY:
            value = self.walk(node.operand,steps)
            symbol, fn = self.UNARY[type(node.op)]
            answer = fn(value)
            steps.append(f"{symbol}{self.fmt(value)} = {self.fmt(answer)}")
            return answer
        raise ValueError("Use numbers, parentheses, +, −, ×, ÷, %, // and powers only.")

class Calculator:
    def __init__(self, root):
        self.root=root; self.root.title("MATH: BASTARD EDITION")
        self.root.configure(bg=BG); self.root.geometry("430x700"); self.root.minsize(340,560)
        self.engine=MathEngine(); self.value=tk.StringVar(); self.build()

    def build(self):
        tk.Label(self.root,text="MATH: BASTARD EDITION",bg=BG,fg=TEXT,font=("Arial",17,"bold")).pack(pady=(14,2))
        tk.Label(self.root,text="PHASE 1 • ARITHMETIC CORE",bg=BG,fg=MUTED,font=("Arial",9,"bold")).pack(pady=(0,12))
        self.display=tk.Entry(self.root,textvariable=self.value,justify="right",font=("Arial",25),bg=PANEL,fg=TEXT,insertbackground=TEXT,relief="flat",state="readonly")
        self.display.pack(fill="x",padx=14,ipady=17)
        self.answer=tk.Label(self.root,text="Answer appears here",bg=BG,fg=ACCENT,anchor="e",font=("Arial",18,"bold"))
        self.answer.pack(fill="x",padx=18,pady=(12,5))
        grid=tk.Frame(self.root,bg=BG); grid.pack(fill="both",expand=True,padx=12,pady=8)
        rows=[["AC","DEL","(",")"],["7","8","9","÷"],["4","5","6","×"],["1","2","3","−"],["0",".","%","+"],["^","//","±","="]]
        for r,row in enumerate(rows):
            grid.rowconfigure(r,weight=1)
            for c,label in enumerate(row):
                grid.columnconfigure(c,weight=1)
                tk.Button(grid,text=label,bg=ACCENT if label=="=" else BTN,fg=TEXT,activebackground="#927aff",relief="flat",bd=0,font=("Arial",16,"bold"),command=lambda x=label:self.press(x)).grid(row=r,column=c,sticky="nsew",padx=4,pady=4,ipady=7)
        tk.Label(self.root,text="STEP-BY-STEP",bg=BG,fg=MUTED,font=("Arial",9,"bold")).pack(anchor="w",padx=16,pady=(6,2))
        self.steps=tk.Text(self.root,height=6,bg=PANEL,fg=TEXT,relief="flat",font=("Consolas",10),wrap="word")
        self.steps.pack(fill="both",expand=True,padx=14,pady=(0,14))
        self.show_steps(["Enter an expression, then tap =."])

    def show_steps(self, lines):
        self.steps.configure(state="normal"); self.steps.delete("1.0","end")
        self.steps.insert("1.0","\n".join(lines)); self.steps.configure(state="disabled")

    def press(self,key):
        s=self.value.get()
        if key=="AC": self.value.set(""); self.answer.config(text="Answer appears here"); self.show_steps(["No steps yet."])
        elif key=="DEL": self.value.set(s[:-1])
        elif key=="±":
            if s: self.value.set("-("+s+")")
        elif key=="=": self.solve()
        else: self.value.set(s+key)

    def solve(self):
        if not self.value.get().strip(): return
        try:
            result,steps=self.engine.calculate(self.value.get())
            answer=self.engine.fmt(result); self.answer.config(text="= "+answer)
            self.show_steps(steps+["Final answer: "+answer])
        except Exception as e:
            self.answer.config(text="Check expression"); self.show_steps([str(e)])

if __name__=="__main__":
    root=tk.Tk(); Calculator(root); root.mainloop()
