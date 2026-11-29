"""Application coordinator for the Mathematics Expert System."""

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
