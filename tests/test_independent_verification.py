"""Tests for the educational SHA-256 integrity demonstration."""

import pytest

from demos.independent_verification import (
    REFERENCE_SHA256,
    SCENARIOS,
    main,
    verify_content,
)


@pytest.mark.parametrize(
    "scenario_index, expected_digest, expected_match",
    [
        (0, "a42ebbf839451d12e24afcb655c76fa1740347597d409d845e304dac76032100", True),
        (1, "9b6e2d42e9b4e62abb31e478c0ec3d2cad4311fe409b3f69a19545dcb4fc295f", False),
        (2, "c42152349114010bb5af219509c5002f999e7054f2cf7de3abb4ab1a67fc95f8", False),
    ],
)
def test_document_integrity(scenario_index, expected_digest, expected_match):
    _, content = SCENARIOS[scenario_index]

    result = verify_content(content, REFERENCE_SHA256)

    assert result.expected_digest == REFERENCE_SHA256
    assert result.computed_digest == expected_digest
    assert result.matches is expected_match


def test_uppercase_reference_digest():
    _, content = SCENARIOS[0]

    result = verify_content(content, REFERENCE_SHA256.upper())

    assert result.expected_digest == REFERENCE_SHA256
    assert result.computed_digest == REFERENCE_SHA256
    assert result.matches is True


@pytest.mark.parametrize("invalid_digest", ["", "f" * 63, "g" * 64, None])
def test_reject_invalid_digest(invalid_digest):
    _, content = SCENARIOS[0]

    with pytest.raises(ValueError):
        verify_content(content, invalid_digest)


def test_reject_non_bytes_content():
    with pytest.raises(TypeError):
        verify_content("Not bytes", REFERENCE_SHA256)


@pytest.mark.parametrize(
    "choice, expected_result",
    [
        ("1", "MATCH"),
        ("2", "MISMATCH"),
        ("3", "MISMATCH"),
    ],
)
def test_cli_scenarios(monkeypatch, capsys, choice, expected_result):
    answers = iter([choice])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    main()

    output = capsys.readouterr().out

    assert f"Verification result: {expected_result}" in output
    assert f"Trusted reference SHA-256: {REFERENCE_SHA256}" in output
    assert "It does not establish that the source or content is trustworthy." in output


def test_cli_reprompts_on_invalid_input(monkeypatch, capsys):
    answers = iter(["9", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))

    main()

    output = capsys.readouterr().out

    assert "Enter a number from 1 to 3." in output
    assert "Verification result: MATCH" in output
