"""Rule matching for calculus-only questions."""
from dataclasses import dataclass
from typing import List,Optional
from .knowledge_base import Rule,get_rules
from .assertions import get_assertions
@dataclass
class InferenceResult:
    topic:Optional[str]
    matched_rule:Optional[Rule]
    trace:List[str]
    fired_rules:List[Rule]
class InferenceEngine:
    def __init__(self,rules=None,assertions=None):
        self.rules=tuple(rules or get_rules()); self.assertions=tuple(assertions or get_assertions())
    def infer(self,question):
        text=" ".join(question.lower().replace("^","**").split())
        topic_aliases={"differentiation":("differentiate","derivative"),"integration":("integrate","integral","antiderivative"),"limits":("limit","approaches","tends to"),"multivariable calculus":("partial derivative","partial differentiate","gradient"),"series":("taylor","maclaurin","power series"),"applications":("stationary","critical point","maximum","minimum","optimization","arc length"),"differential equations":("differential equation","ode"),"numerical calculus":("numerical","approximate derivative"),"parametric calculus":("parametric","polar"),"verification and domains":("verify","check answer","domain") }
        trace=["1. Received the calculus question.","2. Normalised the input and extracted topic keywords."]
        scored=[]
        for rule in self.rules:
            hits=[k for k in rule.keywords if k in text]
            if not hits:
                hits=[alias for alias in topic_aliases.get(rule.topic, ()) if alias in text]
            if hits:
                score=len(hits)
                if rule.rule_id=="CAL-ODE" and ("differential equation" in text or "ode " in text): score += 100
                if rule.rule_id=="CAL-PARTIAL" and ("partial derivative" in text or "partial differentiate" in text): score += 100
                scored.append((score,rule,hits))
        scored.sort(key=lambda item:item[0],reverse=True)
        if not scored:
            trace.append("3. No named calculus production rule matched; parser will attempt supported pattern recognition.")
            return InferenceResult(None,None,trace,[])
        for i,(_,rule,hits) in enumerate(scored[:5],1):
            trace.append(f"{i+2}. Rule {rule.rule_id} matched {', '.join(hits)}; THEN {rule.description}")
        best=scored[0][1]
        trace.append(f"Selected rule: {best.rule_id}.")
        trace.append(f"Calculus knowledge base: {len(self.rules)} rules and {len(self.assertions)} facts.")
        return InferenceResult(best.topic,best,trace,[x[1] for x in scored])
