"""Calculus expert-system reasoning pipeline."""
from typing import Any, Dict
from .inference_engine import InferenceEngine
from .nlp import parse_question
from .solvers import (differentiate, integrate, evaluate_limit, partial_differentiate,
    solve_ode, taylor_series, extrema, solve_equation, simplify, expand_expression, factor_expression)
from .verifier import verify_result

def _assertions(question, p, topic):
    rows=[{"Assertion":"Original question","Extracted fact":question},
      {"Assertion":"Recognised topic","Extracted fact":topic},
      {"Assertion":"Operation","Extracted fact":p["operation"]}]
    for key,label in [("expression","Expression"),("variable","Variable"),("point","Limit / expansion point"),("lower","Lower bound"),("upper","Upper bound"),("order","Derivative / series order"),("left","Left side of equation"),("right","Right side of equation")]:
        if key in p: rows.append({"Assertion":label,"Extracted fact":str(p[key])})
    if "variables" in p: rows.append({"Assertion":"Partial derivative variables","Extracted fact":", ".join(p["variables"])})
    return rows

class CalculusExpertSystem:
    def __init__(self): self.inference_engine=InferenceEngine()
    def ask(self, question: str) -> Dict[str, Any]:
        inference=self.inference_engine.infer(question)
        try:
            p=parse_question(question); op=p["operation"]
            topic={"differentiate":"Differentiation","integrate":"Integration","limit":"Limits","partial":"Partial derivatives","ode":"Differential equations","series":"Taylor and Maclaurin series","extrema":"Applications of derivatives","solve_equation":"Calculus equation solving"}.get(op,op.title())
            if op=="differentiate": result=differentiate(p["expression"],p["variable"],p.get("order",1))
            elif op=="integrate": result=integrate(p["expression"],p["variable"],p.get("lower"),p.get("upper"))
            elif op=="limit": result=evaluate_limit(p["expression"],p["variable"],p["point"],p.get("direction","+ -".replace(" ","")))
            elif op=="partial": result=partial_differentiate(p["expression"],p["variables"])
            elif op=="ode": result=solve_ode(p["expression"])
            elif op=="series": result=taylor_series(p["expression"],p["variable"],p["point"],p["order"])
            elif op=="extrema": result=extrema(p["expression"],p["variable"])
            elif op=="solve_equation": result=solve_equation(p["left"],p["right"],p["variable"])
            elif op=="simplify": result=simplify(p["expression"])
            elif op=="expand": result=expand_expression(p["expression"])
            elif op=="factor": result=factor_expression(p["expression"])
            else: raise ValueError("This operation is not part of the calculus system.")
            matched=inference.matched_rule
            rule={"rule_id":matched.rule_id,"topic":matched.topic,"keywords":list(matched.keywords),"description":matched.description} if matched else None
            trace=list(inference.trace)
            trace.append(f"Calculus operation executed: {op}.")
            trace.extend(result.get("steps",[]))
            verification=verify_result(op,result,p)
            trace.append("Verification: "+verification["details"])
            return {"success":True,"question":question,"topic":topic,"operation":op,"parsed_parameters":p,
              "assertions":_assertions(question,p,topic),"matched_assertions":[{"assertion_id":a.assertion_id,"domain":a.domain,"statement":a.statement} for a in inference.matched_assertions],"matched_rule":rule,"answer":result["answer"],
              "latex_answer":result.get("latex_answer"),"numeric_answer":result.get("numeric_answer"),
              "formula":result.get("formula"),"explanation":result.get("explanation",""),
              "steps":result.get("steps",[]),"verification":verification,"reasoning_trace":trace}
        except (ValueError,RuntimeError,TypeError,KeyError,ZeroDivisionError) as exc:
            return {"success":False,"question":question,"error":str(exc),"matched_rule":None,
              "assertions":[],"reasoning_trace":inference.trace}
# Backwards-compatible import for deployment code that used the old class name.
MathematicsExpertSystem=CalculusExpertSystem
