
"""Illustrative uncertainty awareness demonstration.

Predictions and confidence scores are synthetic and uncalibrated.
No real model or external service is used.
"""

from dataclasses import dataclass
from enum import Enum


class ConfidenceBand(Enum):
    HIGH = "High reported confidence"
    MODERATE = "Moderate reported confidence"
    LOW = "Low reported confidence"
    UNAVAILABLE = "Confidence unavailable"


def confidence_band(score: int | None) -> ConfidenceBand:
    """Classify an illustrative score using demonstration-only thresholds."""

    if score is None:
        return ConfidenceBand.UNAVAILABLE

    if type(score) is not int or not 0 <= score <= 100:
        raise ValueError(
            "Confidence must be an integer from 0 to 100 or None."
        )

    if score >= 85:
        return ConfidenceBand.HIGH

    if score >= 60:
        return ConfidenceBand.MODERATE

    return ConfidenceBand.LOW


@dataclass(frozen=True)
class Prediction:
    ticket: str
    suggested_category: str
    confidence: int | None


GUIDANCE = {
    ConfidenceBand.HIGH:
        "Review the suggestion. High confidence does not guarantee correctness.",
    ConfidenceBand.MODERATE:
        "Examine the ticket carefully before deciding.",
    ConfidenceBand.LOW:
        "Consider deferring to manual categorisation.",
    ConfidenceBand.UNAVAILABLE:
        "No confidence score is available. Review the ticket manually.",
}


SCENARIOS = (
    Prediction("My monitor will not turn on.", "IT Support", 94),
    Prediction("The meeting room display is not working.", "IT Support", 72),
    Prediction("Something is wrong with the office.", "Facilities", 43),
    Prediction("Please help with a request.", "General Enquiries", None),
)


def main():
    print("\n=== Uncertainty Awareness Demonstration ===")
    print("All suggestions and confidence scores are synthetic.")

    print("\nChoose a scenario:")
    for index, scenario in enumerate(SCENARIOS, start=1):
        print(f"{index}. {scenario.ticket}")

    while True:
        choice = input("\nScenario (1-4): ").strip()

        if choice in {"1", "2", "3", "4"}:
            break

        print("Enter a number from 1 to 4.")

    prediction = SCENARIOS[int(choice) - 1]
    band = confidence_band(prediction.confidence)

    print(f"\nTicket: {prediction.ticket}")
    print(f"Suggested category: {prediction.suggested_category}")

    score = (
        "Unavailable"
        if prediction.confidence is None
        else f"{prediction.confidence}/100"
    )

    print(f"Reported confidence: {score}")
    print(f"Confidence band: {band.value}")
    print(f"Review guidance: {GUIDANCE[band]}")
    print("Note: the score is illustrative, not a calibrated probability.")

    while True:
        decision = input(
            "\nAccept suggestion or defer for manual review? (a/d): "
        ).strip().lower()

        if decision in {"a", "d"}:
            break

        print("Enter a or d.")

    if decision == "a":
        print(f"Human selected: {prediction.suggested_category}")
    else:
        print("Human selected: manual review")

    print("No real support ticket was routed.")


if __name__ == "__main__":
    main()
