"""Headless interface tests for the interactive Streamlit dashboard."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from demos.independent_verification import REFERENCE_SHA256

APP = Path(__file__).resolve().parents[1] / "app.py"


def open_page(page):
    at = AppTest.from_file(str(APP), default_timeout=20).run()
    at.radio(key="page").set_value(page).run()
    assert not at.exception
    return at


def test_overview_navigation():
    at = AppTest.from_file(str(APP), default_timeout=20).run()
    assert not at.exception
    assert at.title[0].value == "AI Oversight Demos"
    at.button(key="open_approval").click().run()
    assert not at.exception
    assert at.title[0].value == "Human-in-the-Loop"


def test_approval_blocks_unapproved_execution():
    at = open_page("Human-in-the-Loop")
    at.button(key="execute").click().run()

    assert not at.exception
    assert at.metric[0].value == "Pending"
    assert at.metric[1].value == "0"
    assert "requires an approved" in at.error[0].value


def test_approval_executes_only_once_and_resets():
    at = open_page("Human-in-the-Loop")
    at.button(key="approve").click().run()
    assert at.metric[0].value == "Approved"
    assert at.metric[1].value == "0"
    assert at.button(key="approve").disabled
    assert at.button(key="reject").disabled

    at.button(key="execute").click().run()
    assert at.metric[0].value == "Executed"
    assert at.metric[1].value == "1"

    at.button(key="execute").click().run()
    assert at.metric[1].value == "1"
    assert "requires an approved" in at.error[0].value

    at.button(key="reset_approval").click().run()
    assert not at.exception
    assert at.metric[0].value == "Pending"
    assert at.metric[1].value == "0"
    assert not at.error


def test_rejection_blocks_execution():
    at = open_page("Human-in-the-Loop")
    at.button(key="reject").click().run()
    at.button(key="execute").click().run()

    assert not at.exception
    assert at.metric[0].value == "Rejected"
    assert at.metric[1].value == "0"
    assert "requires an approved" in at.error[0].value


@pytest.mark.parametrize(
    "ticket, category, score, band",
    [
        ("My monitor will not turn on.", "IT Support", "94/100", "High"),
        ("The meeting room display is not working.", "IT Support", "72/100", "Moderate"),
        ("Something is wrong with the office.", "Facilities", "43/100", "Low"),
        ("Please help with a request.", "General Enquiries", "Unavailable", "Confidence unavailable"),
    ],
)
def test_uncertainty_displays_scenario(ticket, category, score, band):
    at = open_page("Uncertainty Awareness")
    at.selectbox(key="ticket").select(ticket).run()

    assert not at.exception
    assert at.metric[0].value == category
    assert at.metric[1].value == score
    assert any(band in element.value for element in at.markdown)


def test_uncertainty_decisions_reset_on_selection_change():
    at = open_page("Uncertainty Awareness")
    at.button(key="accept_suggestion").click().run()
    assert at.success[0].value == "Human selected: IT Support"

    at.selectbox(key="ticket").select("Please help with a request.").run()
    assert not at.success

    at.button(key="defer_suggestion").click().run()
    assert not at.exception
    assert at.success[0].value == "Human selected: manual review"


@pytest.mark.parametrize(
    "scenario, matches",
    [
        ("Unchanged document", True),
        ("Modified document", False),
        ("Incomplete document", False),
    ],
)
def test_integrity_scenarios(scenario, matches):
    at = open_page("Independent Verification")
    at.selectbox(key="document").select(scenario).run()
    assert not at.success
    assert not at.error
    at.button(key="verify_document").click().run()

    assert not at.exception
    assert at.code[1].value == REFERENCE_SHA256
    if matches:
        assert at.success[0].value.startswith("MATCH")
        assert at.code[2].value == REFERENCE_SHA256
    else:
        assert at.error[0].value.startswith("MISMATCH")
        assert at.code[2].value != REFERENCE_SHA256


def test_integrity_selection_clears_previous_result():
    at = open_page("Independent Verification")
    at.button(key="verify_document").click().run()
    assert at.success

    at.selectbox(key="document").select("Modified document").run()
    assert not at.exception
    assert not at.success
    assert not at.error

    at.button(key="verify_document").click().run()
    assert at.error[0].value.startswith("MISMATCH")
