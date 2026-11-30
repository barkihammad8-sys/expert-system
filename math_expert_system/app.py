"""Streamlit interface for the Calculus Expert System."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path: sys.path.insert(0,str(ROOT))
import streamlit as st
from math_expert_system.core import CalculusExpertSystem
from math_expert_system.knowledge_base import get_rules
from math_expert_system.assertions import get_assertions

st.set_page_config(page_title="Calculus Expert System",page_icon="∫",layout="wide")
st.title("∫ Calculus Expert System")
st.write("A calculus-focused, rule-based problem solver with symbolic computation and teacher-style working.")
st.caption("Enter a calculus problem in ordinary mathematical language. Inspect extracted assertions, fired IF–THEN rules, and the complete knowledge base.")
rules_count = len(get_rules())
facts_count = len(get_assertions())
m1, m2, m3 = st.columns(3)
m1.metric("Production rules", rules_count, "Minimum required: 100")
m2.metric("Assertions / facts", facts_count, "Minimum required: 300")
m3.metric("Inference engine", "Active", "Rule-based reasoning")
if rules_count >= 100 and facts_count >= 300:
    st.success("Knowledge-base minimums satisfied: at least 100 rules and 300 assertions.")
else:
    st.error("The knowledge base does not yet meet the assignment minimum.")
if "system" not in st.session_state: st.session_state.system=CalculusExpertSystem()
if "response" not in st.session_state: st.session_state.response=None
if "question" not in st.session_state: st.session_state.question=""
EXAMPLES=[
"differentiate x^2 sin(x)",
"what is the derivative of x^3 ln(x)",
"differentiate (3*x^2+1)^5 with respect to x",
"differentiate x^4 with respect to x order 2",
"differentiate (x^2+1)^5 with respect to x",
"integrate x*e^x",
"integrate x*cos(x)",
"integrate (2*x)/(x^2+1)",
"integrate 1/x",
"integrate x^2 from 0 to 3",
"limit of sin(x)/x as x approaches 0",
"limit of (sqrt(x+1)-1)/x as x approaches 0",
"limit of (x^2-1)/(x-1) as x approaches 1",
"partial derivative of x^2*y + sin(y) with respect to x",
"Taylor series of e^x about x = 0 to order 6",
"stationary points of x^3-3*x",
"Taylor series of ln(1+x) about x = 0 to order 5",
]
with st.sidebar:
    st.header("Calculus question")
    q=st.text_area("Enter your question",value=st.session_state.question,height=130,placeholder="e.g. Differentiate x^2 sin(x)")
    if st.button("Solve calculus question",type="primary",use_container_width=True):
        st.session_state.question=q.strip()
        st.session_state.response=st.session_state.system.ask(q.strip()) if q.strip() else None
    st.divider(); st.subheader("Try an example")
    for i,ex in enumerate(EXAMPLES):
        if st.button(ex,key=f"ex{i}",use_container_width=True):
            st.session_state.question=ex; st.session_state.response=st.session_state.system.ask(ex); st.rerun()
tabs=st.tabs(["Solution","Assertions & Fired Rules","Calculus Knowledge Base"])
response=st.session_state.response
with tabs[0]:
    if response is None: st.info("Enter a calculus problem in the sidebar or choose an example.")
    elif not response["success"]: st.error(response["error"])
    else:
        st.success("Calculus solution generated")
        st.markdown("**Question**"); st.write(response["question"])
        st.markdown("**Recognised topic**"); st.write(response["topic"])
        st.markdown("**Final answer**")
        if response.get("latex_answer"): st.latex(response["latex_answer"])
        st.code(response["answer"])
        st.markdown("**Step-by-step working**")
        for step in response.get("steps",[]): st.write(step)
        st.markdown("**Verification**")
        status=response["verification"]["verified"]
        if status is True: st.success("Symbolic check passed")
        elif status is False: st.error("Symbolic check failed")
        else: st.info("Not independently verified")
        st.caption(response["verification"]["details"])
with tabs[1]:
    if response is None: st.info("Submit a problem to see its extracted facts and selected rule.")
    else:
        st.subheader("Assertions extracted from this question")
        st.table(response.get("assertions",[]))
        rule=response.get("matched_rule")
        st.subheader("Assertion facts consulted by inference engine")
        st.dataframe(response.get("matched_assertions", []), use_container_width=True, hide_index=True)
        st.subheader("Rule fired by inference engine")
        if rule:
            st.write("Rule ID:",rule["rule_id"]); st.write("Topic:",rule["topic"])
            st.write("IF keywords:",", ".join(rule["keywords"])); st.write("THEN:",rule["description"])
        else: st.warning("No named rule matched. Parser recognition was used.")
        st.subheader("Complete reasoning trace")
        for item in response.get("reasoning_trace",[]): st.write("• "+item)
with tabs[2]:
    rules=get_rules(); facts=get_assertions()
    st.subheader("IF–THEN production rules")
    st.dataframe([{"Rule ID":r.rule_id,"Topic":r.topic,"IF":", ".join(r.keywords),"THEN":r.description} for r in rules],use_container_width=True,hide_index=True)
    st.caption(f"Total calculus production rules: {len(rules)} (assignment minimum: 100)")
    st.subheader("Stored calculus assertions / facts")
    st.dataframe([{"ID":a.assertion_id,"Domain":a.domain,"Fact":a.statement} for a in facts],use_container_width=True,hide_index=True,height=420)
    st.caption(f"Total calculus assertions / facts: {len(facts)} (assignment minimum: 300)")
