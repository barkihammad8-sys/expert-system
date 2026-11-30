# Calculus Expert System — Project Report

## 1. Abstract
The Calculus Expert System is an educational prototype that accepts supported calculus questions in natural language, identifies the topic, selects an IF–THEN production rule, consults a domain-specific assertion base, computes a symbolic result with SymPy, and presents the answer with working and verification information.

## 2. Problem statement
Students may know calculus formulas but need help selecting the correct method and following the solution steps. This prototype demonstrates how an expert system can represent calculus knowledge and use an inference engine to guide symbolic problem solving.

## 3. Objectives
- Build a knowledge base with at least 100 production rules and 300 assertions.
- Use an inference engine to select relevant rules and consult relevant facts.
- Provide a natural-language interface for supported calculus questions.
- Generate symbolic answers, working steps, and verification where practical.
- Display the knowledge base and reasoning trace for teacher inspection.

## 4. Scope
The prototype focuses on calculus. Its solver supports common and several advanced forms of differentiation, integration, limits, partial differentiation, Taylor/Maclaurin series, stationary-point analysis, symbolic equation solving, and supported ordinary differential equations. The knowledge base additionally organizes concepts in numerical calculus, parametric calculus, and verification/domain reasoning. Not every concept in those domains has a dedicated solver operation.

## 5. System architecture
1. Natural-language parser: normalizes the user's wording and extracts an operation and parameters such as expression, variable, order, point, and integration bounds.
2. Knowledge base: stores 100 unique IF–THEN production rules across ten calculus domains.
3. Assertion base: stores 300 distinct mathematical facts, with 30 facts in each of ten domains.
4. Inference engine: identifies the topic, selects a topic-specific production rule, retrieves facts from the matching domain, and records a reasoning trace.
5. Symbolic solver: uses SymPy to manipulate expressions and compute calculus results.
6. Core controller: connects parsing, inference, solving, and verification.
7. User interface: Streamlit tabs display the solution, extracted assertions and fired rule, and the complete knowledge base.

## 6. Knowledge-base domains
- Limits
- Differentiation
- Integration
- Applications of derivatives
- Multivariable calculus
- Taylor and power series
- Differential equations
- Numerical calculus
- Parametric calculus
- Verification and mathematical domains

## 7. Example production rule
IF a differentiation question contains a product of variable-dependent functions, THEN select the product-rule method and use (uv)' = u'v + uv'.

## 8. Example assertion
CAL-A001 is a stored mathematical fact in the limits domain. The interface displays the complete assertion wording and identifier; the inference engine retrieves facts from the domain associated with the current question.

## 9. Inference process
1. Receive and normalize the question.
2. Identify the calculus topic.
3. Search the rules for the matching domain and select a relevant IF–THEN rule.
4. Retrieve stored assertions from that domain.
5. Parse the mathematical expression and execute the selected operation.
6. Return the exact symbolic result and solution steps.
7. Verify the result independently where an appropriate symbolic check is implemented.

## 10. Example questions
- Differentiate x^2 sin(x).
- Differentiate (x^2+1)^5 with respect to x.
- Integrate x*e^x.
- Integrate x^2 from 0 to 3.
- Find the limit of sin(x)/x as x approaches 0.
- Find the partial derivative of x^2*y + sin(y) with respect to x.
- Find the Taylor series of e^x around zero.
- Find stationary points of x^3-3*x.

## 11. Testing
Automated regression tests cover knowledge-base counts and uniqueness, polynomial and product differentiation, higher derivatives, indefinite and definite integration, logarithmic integration, finite and infinite limits, partial derivatives, Taylor series, stationary points, supported ODE solving, equation solving, rejection of non-calculus input, expression-parser safety, and the teacher-facing reasoning trace. GitHub Actions runs these tests on pushes and pull requests.

## 12. Limitations
- The natural-language parser recognizes defined wording patterns; it is not a general conversational AI.
- Some advanced problems may not have a closed-form symbolic solution.
- Not every topic represented in the rule and assertion bases has a dedicated solver function.
- Some operations have general explanatory steps rather than a fully expanded textbook derivation.
- Verification is implemented only where the system has an independent symbolic check.
- The prototype is an educational aid; students should check important results and mathematical domain conditions.

## 13. Conclusion
The prototype demonstrates the main expert-system components required for a calculus-focused assignment: a rule base, an assertion base, an inference engine, a natural-language interface, and a symbolic calculation backend. The teacher-facing interface exposes the knowledge and reasoning used for each supported problem.