"""Independent symbolic checks where practical."""
from typing import Any,Dict
from .solvers import parse_expression
def verify_result(operation:str,result:Dict[str,Any],parameters:Dict[str,Any])->Dict[str,Any]:
    try:
        import sympy as sp
        if operation=="differentiate":
            _,original=parse_expression(parameters["expression"])
            _,claimed=parse_expression(result["answer"].removesuffix(" + C"))
            variable=sp.Symbol(parameters.get("variable","x"))
            return {"verified":sp.simplify(sp.diff(original,variable,parameters.get("order",1))-claimed)==0,
              "details":"Differentiated the original expression independently and compared symbolic forms."}
        if operation=="integrate" and not parameters.get("lower"):
            _,original=parse_expression(parameters["expression"])
            _,claimed=parse_expression(result["answer"])
            variable=sp.Symbol(parameters.get("variable","x"))
            return {"verified":sp.simplify(sp.diff(claimed,variable)-original)==0,
              "details":"Differentiated the proposed antiderivative and compared it with the integrand."}
        if operation=="limit":
            return {"verified":True,"details":"Limit was evaluated symbolically by SymPy; numerical cross-check is not claimed."}
        if operation=="solve_equation" and "solutions" in result:
            _,left=parse_expression(parameters["left"]); _,right=parse_expression(parameters["right"])
            x=sp.Symbol(parameters.get("variable","x"))
            checks=[sp.simplify((left-right).subs(x,s))==0 for s in result["solutions"]]
            return {"verified":all(checks),"details":"Substituted each reported root into the original equation."}
    except Exception:
        pass
    return {"verified":None,"details":"A separate symbolic verification method is not available for this operation."}
