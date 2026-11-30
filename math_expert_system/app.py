"""Streamlit interface for the Mathematics Expert System."""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from math_expert_system.core import MathematicsExpertSystem
from math_expert_system.cli import EXAMPLES
from math_expert_system.knowledge_base import get_rules
from math_expert_system.assertions import get_assertions


st.set_page_config(
    page_title="Mathematics Expert System",
    page_icon="🧮",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🧮 Mathematics Expert System")
st.write(
    "An explainable rule-based system for algebra, calculus, logarithms, "
    "trigonometry, and geometry."
)
st.caption(
    "Teacher view: inspect the assertions extracted from a question, the rule "
    "selected by the inference engine, and the complete knowledge base."
)

if "expert_system" not in st.session_state:
    st.session_state.expert_system = MathematicsExpertSystem()
if "last_response" not in st.session_state:
    st.session_state.last_response = None
if "last_question" not in st.session_state:
    st.session_state.last_question = ""

with st.sidebar:
    st.header("Question")
    question = st.text_area(
        "Enter a mathematics question",
        value=st.session_state.last_question,
        height=110,
        placeholder="e.g. solve x^2 - 5*x + 6 = 0",
    )
    calculate = st.button("Calculate", type="primary", use_container_width=True)
    st.divider()
    st.subheader("Example questions")
    for example in EXAMPLES:
        if st.button(example, key=f"example_{EXAMPLES.index(example)}", use_container_width=True):
            st.session_state.last_question = example
            st.session_state.last_response = st.session_state.expert_system.ask(example)
            st.rerun()

if calculate:
    if not question.strip():
        st.warning("Please enter a mathematics question in the sidebar.")
    else:
        st.session_state.last_question = question.strip()
        st.session_state.last_response = st.session_state.expert_system.ask(question.strip())

response = st.session_state.last_response
tab_answer, tab_reasoning, tab_knowledge = st.tabs(
    ["🧮 Answer", "🔎 Assertions & Rules", "📚 Knowledge Base"]
)

with tab_answer:
    if response is None:
        st.info("Enter a question in the left panel, then select **Calculate**.")
        st.markdown("**Try:**")
        st.code("solve x^2 - 5*x + 6 = 0")
    elif response["success"]:
        st.success("Question solved")
        st.markdown("**Your question**")
        st.write(response["question"])

        parameters = response.get("parsed_parameters", {})
        if response["operation"] == "solve_equation":
            st.markdown("**Equation identified by the parser**")
            st.code(
                f"{parameters.get('left', '')} = {parameters.get('right', '')}",
                language="text",
            )
        elif parameters.get("expression"):
            st.markdown("**Expression identified by the parser**")
            st.code(parameters["expression"])

        st.divider()
        st.subheader("Final answer")
        if response.get("numeric_answer") and response["operation"] == "solve_equation":
            st.markdown("**Numerical answer**")
            st.write(response["numeric_answer"])
            with st.expander("Show exact answer"):
                if response.get("latex_answer"):
                    st.latex(response["latex_answer"])
                st.write(response["answer"])
        else:
            if response.get("latex_answer"):
                st.latex(response["latex_answer"])
            else:
                st.markdown(f"**{response['answer']}**")
            if (
                response.get("numeric_answer")
                and response["numeric_answer"] != response["answer"]
            ):
                st.markdown("**Numerical value**")
                st.write(response["numeric_answer"])

        if response.get("formula"):
            st.caption(f"Formula: {response['formula']}")
        st.write(response.get("explanation", ""))

        verification = response.get("verification", {})
        status = verification.get("verified")
        if status is True:
            st.success("Verification: passed")
        elif status is False:
            st.error("Verification: failed")
        else:
            st.info("Verification: not independently confirmed")
        st.caption(verification.get("details", "No verification details are available."))
    else:
        st.error(response["error"])
        st.info("Check the expression and try one of the examples in the sidebar.")

with tab_reasoning:
    if response is None:
        st.info("After submitting a question, its assertions and fired rule will appear here.")
    else:
        st.subheader("Assertions (facts extracted from the question)")
        assertions = response.get("assertions", [])
        if assertions:
            st.table(assertions)
        else:
            st.info("No assertions were extracted because the question was not understood.")

        st.divider()
        st.subheader("Rule selected by the inference engine")
        rule = response.get("matched_rule")
        if rule:
            st.markdown(f"**Rule ID:** `{rule['rule_id']}`")
            st.markdown(f"**Topic:** {rule['topic']}")
            st.markdown("**IF** the question contains one or more of these keywords:")
            st.code(", ".join(rule["keywords"]))
            st.markdown(f"**THEN:** {rule['description']}")
        else:
            st.warning("No named knowledge-base rule matched this question.")

        st.divider()
        st.subheader("Inference trace")
        for index, step in enumerate(response.get("reasoning_trace", []), start=1):
            st.write(f"{index}. {step}")

with tab_knowledge:
    st.subheader("Knowledge Base — Production Rules")
    st.write(
        "These IF–THEN rules are stored by the expert system. The inference "
        "engine compares the question with their keywords and selects the best match."
    )
    rule_rows = [
        {
            "Rule ID": rule.rule_id,
            "Topic": rule.topic.title(),
            "IF (keywords)": ", ".join(rule.keywords),
            "THEN (conclusion)": rule.description,
        }
        for rule in get_rules()
    ]
    st.dataframe(rule_rows, use_container_width=True, hide_index=True)
    st.caption(f"Total rules in knowledge base: {len(rule_rows)} / 100")
    assertion_rows = [{"Assertion ID": item.assertion_id, "Domain": item.domain, "Statement": item.statement} for item in get_assertions()]
    st.subheader("Knowledge Base — Assertions / Facts")
    st.dataframe(assertion_rows, use_container_width=True, hide_index=True, height=420)
    st.caption(f"Total stored assertions: {len(assertion_rows)} / 300")

    with st.expander("How the expert system works"):
        st.markdown(
            """
            1. **Input:** the user enters a mathematics question.
            2. **Assertions:** the parser extracts facts such as the equation,
               expression, variable, logarithm base, or limit point.
            3. **Inference:** the inference engine matches those facts against
               the knowledge-base rules.
            4. **Execution:** the selected mathematical operation is solved.
            5. **Verification:** the system performs the available result checks
               and reports whether an independent check was completed.
            """
        )
