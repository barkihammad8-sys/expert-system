"Application coordinator for the Mathematics Expert System."

from typing import Any, Dict

from .inference_engine import InferenceEngine
from .nlp import parse_question
from .solvers import (
    differentiate, evaluate_limit, evaluate_log, expand_expression, factor_expression,
    integrate, simplify, solve_equation, solve_geometry, solve_trig,
)
from .verifier import verify_result


def _build_assertions(question: str, parameters: Dict[str, Any], topic: str) -> list:
    """Expose the facts extracted from the user's question for inspection."""
    assertions = [
        {"Assertion": "User question", "Extracted fact": question},
        {"Assertion": "Recognised operation", "Extracted fact": parameters["operation"]},
        {"Assertion": "Recognised topic", "Extracted fact": topic},
    ]

    if parameters["operation"] == "solve_equation":
        assertions.append({
            "Assertion": "Equation identified",
            "Extracted fact": f'{parameters["left"]} = {parameters["right"]}',
        })
        assertions.append({"Assertion": "Unknown", "Extracted fact": "x"})
    elif "expression" in parameters:
        assertions.append({
            "Assertion": "Expression identified",
            "Extracted fact": parameters["expression"],
        })

    labels = {
        "variable": "Variable",
        "point": "Limit point",
        "function": "Trigonometric function",
        "angle": "Angle in degrees",
        "radius": "Radius",
        "length": "Length",
        "width": "Width",
        "height": "Height",
    }
    for key, label in labels.items():
        if key in parameters:
            assertions.append({"Assertion": label, "Extracted fact": str(parameters[key])})
    if "base" in parameters:
        label = "Logarithm base" if parameters["operation"] == "log" else "Base measurement"
        assertions.append({"Assertion": label, "Extracted fact": str(parameters["base"])})

    return assertions


class MathematicsExpertSystem:
    """Coordinates the complete question-to-answer reasoning pipeline."""

    def __init__(self):
        self.inference_engine = InferenceEngine()

    def ask(self, question: str) -> Dict[str, Any]:
        inference = self.inference_engine.infer(question)
        try:
            parameters = parse_question(question)
            operation = parameters["operation"]
            topic = inference.topic or operation

            if operation == "solve_equation":
                result = solve_equation(parameters["left"], parameters["right"])
            elif operation == "differentiate":
                result = differentiate(parameters["expression"], parameters["variable"])
            elif operation == "integrate":
                result = integrate(parameters["expression"], parameters["variable"])
            elif operation == "simplify":
                result = simplify(parameters["expression"])
            elif operation == "log":
                result = evaluate_log(parameters["expression"], parameters["base"])
            elif operation == "expand":
                result = expand_expression(parameters["expression"])
            elif operation == "factor":
                result = factor_expression(parameters["expression"])
            elif operation == "limit":
                result = evaluate_limit(parameters["expression"], parameters["variable"], parameters["point"])
            elif operation in ("circle_area", "circumference", "rectangle_area", "rectangle_perimeter", "triangle_area"):
                result = solve_geometry(operation, parameters)
            elif operation == "trig":
                result = solve_trig(parameters["function"], parameters["angle"])
            else:
                raise ValueError(f"Unsupported operation: {operation}")

            verification = verify_result(operation, result, parameters)
            trace = list(inference.trace)
            if inference.matched_rule is None:
                trace.append("The parser recognised a supported operation, but no named rule matched.")
            trace.append(f"Executed operation: {operation}.")
            trace.append(verification["details"])

            matched_rule = None
            if inference.matched_rule is not None:
                rule = inference.matched_rule
                matched_rule = {
                    "rule_id": rule.rule_id,
                    "topic": rule.topic,
                    "keywords": list(rule.keywords),
                    "description": rule.description,
                }

            return {
                "success": True,
                "question": question,
                "topic": topic,
                "operation": operation,
                "parsed_parameters": parameters,
                "assertions": _build_assertions(question, parameters, topic),
                "matched_rule": matched_rule,
                "answer": result["answer"],
                "latex_answer": result.get("latex_answer"),
                "numeric_answer": result.get("numeric_answer"),
                "explanation": result.get("explanation", ""),
                "formula": result.get("formula"),
                "verification": verification,
                "reasoning_trace": trace,
            }
        except (ValueError, RuntimeError, TypeError, KeyError, ZeroDivisionError) as exc:
            return {
                "success": False,
                "question": question,
                "error": str(exc),
                "matched_rule": None,
                "assertions": [],
                "reasoning_trace": inference.trace,
            }
