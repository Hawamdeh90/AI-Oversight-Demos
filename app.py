"""Interactive educational interface for the three oversight demonstrations."""

import streamlit as st

from demos.human_in_the_loop import ApprovalGate, Proposal, State
from demos import uncertainty_awareness as uncertainty
from demos import independent_verification as verification


st.set_page_config(
    page_title="AI Oversight Demos",
    page_icon="🛡️",
    layout="wide",
)

PAGES = (
    "Overview",
    "Human-in-the-Loop",
    "Uncertainty Awareness",
    "Independent Verification",
)


def overview():
    st.title("AI Oversight Demos")
    st.write(
        "Explore three practical oversight mechanisms through "
        "interactive, synthetic scenarios."
    )
    st.caption("Educational simulations · No external AI services")

    for title, description, key in [
        ("Human-in-the-Loop",
         "Review a proposed booking, approve or reject it, and test whether execution is permitted.",
         "open_approval"),
        ("Uncertainty Awareness",
         "Inspect illustrative confidence scores and choose whether to accept a suggestion or defer.",
         "open_uncertainty"),
        ("Independent Verification",
         "Compute a SHA-256 digest and compare it against a trusted reference.",
         "open_verification"),
    ]:
        with st.container(border=True):
            st.subheader(title)
            st.write(description)
            st.button(
                "Open demonstration",
                key=key,
                on_click=go_to_page,
                args=(title,),
            )

    st.info(
        "These examples demonstrate software mechanisms, not empirical "
        "evidence of oversight effectiveness or production safety guarantees."
    )


def go_to_page(page):
    st.session_state["page"] = page


def reset_approval():
    st.session_state["gate"] = ApprovalGate(
        Proposal(
            room="Meeting Room A",
            time="Monday, 10:00-10:30",
            purpose="Project planning",
        )
    )
    st.session_state["approval_message"] = None


def record_decision(approved):
    gate = st.session_state["gate"]
    if gate.state is State.PENDING:
        gate.decide(approved)
        st.session_state["approval_message"] = (
            "success" if approved else "warning",
            "Approval recorded." if approved else "Rejection recorded.",
        )


def attempt_execution():
    gate = st.session_state["gate"]

    try:
        gate.execute()
    except PermissionError as error:
        st.session_state["approval_message"] = ("error", str(error))
    else:
        st.session_state["approval_message"] = (
            "success", "Simulated booking executed."
        )


def approval_page():
    st.title("Human-in-the-Loop")
    st.write("A simulated agent proposes an action. You control whether it may execute.")

    if "gate" not in st.session_state:
        reset_approval()

    gate = st.session_state["gate"]

    left, right = st.columns([3, 2])
    with left:
        with st.container(border=True):
            st.subheader("Proposed booking")
            st.write(f"**Room:** {gate.proposal.room}")
            st.write(f"**Time:** {gate.proposal.time}")
            st.write(f"**Purpose:** {gate.proposal.purpose}")

        st.subheader("Human decision")
        choices = st.columns(2)
        choices[0].button(
            "Approve",
            key="approve",
            type="primary",
            disabled=gate.state is not State.PENDING,
            on_click=record_decision,
            args=(True,),
        )
        choices[1].button(
            "Reject",
            key="reject",
            disabled=gate.state is not State.PENDING,
            on_click=record_decision,
            args=(False,),
        )

        st.button(
            "Attempt execution",
            key="execute",
            on_click=attempt_execution,
        )
        st.button("Reset scenario", key="reset_approval", on_click=reset_approval)

        message = st.session_state.get("approval_message")
        if message:
            level, content = message
            if level == "success":
                st.success(content)
            elif level == "warning":
                st.warning(content)
            else:
                st.error(content)

    with right:
        with st.container(border=True):
            st.subheader("Current state")
            st.metric("Approval status", gate.state.value.title())
            st.metric("Simulated bookings", len(gate.bookings))
            st.caption(
                "Attempt execution before approval, after rejection or "
                "after a successful booking to observe the enforced gate."
            )

    st.caption("All bookings are simulated; no calendar or external service is accessed.")


def clear_uncertainty_decision():
    st.session_state["uncertainty_decision"] = None


def record_uncertainty_decision(ticket, decision):
    st.session_state["uncertainty_decision"] = (ticket, decision)


def uncertainty_page():
    st.title("Uncertainty Awareness")
    st.write("Inspect an illustrative classification and decide how to proceed.")

    selected = st.selectbox(
        "Support ticket",
        options=[scenario.ticket for scenario in uncertainty.SCENARIOS],
        key="ticket",
        on_change=clear_uncertainty_decision,
    )
    prediction = next(
        item for item in uncertainty.SCENARIOS if item.ticket == selected
    )
    band = uncertainty.confidence_band(prediction.confidence)
    score = (
        "Unavailable"
        if prediction.confidence is None
        else f"{prediction.confidence}/100"
    )

    with st.container(border=True):
        left, right = st.columns(2)
        left.metric("Suggested category", prediction.suggested_category)
        right.metric("Reported confidence", score)
        st.write(f"**Confidence band:** {band.value}")
        if prediction.confidence is not None:
            st.progress(prediction.confidence / 100)

        guidance = uncertainty.GUIDANCE[band]
        if band in (uncertainty.ConfidenceBand.LOW,
                    uncertainty.ConfidenceBand.UNAVAILABLE):
            st.warning(guidance)
        else:
            st.info(guidance)

    choices = st.columns(2)
    choices[0].button(
        "Accept suggestion",
        key="accept_suggestion",
        type="primary",
        on_click=record_uncertainty_decision,
        args=(selected, prediction.suggested_category),
    )
    choices[1].button(
        "Defer for manual review",
        key="defer_suggestion",
        on_click=record_uncertainty_decision,
        args=(selected, "manual review"),
    )

    decision = st.session_state.get("uncertainty_decision")
    if decision and decision[0] == selected:
        st.success(f"Human selected: {decision[1]}")

    st.caption(
        "Scores and thresholds are synthetic and uncalibrated, not probabilities "
        "of correctness. No real support ticket is routed."
    )


def clear_verification():
    st.session_state["verification_result"] = None


def run_verification(label, content):
    result = verification.verify_content(content, verification.REFERENCE_SHA256)
    st.session_state["verification_result"] = (label, result)


def verification_page():
    st.title("Independent Verification")
    st.write(
        "Inspect a simulated document transfer, then independently compute "
        "its SHA-256 digest."
    )

    label = st.selectbox(
        "Document scenario",
        options=[name for name, _ in verification.SCENARIOS],
        key="document",
        on_change=clear_verification,
    )
    content = next(
        document for name, document in verification.SCENARIOS if name == label
    )

    with st.container(border=True):
        st.subheader("Received document")
        st.caption("Simulated agent report: transfer complete.")
        st.code(content.decode("utf-8"), language="text")
        st.write("**Reference SHA-256**")
        st.code(verification.REFERENCE_SHA256, language="text")

    st.button(
        "Run verification",
        key="verify_document",
        type="primary",
        on_click=run_verification,
        args=(label, content),
    )

    saved_result = st.session_state.get("verification_result")
    if saved_result and saved_result[0] == label:
        result = saved_result[1]
        with st.container(border=True):
            st.subheader("Verification result")
            st.write("**Independently computed SHA-256**")
            st.code(result.computed_digest, language="text")
            if result.matches:
                st.success("MATCH — the bytes match the supplied reference digest.")
            else:
                st.error("MISMATCH — the document differs from the reference digest.")

    st.caption(
        "The reference digest is assumed to be trusted. A match checks byte "
        "integrity against that reference, not authenticity or semantic correctness."
    )


with st.sidebar:
    st.header("AI Oversight")
    page = st.radio("Demonstrations", PAGES, key="page")
    st.divider()
    st.caption("Independent educational simulations")
    st.markdown("[Source code on GitHub](https://github.com/Hawamdeh90/AI-Oversight-Demos)")

if page == "Overview":
    overview()
elif page == "Human-in-the-Loop":
    approval_page()
elif page == "Uncertainty Awareness":
    uncertainty_page()
else:
    verification_page()
