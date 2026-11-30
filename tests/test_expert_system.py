"""Regression tests for the calculus-only expert system."""
import unittest
from math_expert_system.core import CalculusExpertSystem
from math_expert_system.nlp import parse_question
from math_expert_system.knowledge_base import get_rules
from math_expert_system.assertions import get_assertions

class CalculusTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.system=CalculusExpertSystem()
    def ask(self,q):
        r=self.system.ask(q); self.assertTrue(r["success"],r); return r
    def test_calculus_only_knowledge_base(self):
        self.assertEqual(len(get_rules()), 100); self.assertEqual(len(get_assertions()), 300); self.assertEqual(len({a.statement for a in get_assertions()}), 300); self.assertEqual(len({r.rule_id for r in get_rules()}), 100); self.assertEqual(len({a.assertion_id for a in get_assertions()}), 300); self.assertTrue(all("cal" in r.rule_id.lower() for r in get_rules()))
        self.assertTrue(all(a.domain in {"Limits","Differentiation","Integration","Applications","Multivariable calculus","Series","Differential Equations","Numerical Calculus","Parametric Calculus","Verification and Domains"} for a in get_assertions()))
    def test_power_derivative(self): self.assertEqual(self.ask("differentiate x^3 + 2*x")["answer"],"3*x**2 + 2")
    def test_product_chain_derivative(self):
        r=self.ask("differentiate x^2 sin(x)")
        self.assertEqual(r["answer"],"x**2*cos(x) + 2*x*sin(x)")
        self.assertTrue(r["verification"]["verified"])
    def test_higher_derivative(self): self.assertEqual(self.ask("differentiate x^4 with respect to x order 2")["answer"],"12*x**2")
    def test_indefinite_integral(self): self.assertEqual(self.ask("integrate 3*x^2")["answer"],"x**3 + C")
    def test_log_integral(self): self.assertEqual(self.ask("integrate 1/x")["answer"],"log(x) + C")
    def test_definite_integral(self): self.assertEqual(self.ask("integrate x^2 from 0 to 3")["answer"],"9")
    def test_limit(self): self.assertEqual(self.ask("limit of sin(x)/x as x approaches 0")["answer"],"1")
    def test_limit_infinity(self): self.assertEqual(self.ask("limit of 1/x as x approaches infinity")["answer"],"0")
    def test_partial_derivative(self): self.assertEqual(self.ask("partial derivative of x^2*y + sin(y) with respect to x")["answer"],"2*x*y")
    def test_taylor_series(self): self.assertIn("x**2/2",self.ask("Taylor series of e^x about x = 0 to order 4")["answer"])
    def test_stationary_points(self): self.assertIn("local minimum",self.ask("stationary points of x^3-3*x")["answer"])
    def test_ode(self): self.assertIn("Eq(y(x)",self.ask("differential equation Eq(Derivative(y(x),x), y(x))")["answer"])
    def test_equation_solving_for_calculus(self): self.assertIn("x = 2",self.ask("solve x^2 = 4")["answer"])
    def test_natural_language_prefixes(self):
        self.assertEqual(self.ask("what is the derivative of x^3")[ "answer"], "3*x**2")
        self.assertEqual(self.ask("please integrate x^2 step by step")["answer"], "x**3/3 + C")
    def test_inference_consults_knowledge_base(self):
        r=self.ask("differentiate x^2 sin(x)")
        self.assertEqual(r["matched_rule"]["keywords"], ["product rule"])
        self.assertTrue(r["matched_assertions"])
        self.assertTrue(any("CAL-A" in item for item in r["reasoning_trace"]))
    def test_unknown_non_calculus_rejected(self):
        r=self.system.ask("area of circle radius 4"); self.assertFalse(r["success"])
    def test_expression_parser_rejects_code(self):
        with self.assertRaises(ValueError):
            from math_expert_system.solvers import parse_expression
            parse_expression("__import__('os').system('echo unsafe')")
    def test_teacher_trace_and_assertions(self):
        r=self.ask("differentiate x^2")
        self.assertTrue(r["assertions"]); self.assertTrue(r["matched_rule"]); self.assertTrue(r["matched_assertions"]); self.assertTrue(r["steps"])

if __name__=="__main__": unittest.main()
