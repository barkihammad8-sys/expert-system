# Calculus Expert System

A calculus-only, rule-based educational expert system. It combines a natural-language question parser, a calculus production-rule knowledge base, an inference engine, symbolic computation with SymPy, step-by-step working, and transparent verification.

## Calculus coverage

- Limits: finite, infinite and one-sided limits (supported input patterns).
- Differentiation: power, sum, product, quotient, chain, trigonometric, exponential, logarithmic and higher derivatives.
- Integration: indefinite and definite integrals; SymPy may solve by substitution, parts, trigonometric identities or other symbolic methods.
- Applications: stationary points and second-derivative classification.
- Multivariable calculus: sequential partial derivatives.
- Taylor and Maclaurin series.
- Supported symbolic equation solving as a helper for calculus.
- Basic ordinary differential equations when entered in supported symbolic form (see limitations below).

The solver uses symbolic algebra rather than memorised example answers. It aims to handle a broad range of expressions, but no computer algebra system can guarantee a closed-form solution for every advanced problem. Unsupported or unevaluated results are reported rather than fabricated.

## Teacher view

The Streamlit interface displays the recognised topic, original question, extracted assertions, matched IF–THEN production rule, complete calculus knowledge base, step-by-step working, and verification status.

## Run locally

Python 3.10+ is recommended.

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run math_expert_system/app.py
```

For the terminal version:

```bash
python -m math_expert_system.cli
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Example questions

```text
differentiate x^2 sin(x)
differentiate (x^2+1)^5 with respect to x
integrate x*e^x
integrate 1/x
integrate x^2 from 0 to 3
limit of sin(x)/x as x approaches 0
limit of (x^2-1)/(x-1) as x approaches 1
partial derivative of x^2*y + sin(y) with respect to x
Taylor series of e^x about x = 0 to order 6
stationary points of x^3-3*x
```

Use `^` or `**` for powers and explicit function names such as `sin(x)`, `cos(x)`, `exp(x)`, and `log(x)`. The parser supports specific natural-language patterns; it is not a general conversational AI and does not yet understand every textbook notation.

## Reasoning pipeline

1. Parse the question into an operation and mathematical parameters.
2. Extract assertions (expression, variable, bounds, point, order).
3. Match the question to a calculus IF–THEN rule.
4. Execute symbolic calculus with SymPy.
5. Present working steps and the final exact result.
6. Independently verify derivatives and antiderivatives where possible.

This is an educational solver. Check important work independently, especially advanced integrals, differential equations, and problems involving domain restrictions.

## Assignment knowledge-base requirements

The calculus knowledge base contains **100 unique IF-THEN production rules** and **300 distinct mathematical assertions**, balanced as 30 assertions in each of ten calculus domains: limits, differentiation, integration, applications, multivariable calculus, series, differential equations, numerical calculus, parametric calculus, and verification/domains. Rule and assertion IDs are unique and the dashboard displays the complete knowledge base and live totals.

The inference engine selects a topic-specific IF–THEN rule, consults stored assertion facts from the matching domain, and records both in its reasoning trace. The natural-language parser accepts a useful set of question patterns; it is not an unrestricted conversational language model. The symbolic engine covers common and several advanced forms of differentiation, integration, limits, partial derivatives, Taylor/Maclaurin series, stationary points, and supported ODEs. It cannot guarantee a closed-form answer for every problem in all calculus textbooks.
