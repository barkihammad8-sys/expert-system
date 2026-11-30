"""Natural-language parser for the question patterns supported by the project."""

import re
from typing import Any, Dict


def _number(text: str) -> float:
    return float(text)


def parse_question(question: str) -> Dict[str, Any]:
    """Convert a supported question into a structured operation."""
    text = question.strip().lower().replace("−", "-").replace("^", "**")
    text = re.sub(r"^(?:please\s+)?(?:what\s+(?:is|are)|calculate|find|determine)\s+", "", text)
    if not text:
        raise ValueError("Please enter a mathematics question.")

    # Limits: limit of sin(x)/x as x approaches 0.
    match = re.search(
        r"(?:find\s+)?limit\s+(?:of\s+)?(.+?)\s+as\s+([a-z])\s+(?:approaches|->|tends\s+to)\s+(-?\d+(?:\.\d+)?)",
        text,
    )
    if match:
        return {"operation": "limit", "expression": match.group(1).strip(),
                "variable": match.group(2), "point": match.group(3)}

    # Logarithms. Bare log means base 10; ln means natural logarithm.
    match = re.search(r"(?:log|logarithm)\s+base\s+([0-9.]+)\s+of\s+(.+)", text)
    if match:
        return {"operation": "log", "expression": match.group(2).strip(), "base": match.group(1)}
    match = re.search(r"(?:ln|natural\s+log(?:arithm)?)\s*(?:of\s*)?\(?(.+?)\)?$", text)
    if match:
        return {"operation": "log", "expression": match.group(1).strip(), "base": "e"}
    match = re.search(r"\b(?:log|logarithm)\s*(?:of\s*)?\(?(.+?)\)?$", text)
    if match:
        return {"operation": "log", "expression": match.group(1).strip(), "base": "10"}

    # Algebraic expansion and factorisation.
    match = re.search(r"(?:expand|expansion\s+of)\s+(.+)", text)
    if match:
        return {"operation": "expand", "expression": match.group(1).strip()}
    match = re.search(r"(?:factor|factorise|factorize|factorisation\s+of|factorization\s+of)\s+(.+)", text)
    if match:
        return {"operation": "factor", "expression": match.group(1).strip()}

    # Symbolic differentiation and integration.
    match = re.search(r"(?:differentiate|(?:the\s+)?derivative\s+of)\s+(.+)", text)
    if match:
        return {"operation": "differentiate", "expression": match.group(1).strip(), "variable": "x"}
    match = re.search(r"(?:integrate|(?:the\s+)?integral\s+of|antiderivative\s+of)\s+(.+)", text)
    if match:
        return {"operation": "integrate", "expression": match.group(1).strip(), "variable": "x"}

    # Trigonometry, with angles interpreted in degrees.
    match = re.search(r"\b(sin|sine|cos|cosine|tan|tangent)\s*(?:of\s*)?(-?\d+(?:\.\d+)?)", text)
    if match:
        name = match.group(1)
        operation = {"sine": "sin", "cosine": "cos", "tangent": "tan"}.get(name, name)
        return {"operation": "trig", "function": operation, "angle": _number(match.group(2))}

    # Circle measurements.
    radius = re.search(r"radius\s*(?:=|of)?\s*(-?\d+(?:\.\d+)?)", text)
    if radius and "circle" in text:
        operation = "circumference" if "circumference" in text or "perimeter" in text else "circle_area"
        return {"operation": operation, "radius": _number(radius.group(1))}

    # Rectangle measurements.
    if "rectangle" in text:
        length = re.search(r"length\s*(?:=|of)?\s*(-?\d+(?:\.\d+)?)", text)
        width = re.search(r"width\s*(?:=|of)?\s*(-?\d+(?:\.\d+)?)", text)
        if length and width:
            operation = "rectangle_perimeter" if "perimeter" in text else "rectangle_area"
            return {"operation": operation, "length": _number(length.group(1)), "width": _number(width.group(1))}

    # Triangle area.
    if "triangle" in text:
        base = re.search(r"base\s*(?:=|of)?\s*(-?\d+(?:\.\d+)?)", text)
        height = re.search(r"height\s*(?:=|of)?\s*(-?\d+(?:\.\d+)?)", text)
        if base and height:
            return {"operation": "triangle_area", "base": _number(base.group(1)), "height": _number(height.group(1))}

    # Natural-language requests for roots/solutions; a bare expression means equal to zero.
    roots = re.search(r"(?:the\s+)?(?:roots|solutions)\s+(?:of|for)\s+(.+)", text)
    if roots:
        target = roots.group(1).strip()
        equation_match = re.search(r"(.+?)\s*=\s*(.+)", target)
        if equation_match:
            return {"operation": "solve_equation", "left": equation_match.group(1).strip(), "right": equation_match.group(2).strip()}
        return {"operation": "solve_equation", "left": target, "right": "0"}

    # Equations.
    equation = re.search(r"(?:solve\s+)?(.+?)\s*=\s*(.+)", text)
    if equation:
        return {"operation": "solve_equation", "left": equation.group(1).strip(), "right": equation.group(2).strip()}

    expression = re.search(r"(?:simplify|simplification\s+of)\s+(.+)", text)
    if expression:
        return {"operation": "simplify", "expression": expression.group(1).strip()}

    # A bare polynomial in x is treated as an equation equal to zero.
    if "x" in text and re.fullmatch(r"[0-9a-z_+*/().,\s-]+", text):
        return {"operation": "solve_equation", "left": text, "right": "0"}

    raise ValueError(
        "I could not understand that question. Try 'log base 10 of 100', "
        "'differentiate x^3', 'limit of sin(x)/x as x approaches 0', "
        "'expand (x+2)^2', or 'factor x^2-4'."
    )
