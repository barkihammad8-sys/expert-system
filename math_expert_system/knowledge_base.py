"""Mathematics production-rule knowledge base: exactly 100 distinct IF-THEN rules."""
from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class Rule:
    rule_id: str
    topic: str
    keywords: Tuple[str, ...]
    description: str

_BASE = [
("ALG-LINEAR","algebra",("solve","equation","linear"),"Solve a one-variable linear equation."),
("ALG-QUADRATIC","algebra",("quadratic","x^2","x**2"),"Solve a quadratic equation."),
("ALG-CUBIC","algebra",("cubic","x^3","x**3","degree 3"),"Solve a cubic equation."),
("CAL-DIFF","calculus",("differentiate","derivative"),"Differentiate an expression symbolically."),
("CAL-INTEGRATE","calculus",("integrate","integral","antiderivative"),"Integrate an expression symbolically."),
("CAL-LIMIT","calculus",("limit","approaches","tends to"),"Evaluate a mathematical limit."),
("ALG-EXPAND","algebra",("expand","expansion"),"Expand an algebraic expression."),
("ALG-FACTOR","algebra",("factor","factorise","factorize"),"Factor an algebraic expression."),
("LOG","logarithms",("log","logarithm","ln","natural log"),"Evaluate a logarithm with a specified or default base."),
("GEO-CIRCLE","geometry",("circle","radius"),"Calculate circle area or circumference."),
("GEO-RECTANGLE","geometry",("rectangle","length","width"),"Calculate rectangle area or perimeter."),
("GEO-TRIANGLE","geometry",("triangle","base","height"),"Calculate triangle area."),
("TRIG","trigonometry",("sin","sine","cos","cosine","tan","tangent"),"Evaluate a trigonometric ratio in degrees."),
]
# Additional domain-specific rules. Each describes a distinct mathematical condition or conclusion.
_GROUPS = [
("ALG","algebra",[
("degree 0","A degree-zero polynomial is constant; compare it with zero to determine whether all or no values satisfy it."),
("degree 1","A first-degree polynomial has at most one root; isolate the variable using inverse operations."),
("degree 2","For a quadratic, compute the discriminant b²−4ac before classifying its roots."),
("discriminant positive","A positive discriminant indicates two distinct real roots."),
("discriminant zero","A zero discriminant indicates one repeated real root."),
("discriminant negative","A negative discriminant indicates a complex-conjugate root pair."),
("zero product","If a product equals zero, set each factor equal to zero."),
("common factor","Extract the greatest common factor before attempting further factorisation."),
("difference squares","A²−B² factors into (A−B)(A+B)."),
("perfect square","A²+2AB+B² factors into (A+B)²."),
("sum like terms","Combine terms only when their variable parts and exponents match."),
("add polynomials","Add polynomials by combining coefficients of like powers."),
("subtract polynomials","Subtract polynomials by distributing the negative sign to every term."),
("multiply monomials","Multiply coefficients and add exponents of equal bases."),
("divide monomials","Divide coefficients and subtract exponents of equal bases."),
("power of power","Raise a power to a power by multiplying exponents."),
("negative exponent","A negative integer exponent denotes the reciprocal of the corresponding positive power."),
("zero exponent","A nonzero base raised to zero equals one."),
("fraction equation","Clear nonzero denominators before solving a rational equation."),
("absolute value","An absolute-value equation |u|=c has no solution for c<0 and splits into two cases for c≥0."),
]),
("CAL","calculus",[
("power rule","For xⁿ, differentiation gives n·xⁿ⁻¹."),
("constant derivative","The derivative of a constant is zero."),
("sum derivative","Differentiate a sum term by term."),
("constant multiple","A constant factor remains outside the derivative."),
("product rule","For uv, differentiate as u'v+uv'."),
("quotient rule","For u/v, differentiate as (u'v−uv')/v² where v is nonzero."),
("chain rule","For a composition f(g(x)), differentiate as f'(g(x))g'(x)."),
("derivative sine","The derivative of sin(x) is cos(x)."),
("derivative cosine","The derivative of cos(x) is −sin(x)."),
("derivative exponential","The derivative of exp(x) is exp(x)."),
("derivative logarithm","The derivative of ln(x) is 1/x for x>0."),
("integral power","The antiderivative of xⁿ is xⁿ⁺¹/(n+1)+C for n≠−1."),
("integral constant","The antiderivative of constant k is kx+C."),
("integral sum","Integrate sums term by term."),
("integral sine","The antiderivative of sin(x) is −cos(x)+C."),
("integral cosine","The antiderivative of cos(x) is sin(x)+C."),
("definite integral","Evaluate a definite integral using an antiderivative at upper minus lower bound."),
("fundamental theorem","Differentiating an accumulated integral recovers its integrand under continuity conditions."),
("stationary point","A differentiable function may have a stationary point where its first derivative is zero."),
("second derivative","The second derivative can classify a stationary point when its sign is nonzero."),
]),
("LOG","logarithms",[
("log product","The logarithm of a product is the sum of logarithms with the same valid base."),
("log quotient","The logarithm of a quotient is the difference of logarithms."),
("log power","A power inside a logarithm becomes a multiplier."),
("change base","Convert logarithm bases using log_b(a)=ln(a)/ln(b)."),
("log one","The logarithm of one is zero for any valid base."),
("log base itself","The logarithm of a positive base to itself is one."),
("natural logarithm","The natural logarithm uses base e."),
("common logarithm","The common logarithm uses base ten."),
("log domain","A real logarithm requires a positive argument."),
("log base domain","A real logarithm base must be positive and different from one."),
]),
("GEO","geometry",[
("circle area","Circle area is πr² for radius r."),
("circle circumference","Circle circumference is 2πr."),
("diameter","A circle diameter equals twice its radius."),
("radius","A circle radius equals half its diameter."),
("rectangle area","Rectangle area equals length multiplied by width."),
("rectangle perimeter","Rectangle perimeter equals twice the sum of length and width."),
("square area","Square area equals side length squared."),
("square perimeter","Square perimeter equals four times its side length."),
("triangle area","Triangle area equals one half base multiplied by perpendicular height."),
("pythagorean theorem","For a right triangle, hypotenuse squared equals the sum of the other two squared sides."),
]),
("TRIG","trigonometry",[
("sine ratio","In a right triangle, sine is opposite divided by hypotenuse."),
("cosine ratio","In a right triangle, cosine is adjacent divided by hypotenuse."),
("tangent ratio","In a right triangle, tangent is opposite divided by adjacent."),
("pythagorean identity","sin²(x)+cos²(x)=1."),
("tan identity","tan(x)=sin(x)/cos(x) when cosine is nonzero."),
("degrees radians","Convert degrees to radians by multiplying by π/180."),
("radians degrees","Convert radians to degrees by multiplying by 180/π."),
("sine zero","sin(0)=0."),
("cosine zero","cos(0)=1."),
("tangent zero","tan(0)=0."),
]),
("STAT","statistics",[
("arithmetic mean","The arithmetic mean is the sum of observations divided by their count."),
("median odd","For an odd number of sorted observations, the median is the middle value."),
("median even","For an even number of sorted observations, the median is the mean of the two middle values."),
("mode","The mode is the most frequently occurring observation."),
("range","The range is maximum minus minimum."),
("population variance","Population variance is the mean squared deviation from the population mean."),
("standard deviation","Standard deviation is the square root of variance."),
("probability bounds","A probability lies between zero and one inclusive."),
("complement probability","The probability of an event's complement is one minus its probability."),
("independent events","For independent events, the probability of both is the product of their probabilities."),
]),
("NUM","number theory",[
("even integer","An integer divisible by two is even."),
("odd integer","An integer not divisible by two is odd."),
("prime number","A prime integer greater than one has exactly two positive divisors."),
("composite number","A composite positive integer has more than two positive divisors."),
("gcd","The greatest common divisor is the largest positive integer dividing each input."),
("lcm","The least common multiple is the smallest positive common multiple."),
("divisibility 2","An integer is divisible by two when its last digit is even."),
("divisibility 3","An integer is divisible by three when its digit sum is divisible by three."),
("divisibility 5","An integer is divisible by five when its last digit is zero or five."),
("zero integer","Zero is an integer and is neither positive nor negative."),
]),
("MATRIX","linear algebra",[
("matrix addition","Matrices can be added only when they have equal dimensions."),
("matrix subtraction","Matrices can be subtracted only when they have equal dimensions."),
("matrix multiplication","Matrix multiplication requires the first column count to equal the second row count."),
("identity matrix","Multiplication by an identity matrix leaves a compatible matrix unchanged."),
("zero matrix","Adding a zero matrix leaves a compatible matrix unchanged."),
("determinant 2x2","For [[a,b],[c,d]], determinant is ad−bc."),
("singular matrix","A square matrix with zero determinant is singular."),
("inverse matrix","A square matrix is invertible only when its determinant is nonzero."),
("transpose","A matrix transpose swaps rows and columns."),
("linear system","A linear system can be represented as A·x=b."),
]),
("SEQUENCE","sequences",[
("arithmetic sequence","An arithmetic sequence has a constant difference between consecutive terms."),
("arithmetic nth","The nth arithmetic term is a₁+(n−1)d."),
("arithmetic sum","The sum of n arithmetic terms is n/2 times the sum of first and last terms."),
("geometric sequence","A geometric sequence has a constant ratio between consecutive nonzero terms."),
("geometric nth","The nth geometric term is a₁rⁿ⁻¹."),
("geometric finite sum","A finite geometric sum for r≠1 is a₁(1−rⁿ)/(1−r)."),
("geometric infinite","An infinite geometric series converges when |r|<1."),
("factorial","The factorial n! is the product of positive integers from one through n."),
("permutation","The number of ordered selections of r from n distinct objects is n!/(n−r)!"),
("combination","The number of unordered selections is n!/(r!(n−r)!)."),
]),
("FUNCTION","functions",[
("domain","The domain is the set of allowed input values of a function."),
("range","The range is the set of output values produced by a function."),
("composition","Function composition applies the inner function before the outer function."),
("even function","A function is even when f(−x)=f(x) on a symmetric domain."),
("odd function","A function is odd when f(−x)=−f(x) on a symmetric domain."),
("inverse function","An inverse reverses a one-to-one function's input-output mapping."),
("continuous sum","The sum of continuous functions is continuous on their common domain."),
("continuous product","The product of continuous functions is continuous on their common domain."),
("vertical asymptote","A vertical asymptote may occur where a function grows without bound near a point."),
("horizontal asymptote","A finite limit as x tends to positive or negative infinity gives a horizontal asymptote."),
]),
]
_rules=[Rule(*x) for x in _BASE]
for prefix,topic,items in _GROUPS:
    for i,(condition,conclusion) in enumerate(items[:{"ALG":15,"CAL":15,"LOG":7,"GEO":7,"TRIG":7,"STAT":7,"NUM":7,"MATRIX":7,"SEQUENCE":7,"FUNCTION":8}[prefix]],1):
        rid=f"{prefix}-EXT-{i:02d}"
        kws=tuple(dict.fromkeys((condition.lower(), condition.lower().split()[0])))
        _rules.append(Rule(rid,topic,kws,f"IF {condition}, THEN {conclusion}"))
# 13 original operational rules + 87 domain rules = 100.
if len(_rules)!=100:
    raise RuntimeError(f"Expected 100 rules, got {len(_rules)}")
RULES=tuple(_rules)
def get_rules():
    return RULES
