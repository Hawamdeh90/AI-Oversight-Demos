
"""Educational human-in-the-loop approval demonstration.

All actions are simulated. No external services are accessed.
"""

from dataclasses import dataclass
from enum import Enum


class State(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"
    EXECUTED = "executed"


@dataclass(frozen=True)
class Proposal:
    room: str
    time: str
    purpose: str


class ApprovalGate:
    """Controls execution of a simulated proposed action."""

    def __init__(self, proposal: Proposal):
        self._proposal = proposal
        self._state = State.PENDING
        self._bookings = []

    @property
    def state(self):
        return self._state

    @property
    def proposal(self):
        return self._proposal

    @property
    def bookings(self):
        return tuple(self._bookings)

    def decide(self, approve: bool):
        if self._state is not State.PENDING:
            raise RuntimeError(
                "A decision has already been recorded."
            )

        self._state = (
            State.APPROVED if approve else State.REJECTED
        )

    def execute(self):
        if self._state is not State.APPROVED:
            raise PermissionError(
                "Execution requires an approved, unused proposal."
            )

        self._bookings.append(self._proposal)
        self._state = State.EXECUTED

        return self._proposal


def main():
    proposal = Proposal(
        room="Meeting Room A",
        time="Monday, 10:00-10:30",
        purpose="Project planning"
    )

    gate = ApprovalGate(proposal)

    print("\n=== Human-in-the-Loop Demonstration ===")
    print("\nSimulated agent proposal:")
    print(f"Room: {proposal.room}")
    print(f"Time: {proposal.time}")
    print(f"Purpose: {proposal.purpose}")
    print(f"Status: {gate.state.value}")

    while True:
        decision = input(
            "\nApprove or reject? (a/r): "
        ).strip().lower()

        if decision in {"a", "r"}:
            break

        print("Invalid choice. Enter a or r.")

    gate.decide(decision == "a")

    if gate.state is State.APPROVED:
        gate.execute()
        print("\nApproved: simulated booking completed.")
    else:
        print("\nRejected: no booking was created.")

    print(f"Final status: {gate.state.value}")
    print(f"Simulated bookings: {len(gate.bookings)}")


if __name__ == "__main__":
    main()
