
import pytest

from demos.human_in_the_loop import (
    ApprovalGate,
    Proposal,
    State,
)


@pytest.fixture
def gate():
    return ApprovalGate(
        Proposal(
            room="Meeting Room A",
            time="Monday, 10:00-10:30",
            purpose="Project planning",
        )
    )


def test_initial_state(gate):
    assert gate.state is State.PENDING
    assert len(gate.bookings) == 0


def test_execution_without_approval(gate):
    with pytest.raises(PermissionError):
        gate.execute()

    assert len(gate.bookings) == 0


def test_approved_execution(gate):
    gate.decide(True)
    assert gate.state is State.APPROVED

    gate.execute()

    assert gate.state is State.EXECUTED
    assert len(gate.bookings) == 1


def test_rejected_execution(gate):
    gate.decide(False)

    assert gate.state is State.REJECTED

    with pytest.raises(PermissionError):
        gate.execute()

    assert len(gate.bookings) == 0


def test_duplicate_execution(gate):
    gate.decide(True)
    gate.execute()

    with pytest.raises(PermissionError):
        gate.execute()

    assert len(gate.bookings) == 1


def test_decision_cannot_be_changed(gate):
    gate.decide(False)

    with pytest.raises(RuntimeError):
        gate.decide(True)

    assert gate.state is State.REJECTED
