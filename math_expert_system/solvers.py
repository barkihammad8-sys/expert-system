"""Symbolic calculus solvers with transparent, teacher-style solution steps."""
import re
from typing import Any, Dict

_ALLOWED = re.compile(r"^[0-9A-Za-z_+\-*/().,\s^=!<>|]+$")

def parse_expression(expression: str):
    if not expression or not _ALLOWED.fullmatch(expression) or "__" in expression:
        raise ValueError("Expression contains unsupported characters.")
    import sympy as sp
    from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
        implicit_multiplication_application, convert_xor)
    symbols = {n: sp.Symbol(n) for n in "x y z t u v w a b c".split()}
    local = dict(symbols)
    local.update({"pi":sp.pi,"e":sp.E,"E":sp.E,"oo":sp.oo,"inf":sp.oo,
      "sqrt":sp.sqrt,"sin":sp.sin,"cos":sp.cos,"tan":sp.tan,"sec":sp.sec,
      "csc":sp.csc,"cot":sp.cot,"asin":sp.asin,"acos":sp.acos,"atan":sp.atan,
      "sinh":sp.sinh,"cosh":sp.cosh,"tanh":sp.tanh,"exp":sp.exp,
      "log":sp.log,"ln":sp.log,"Abs":sp.Abs,"abs":sp.Abs})
    glob={"__builtins__":{},"Symbol":sp.Symbol,"Integer":sp.Integer,"Float":sp.Float,
      "Rational":sp.Rational,"Add":sp.Add,"Mul":sp.Mul,"Pow":sp.Pow,
      "factorial":sp.factorial,"Tuple":sp.Tuple}
    try:
        expr=parse_expr(expression,local_dict=local,global_dict=glob,
          transformations=standard_transformations+(implicit_multiplication_application,convert_xor),
          evaluate=True)
    except Exception as exc:
        raise ValueError(f"Cannot parse the mathematical expression: {expression}") from exc
    return sp, expr

def _result(sp, answer, steps, formula=None, numeric=None):
    return {"answer":str(answer),"latex_answer":sp.latex(answer),
      "steps":steps,"explanation":"\n".join(steps),
      "formula":formula,"numeric_answer":numeric}


def _teacher_derivative_steps(sp, f, x, d, order):
    if order > 1:
        return [f"1. Identify f({x}) = {sp.sstr(f)}.",
                f"2. Differentiate repeatedly {order} times.",
                f"3. Final derivative: {sp.sstr(d)}."]
    if not f.has(x):
        return ["1. The expression is constant with respect to the requested variable.",
                "2. Apply the constant rule: d(c)/dx = 0.",
                "3. Therefore the derivative is 0."]
    if isinstance(f, sp.Mul) and sum(1 for q in f.args if q.has(x)) >= 2:
        factors=[q for q in f.args if q.has(x)]
        u,v=factors[0],sp.Mul(*factors[1:])
        du,dv=sp.diff(u,x),sp.diff(v,x)
        return [f"1. Identify u={sp.sstr(u)} and v={sp.sstr(v)}.",
                f"2. Differentiate: u'={sp.sstr(du)}, v'={sp.sstr(dv)}.",
                "3. Apply the product rule: (uv)'=u'v+uv'.",
                f"4. Substitute: ({sp.sstr(du)})({sp.sstr(v)})+({sp.sstr(u)})({sp.sstr(dv)}).",
                f"5. Simplify: {sp.sstr(d)}."]
    if isinstance(f, sp.Pow) and f.base.has(x) and not f.exp.has(x):
        return [f"1. Identify the outer power: [{sp.sstr(f.base)}]^{sp.sstr(f.exp)}.",
                "2. Apply the chain rule and power rule: n*u^(n-1)*u'.",
                f"3. Differentiate the inner function: {sp.sstr(sp.diff(f.base,x))}.",
                f"4. Simplify: {sp.sstr(d)}."]
    if isinstance(f, sp.Add):
        return [f"1. Split into terms: {', '.join(sp.sstr(q) for q in f.args)}.",
                "2. Apply the sum rule: differentiate each term separately.",
                "3. Use the power and elementary-function rules as required.",
                f"4. Combine the derivatives: {sp.sstr(d)}."]
    return [f"1. Identify f({x})={sp.sstr(f)}.",
            "2. Apply the appropriate elementary derivative rule.",
            f"3. Simplify: {sp.sstr(d)}."]

def differentiate(expression, variable="x", order=1):
    sp, f=parse_expression(expression); x=sp.Symbol(variable)
    if order < 1 or order > 10: raise ValueError("Derivative order must be between 1 and 10.")
    d=sp.diff(f,x,order)
    steps=_teacher_derivative_steps(sp,f,x,d,order)
    return _result(sp,d,steps,formula="dⁿf/dxⁿ")

def integrate(expression, variable="x", lower=None, upper=None):
    sp,f=parse_expression(expression); x=sp.Symbol(variable)
    from sympy.integrals.manualintegrate import integral_steps, DontKnowRule
    if lower is None and upper is None:
        value=sp.integrate(f,x)
        try:
            rule=integral_steps(f,x)
            rule_name=type(rule).__name__
        except Exception: rule_name="symbolic integration"
        steps=[f"1. Identify the integrand: {sp.sstr(f)}.",
          f"2. Select an antiderivative strategy ({rule_name}).",
          "3. Integrate using the applicable substitution, parts, trigonometric, partial-fraction or standard integral rule.",
          f"4. Add the constant of integration: {sp.sstr(value)} + C."]
        answer=sp.Integral(f,x) if isinstance(value, sp.Integral) else value
        payload=_result(sp,answer,steps,formula="∫ f(x) dx = F(x) + C")
        payload["answer"] = str(answer) + " + C"
        payload["latex_answer"] = sp.latex(answer) + r" + C"
        return payload
    lo=sp.sympify(lower); hi=sp.sympify(upper)
    value=sp.integrate(f,(x,lo,hi))
    steps=[f"1. Identify the definite integral: ∫[{sp.sstr(lo)}, {sp.sstr(hi)}] {sp.sstr(f)} d{variable}.",
      "2. Find an antiderivative F using the applicable integration rule.",
      f"3. Apply the Fundamental Theorem of Calculus: F({sp.sstr(hi)}) − F({sp.sstr(lo)}).",
      f"4. Evaluate and simplify: {sp.sstr(value)}."]
    return _result(sp,value,steps,formula="∫ₐᵇ f(x) dx = F(b) − F(a)")

def evaluate_limit(expression, variable="x", point="0", direction="+-"):
    sp,f=parse_expression(expression); x=sp.Symbol(variable); p=sp.sympify(point)
    if direction not in ("+-","+","-"): raise ValueError("Limit direction must be '+-', '+' or '-'.")
    value=sp.limit(f,x,p,dir=direction)
    steps=[f"1. Identify the limit: lim({variable}→{sp.sstr(p)}) {sp.sstr(f)}.",
      "2. Check direct substitution and simplify if the expression is defined.",
      "3. If substitution is indeterminate, use symbolic limit methods such as factorisation, cancellation, standard limits or L'Hôpital's rule when its conditions hold.",
      f"4. The limit is {sp.sstr(value)}."]
    numeric=str(sp.N(value,12)) if value.is_number and value.is_finite else None
    return _result(sp,value,steps,formula="Limit laws / applicable indeterminate-form method",numeric=numeric)

def partial_differentiate(expression, variables):
    sp,f=parse_expression(expression); steps=[f"1. Identify f = {sp.sstr(f)}."]
    out=f
    for v in variables:
        out=sp.diff(out,sp.Symbol(v))
        steps.append(f"2. Differentiate partially with respect to {v}, treating other variables as constants: {sp.sstr(out)}.")
    return _result(sp,out,steps,formula="Partial derivative")

def solve_ode(expression, function="y", variable="x"):
    import sympy as sp
    from sympy.parsing.sympy_parser import parse_expr, standard_transformations, convert_xor
    x=sp.Symbol(variable); yfun=sp.Function(function)
    if not _ALLOWED.fullmatch(expression) or "__" in expression:
        raise ValueError("Unsupported characters in differential equation.")
    local={"x":x,function:yfun}
    glob={"__builtins__":{},"Symbol":sp.Symbol,"Function":sp.Function,"Derivative":sp.Derivative,
      "Eq":sp.Eq,"Equality":sp.Eq,"Integer":sp.Integer,"Float":sp.Float,
      "Add":sp.Add,"Mul":sp.Mul,"Pow":sp.Pow}
    expression=expression.replace("eq(","Eq(").replace("derivative(","Derivative(")
    try:
        eq=parse_expr(expression,local_dict=local,global_dict=glob,
          transformations=standard_transformations+(convert_xor,),evaluate=True)
    except Exception as exc:
        raise ValueError("Use symbolic ODE notation such as Eq(Derivative(y(x), x), y(x)).") from exc
    if not eq.has(sp.Derivative):
        raise ValueError("For an ODE, enter an equation containing derivatives, e.g. Eq(Derivative(y(x),x), y(x)).")
    solution=sp.dsolve(eq)
    steps=["1. Identify the differential equation and its dependent/independent variables.",
      "2. Classify the equation and select a suitable symbolic solution method.",
      "3. Solve for the unknown function, retaining arbitrary constants.",
      f"4. General solution: {sp.sstr(solution)}."]
    return _result(sp,solution,steps,formula="Differential-equation solution")

def taylor_series(expression, variable="x", point="0", order=6):
    sp,f=parse_expression(expression); x=sp.Symbol(variable); p=sp.sympify(point)
    if order<1 or order>20: raise ValueError("Series order must be between 1 and 20.")
    value=sp.series(f,x,p,order).removeO()
    steps=[f"1. Expand f({variable}) = {sp.sstr(f)} around {variable} = {sp.sstr(p)}.",
      "2. Compute the required derivatives at the expansion point.",
      "3. Form the Taylor polynomial Σ f⁽ⁿ⁾(a)(x−a)ⁿ/n!.",
      f"4. Truncate to order {order}: {sp.sstr(value)}."]
    return _result(sp,value,steps,formula="Taylor series")

def extrema(expression, variable="x"):
    sp,f=parse_expression(expression); x=sp.Symbol(variable)
    first=sp.diff(f,x); second=sp.diff(first,x)
    critical=sp.solve(first,x)
    rows=[]
    for point in critical:
        curvature=sp.simplify(second.subs(x,point))
        kind="local minimum" if curvature.is_positive else "local maximum" if curvature.is_negative else "classification inconclusive"
        rows.append((point,sp.simplify(f.subs(x,point)),kind))
    answer="; ".join(f"x={a}, f(x)={b} ({k})" for a,b,k in rows) or "No stationary points found"
    steps=[f"1. Differentiate: f'({variable}) = {sp.sstr(first)}.",
      "2. Solve f'(x)=0 to find stationary points.",
      f"3. Compute second derivative: f''({variable}) = {sp.sstr(second)}.",
      "4. Use the second-derivative test where its value is nonzero."]
    steps += [f"5. At x={a}, f(x)={b}: {k}." for a,b,k in rows]
    return {"answer":answer,"latex_answer":sp.latex(sp.Tuple(*[sp.Tuple(a,b) for a,b,_ in rows])) if rows else sp.latex(sp.S.NaN),"steps":steps,"explanation":"\n".join(steps),"formula":"f'(x)=0; classify using f''(x)"}

def solve_equation(left,right="0",variable="x"):
    sp,l=parse_expression(left); _,r=parse_expression(right); x=sp.Symbol(variable)
    sols=sp.solve(sp.Eq(l,r),x)
    answer="; ".join(f"{variable} = {sp.sstr(s)}" for s in sols) if sols else "No solution found"
    steps=[f"1. Set up the equation: {sp.sstr(l)} = {sp.sstr(r)}.",
      f"2. Rearrange to {sp.sstr(l-r)} = 0.",
      f"3. Solve for {variable}.",
      f"4. Solution set: {answer}."]
    return {"answer":answer,"latex_answer":sp.latex(sp.FiniteSet(*sols)) if sols else r"\varnothing","solutions":sols,"steps":steps,"explanation":"\n".join(steps),"formula":"Solve the resulting equation"}

def simplify(expression):
    sp,f=parse_expression(expression); v=sp.simplify(f)
    return _result(sp,v,[f"1. Start with {sp.sstr(f)}.","2. Apply valid algebraic simplifications.",f"3. Simplified result: {sp.sstr(v)}."])

def expand_expression(expression):
    sp,f=parse_expression(expression); v=sp.expand(f)
    return _result(sp,v,[f"1. Start with {sp.sstr(f)}.","2. Apply distributive and exponent rules.",f"3. Expanded result: {sp.sstr(v)}."])

def factor_expression(expression):
    sp,f=parse_expression(expression); v=sp.factor(f)
    return _result(sp,v,[f"1. Start with {sp.sstr(f)}.","2. Find common factors and factorable patterns.",f"3. Factorised result: {sp.sstr(v)}."])
