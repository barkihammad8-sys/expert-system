"""Natural-language parser focused exclusively on calculus questions."""
import re

def parse_question(question):
    text=question.strip().lower().replace("−","-").replace("²","^2").replace("³","^3")
    text=re.sub(r"^(?:please |can you |could you |find |calculate |determine |evaluate |what is )+","",text).strip()
    text=re.sub(r"^(?:the |a )+","",text).strip()
    text=re.sub(r"\s+(?:step by step|with full working|show working)$","",text)
    text=re.sub(r"\s+using (?:the )?(?:power|product|quotient|chain|sum) rule$","",text)
    if not text: raise ValueError("Enter a calculus question.")
    # ODE notation is parsed through an explicit SymPy Eq expression.
    m=re.search(r"(?:solve )?(?:the )?(?:differential equation|ode)\s+(.+)",text)
    if m: return {"operation":"ode","expression":m.group(1).strip()}
    m=re.search(r"(?:partial derivative|differentiate partially|partial differentiate)\s+(?:of )?(.+?)\s+(?:with respect to|wrt)\s+([a-z](?:\s*,\s*[a-z])*)$",text)
    if m: return {"operation":"partial","expression":m.group(1).strip(),"variables":[v.strip() for v in m.group(2).split(",")]}
    m=re.search(r"(?:taylor|maclaurin)\s+(?:series|polynomial)\s+(?:of )?(.+?)(?:\s+about\s+([a-z])\s*=\s*([^ ]+))?(?:\s+to\s+order\s+(\d+))?$",text)
    if m: return {"operation":"series","expression":m.group(1).strip(),"variable":m.group(2) or "x","point":m.group(3) or "0","order":int(m.group(4) or 6)}
    m=re.search(r"(?:stationary points|critical points|local maxima and minima|extrema)\s+(?:of )?(.+)",text)
    if m: return {"operation":"extrema","expression":m.group(1).strip(),"variable":"x"}
    # Limits include infinity, finite points, and one-sided directions.
    m=re.search(r"(?:limit|lim)\s*(?:of\s*)?(.+?)\s+as\s+([a-z])\s*(?:approaches|->|tends to)\s*(\+?\-?\s*infinity|infinity|inf|oo|[-+]?\d+(?:\.\d+)?)(?:\s+from\s+(left|right))?$",text)
    if m:
        p=m.group(3).replace(" ","")
        p={"infinity":"oo","inf":"oo","+infinity":"oo","-infinity":"-oo"}.get(p,p)
        return {"operation":"limit","expression":m.group(1).strip(),"variable":m.group(2),"point":p,"direction":"-" if m.group(4)=="left" else "+" if m.group(4)=="right" else "+-"}
    # Definite integral: integrate f from a to b / integral of f from a to b.
    m=re.search(r"(?:integrate|integral\s+of)\s+(.+?)\s+from\s+([^ ]+)\s+to\s+([^ ]+)$",text)
    if m: return {"operation":"integrate","expression":m.group(1).strip(),"variable":"x","lower":m.group(2),"upper":m.group(3)}
    # Derivatives with explicit variable and order.
    m=re.search(r"(?:differentiate|derivative\s+of|find\s+the\s+derivative\s+of)\s+(.+?)(?:\s+with\s+respect\s+to|\s+wrt)\s+([a-z])(?:\s+(?:order|of\s+order)\s+(\d+))?$",text)
    if m: return {"operation":"differentiate","expression":m.group(1).strip(),"variable":m.group(2),"order":int(m.group(3) or 1)}
    m=re.search(r"(?:differentiate|derivative\s+of|find\s+the\s+derivative\s+of)\s+(.+)",text)
    if m: return {"operation":"differentiate","expression":m.group(1).strip(),"variable":"x","order":1}
    m=re.search(r"(?:integrate|integral\s+of|antiderivative\s+of)\s+(.+)",text)
    if m: return {"operation":"integrate","expression":m.group(1).strip(),"variable":"x"}
    m=re.search(r"(?:solve|find\s+the\s+roots\s+of)\s+(.+?)\s*=\s*(.+)",text)
    if m: return {"operation":"solve_equation","left":m.group(1).strip(),"right":m.group(2).strip(),"variable":"x"}
    m=re.search(r"(?:simplify|expand|factor)\s+(.+)",text)
    if m:
        op=text.split()[0]
        return {"operation":op,"expression":m.group(1).strip()}
    raise ValueError("I could not identify this as a supported calculus question. Try: differentiate x^2 sin(x), integrate x*e^x, limit of sin(x)/x as x approaches 0, partial derivative of x^2*y with respect to x, or Taylor series of e^x.")
