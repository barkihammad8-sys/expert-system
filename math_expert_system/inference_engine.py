"""Forward-chaining style topic and rule selection for the calculus expert system."""
from dataclasses import dataclass
from typing import List, Optional
from .knowledge_base import Rule, get_rules
from .assertions import Assertion, get_assertions

@dataclass
class InferenceResult:
    topic: Optional[str]
    matched_rule: Optional[Rule]
    trace: List[str]
    fired_rules: List[Rule]
    matched_assertions: List[Assertion]

class InferenceEngine:
    def __init__(self, rules=None, assertions=None):
        self.rules = tuple(rules or get_rules())
        self.assertions = tuple(assertions or get_assertions())

    def infer(self, question):
        text = " ".join(question.lower().replace("^", "**").replace("−", "-").split())
        aliases = {
            "differentiation": ("differentiate", "derivative", "differentiate partially"),
            "integration": ("integrate", "integral", "antiderivative"),
            "limits": ("limit", "lim ", "approaches", "tends to"),
            "multivariable calculus": ("partial derivative", "partial differentiate", "gradient", "double integral"),
            "series": ("taylor", "maclaurin", "power series", "series of"),
            "applications": ("stationary", "critical point", "maximum", "minimum", "optimization", "arc length", "related rates"),
            "differential equations": ("differential equation", "ode", "solve ode"),
            "numerical calculus": ("numerical", "approximate derivative", "trapezoidal", "simpson", "newton iteration", "bisection"),
            "parametric calculus": ("parametric", "polar", "dy/dt", "dx/dt"),
            "verification and domains": ("verify", "check answer", "domain", "where defined")
        }
        trace = ["1. Received the user's calculus question.",
                 "2. Normalised the wording and searched the calculus production-rule knowledge base."]
        topic = None
        for candidate, words in aliases.items():
            if any(word in text for word in words):
                topic = candidate
                break
        if topic is None:
            trace.append("3. No calculus topic was confidently identified; the parser may still recognise a supported expression pattern.")
            return InferenceResult(None, None, trace, [], [])
        candidates = [r for r in self.rules if r.topic == topic]
        explicit = [r for r in candidates if any(k.lower() in text for k in r.keywords)]
        chosen = explicit[0] if explicit else None

        # Select the method most consistent with the requested operation and expression form.
        preferences = []
        if topic == "differentiation":
            if "product rule" in text: preferences = ["product rule"]
            elif "quotient rule" in text: preferences = ["quotient rule"]
            elif "chain rule" in text: preferences = ["chain rule"]
            elif any(fn in text for fn in ("sin(", "cos(", "exp(", "e**", "log(", "ln(")) and ("*" in text or any(token+" " in text for token in ("x", "y", "z", "t")) or (" " in text))):
                preferences = ["product rule", "chain rule"]
            elif ")**" in text or "sqrt(" in text or "sin(" in text or "cos(" in text:
                preferences = ["chain rule", "power rule"]
            elif "**" in text: preferences = ["power rule"]
            else: preferences = ["sum rule", "definition"]
        elif topic == "integration":
            if "by parts" in text or ("*" in text and any(fn in text for fn in ("exp(", "e**", "sin(", "cos(", "log("))):
                preferences = ["integration by parts", "substitution"]
            elif "substitution" in text or "u-sub" in text: preferences = ["substitution"]
            elif "partial fraction" in text: preferences = ["partial fractions"]
            elif "trigonometric" in text: preferences = ["trigonometric substitution"]
            elif "1/" in text or "ln(" in text: preferences = ["logarithmic antiderivative"]
            else: preferences = ["power antiderivative", "linearity"]
        elif topic == "limits":
            if "sin(" in text or "cos(" in text: preferences = ["trigonometric limits"]
            elif "infinity" in text or "oo" in text: preferences = ["limits at infinity"]
            elif "left" in text or "right" in text: preferences = ["one-sided limits"]
            elif "0/0" in text or "l'hopital" in text or "lhopital" in text: preferences = ["LHopital rule"]
            else: preferences = ["factor cancellation", "finite limits"]
        elif topic == "series":
            preferences = ["Maclaurin expansion" if "maclaurin" in text or "x = 0" in text else "Taylor expansion"]
        elif topic == "applications":
            preferences = ["first derivative test" if "stationary" in text or "critical" in text else "optimization"]
        elif topic == "multivariable calculus":
            preferences = ["partial derivative x" if "with respect to x" in text else "partial derivative y"]
        for preference in preferences:
            if chosen is None:
                chosen = next((r for r in candidates if preference.lower() in " ".join(r.keywords).lower()), None)
            if chosen is not None:
                break
        if chosen is None and candidates:
            chosen = candidates[0]

        domain_alias = {
            "limits": "Limits", "differentiation": "Differentiation", "integration": "Integration",
            "applications": "Applications", "multivariable calculus": "Multivariable calculus",
            "series": "Series", "differential equations": "Differential Equations",
            "numerical calculus": "Numerical Calculus", "parametric calculus": "Parametric Calculus",
            "verification and domains": "Verification and Domains"
        }
        fact_domain = domain_alias[topic]
        relevant_facts = [a for a in self.assertions if a.domain == fact_domain][:5]
        if chosen:
            trace.append(f"3. Fired production rule {chosen.rule_id}: IF the question matches {', '.join(chosen.keywords)}, THEN {chosen.description}")
        trace.append(f"4. Consulted {len(relevant_facts)} stored assertions from the {fact_domain} domain.")
        for fact in relevant_facts[:3]:
            trace.append(f"   Assertion {fact.assertion_id}: {fact.statement}")
        trace.append(f"5. Selected calculus domain: {topic}.")
        trace.append(f"6. Knowledge base contains {len(self.rules)} production rules and {len(self.assertions)} assertions.")
        return InferenceResult(topic, chosen, trace, [chosen] if chosen else [], relevant_facts)
