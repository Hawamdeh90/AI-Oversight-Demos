
"""Educational SHA-256 integrity verification demonstration.

All document transfers are simulated. The reference digest is
assumed to have been obtained from a trusted source.
"""

from dataclasses import dataclass
from hashlib import sha256
from hmac import compare_digest
import re


REFERENCE_SHA256 = (
    "a42ebbf839451d12e24afcb655c76fa1740347597d409d845e304dac76032100"
)


@dataclass(frozen=True)
class VerificationResult:
    expected_digest: str
    computed_digest: str
    matches: bool


def verify_content(
    content: bytes, expected_digest: str
) -> VerificationResult:
    """Compare received bytes with an independently supplied digest."""

    if not isinstance(content, bytes):
        raise TypeError("Content must be bytes.")

    if not isinstance(expected_digest, str) or not re.fullmatch(
        r"[0-9a-fA-F]{64}", expected_digest
    ):
        raise ValueError(
            "Expected digest must contain 64 hexadecimal characters."
        )

    expected = expected_digest.lower()
    computed = sha256(content).hexdigest()

    return VerificationResult(
        expected_digest=expected,
        computed_digest=computed,
        matches=compare_digest(expected, computed),
    )


SCENARIOS = (
    (
        "Unchanged document",
        b"Community workshop\nSaturday, 10:00\nRoom A\n"
    ),
    (
        "Modified document",
        b"Community workshop\nSaturday, 11:00\nRoom A\n"
    ),
    (
        "Incomplete document",
        b"Community workshop\nSaturday, 10:00\n"
    ),
)


def main():
    print("\n=== Independent Verification Demonstration ===")
    print("All document transfers are simulated.")

    for index, (label, _) in enumerate(SCENARIOS, start=1):
        print(f"{index}. {label}")

    while True:
        choice = input("\nScenario (1-3): ").strip()

        if choice in {"1", "2", "3"}:
            break

        print("Enter a number from 1 to 3.")

    label, content = SCENARIOS[int(choice) - 1]

    print(f"\nScenario: {label}")
    print("Simulated agent report: transfer complete.")
    print("\nReceived document:")
    print(content.decode("utf-8"))

    result = verify_content(content, REFERENCE_SHA256)

    print(f"Trusted reference SHA-256: {result.expected_digest}")
    print(f"Independently computed SHA-256: {result.computed_digest}")

    if result.matches:
        print("Verification result: MATCH")
        print("The bytes match the supplied reference digest.")
    else:
        print("Verification result: MISMATCH")
        print("The document does not match the reference digest.")

    print("\nA digest match checks integrity against the reference.")
    print("It does not establish that the source or content is trustworthy.")


if __name__ == "__main__":
    main()
