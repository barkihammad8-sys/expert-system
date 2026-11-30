"""Command-line interface for the Calculus Expert System."""
from .core import CalculusExpertSystem
EXAMPLES=[
"differentiate x^2 sin(x)","differentiate (x^2+1)^5 with respect to x",
"integrate x*e^x","integrate 1/x","integrate x^2 from 0 to 3",
"limit of sin(x)/x as x approaches 0","limit of (x^2-1)/(x-1) as x approaches 1",
"partial derivative of x^2*y + sin(y) with respect to x",
"Taylor series of e^x about x = 0 to order 6","stationary points of x^3-3*x"]
def main():
    system=CalculusExpertSystem()
    print("CALCULUS EXPERT SYSTEM — type 'quit' to exit")
    for item in EXAMPLES: print(" •",item)
    while True:
        try: q=input("\nYou: ").strip()
        except (EOFError,KeyboardInterrupt): break
        if q.lower() in {"quit","exit"}: break
        r=system.ask(q)
        if not r["success"]: print("Error:",r["error"]); continue
        print("\nAnswer:",r["answer"])
        for step in r.get("steps",[]): print(step)
        print("Verification:",r["verification"]["details"])
if __name__=="__main__": main()
