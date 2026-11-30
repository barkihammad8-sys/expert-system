"""Forward-chaining inference engine with ranked rule selection and trace."""
from dataclasses import dataclass
from typing import List, Optional
from .knowledge_base import Rule, get_rules
from .assertions import get_assertions

@dataclass
class InferenceResult:
    topic: Optional[str]
    matched_rule: Optional[Rule]
    trace: List[str]
    fired_rules: List[Rule]

class InferenceEngine:
    def __init__(self,rules=None,assertions=None):
        self.rules=tuple(rules or get_rules())
        self.assertions=tuple(assertions or get_assertions())

    @staticmethod
    def _normalise(text):
        return " ".join(text.lower().replace("^","**").split())

    def infer(self,question):
        text=self._normalise(question)
        trace=["1. Received the natural-language question.","2. Normalised text and extracted observable keywords."]
        facts=set()
        for token in ("solve","equation","differentiate","derivative","integrate","integral","limit","log","ln","circle","rectangle","triangle","sin","cos","tan","factor","expand","x**2","x**3"):
            if token in text: facts.add(token)
        trace.append(f"3. Working-memory facts: {', '.join(sorted(facts)) or 'no recognised keywords'}.")
        candidates=[]
        for rule in self.rules:
            matched=[k for k in rule.keywords if k in text]
            if matched:
                score=len(matched)*10 + sum(3 for k in matched if "**" in k or "degree" in k)
                # Prefer the highest polynomial degree when several degree
                # keywords occur in the same expression (e.g. x**3 and x**2).
                if rule.rule_id == "ALG-CUBIC" and ("x**3" in text or "cubic" in text or "degree 3" in text):
                    score += 100
                elif rule.rule_id == "ALG-QUADRATIC" and "x**3" not in text and ("x**2" in text or "quadratic" in text):
                    score += 100
                candidates.append((score,rule,matched))
        candidates.sort(key=lambda item:item[0],reverse=True)
        fired=[item[1] for item in candidates]
        if not candidates:
            trace.append("4. Forward-chaining stopped: no rule condition matched.")
            return InferenceResult(None,None,trace,[])
        for index,(score,rule,matched) in enumerate(candidates[:5],1):
            trace.append(f"{index+3}. Rule {rule.rule_id} fired (matched: {', '.join(matched)}); THEN {rule.description}")
        selected=candidates[0][1]
        trace.append(f"Selected highest-scoring applicable rule: {selected.rule_id}.")
        trace.append(f"Knowledge base contains {len(self.rules)} rules and {len(self.assertions)} domain assertions.")
        return InferenceResult(selected.topic,selected,trace,fired)
