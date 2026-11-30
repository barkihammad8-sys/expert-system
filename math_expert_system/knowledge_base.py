"""Calculus-only production rules used by the inference engine."""
from dataclasses import dataclass
from typing import Tuple
@dataclass(frozen=True)
class Rule:
    rule_id:str
    topic:str
    keywords:Tuple[str,...]
    description:str
_RULES=[
("CAL-DIFF","differentiation",("differentiate","derivative"),"Differentiate the expression using applicable derivative rules."),
("CAL-POWER","differentiation",("power rule","x^"),"Apply d(x^n)/dx = n*x^(n-1)."),
("CAL-PRODUCT","differentiation",("product rule","product"),"Apply (uv)' = u'v + uv'."),
("CAL-QUOTIENT","differentiation",("quotient rule","quotient"),"Apply (u/v)' = (u'v-uv')/v^2."),
("CAL-CHAIN","differentiation",("chain rule","composite"),"Apply the chain rule to a composite function."),
("CAL-TRIG-D","differentiation",("sin","cos","tan","trigonometric"),"Apply standard trigonometric derivative identities."),
("CAL-EXP-LOG-D","differentiation",("exp","exponential","ln","log"),"Apply exponential and logarithmic derivative rules."),
("CAL-INTEGRAL","integration",("integrate","integral","antiderivative"),"Find an antiderivative and include the constant C."),
("CAL-DEFINITE","integration",("definite integral","from","to"),"Evaluate an antiderivative at the upper bound minus lower bound."),
("CAL-SUBSTITUTION","integration",("substitution","u-substitution"),"Use substitution when an inner function and its derivative are present."),
("CAL-PARTS","integration",("integration by parts","by parts"),"Use integral u dv = uv - integral v du."),
("CAL-PARTIAL-FRACTIONS","integration",("partial fractions",), "Decompose a rational function before integrating."),
("CAL-LIMIT","limits",("limit","lim","approaches"),"Evaluate a limit using limit laws and applicable techniques."),
("CAL-ONE-SIDED","limits",("left hand","right hand","from left","from right"),"Evaluate the specified one-sided limit."),
("CAL-INFINITY","limits",("infinity","inf","oo"),"Evaluate end behavior as the variable tends to infinity."),
("CAL-PARTIAL","multivariable calculus",("partial derivative","partial differentiate","wrt"),"Differentiate with respect to one variable while holding others constant."),
("CAL-ODE","differential equations",("differential equation","ode"),"Solve a supported ordinary differential equation."),
("CAL-SERIES","series",("taylor","maclaurin","series"),"Construct a Taylor or Maclaurin expansion."),
("CAL-EXTREMA","applications",("stationary points","critical points","extrema","maxima","minima"),"Find stationary points and classify with the second derivative test."),
("CAL-IMPLICIT","differentiation",("implicit differentiation","implicitly"),"Differentiate both sides and solve for dy/dx."),
("CAL-RELATED-RATES","applications",("related rates",),"Translate the relationship into a time-dependent equation and differentiate."),
("CAL-AREA","applications",("area under","area between curves"),"Set up a definite integral for the requested area."),
("CAL-ARC","applications",("arc length",),"Use the arc-length integral for a differentiable curve."),
("CAL-VERIFICATION","verification",("verify","check answer"),"Check a derivative by differentiating or an antiderivative by differentiating the result."),
]
def get_rules(): return tuple(Rule(*r) for r in _RULES)
