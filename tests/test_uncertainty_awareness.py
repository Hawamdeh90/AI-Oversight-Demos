
import pytest

from demos.uncertainty_awareness import (
    ConfidenceBand,
    confidence_band,
    main,
)


@pytest.mark.parametrize(
    "score, expected",
    [
        (None, ConfidenceBand.UNAVAILABLE),
        (0, ConfidenceBand.LOW),
        (59, ConfidenceBand.LOW),
        (60, ConfidenceBand.MODERATE),
        (84, ConfidenceBand.MODERATE),
        (85, ConfidenceBand.HIGH),
        (100, ConfidenceBand.HIGH),
    ],
)
def test_confidence_boundaries(score, expected):
    assert confidence_band(score) is expected


@pytest.mark.parametrize(
    "score",
    [-1, 101, 70.5, True, "80"]
)
def test_invalid_confidence(score):
    with pytest.raises(ValueError):
        confidence_band(score)


@pytest.mark.parametrize(
    "scenario, decision, expected_band, expected_score, expected_outcome",
    [
        ("1", "a", "High reported confidence", "94/100", "IT Support"),
        ("2", "a", "Moderate reported confidence", "72/100", "IT Support"),
        ("3", "d", "Low reported confidence", "43/100", "manual review"),
        ("4", "d", "Confidence unavailable", "Unavailable", "manual review"),
    ],
)
def test_cli_scenarios(
    monkeypatch, capsys, scenario, decision,
    expected_band, expected_score, expected_outcome
):
    answers = iter([scenario, decision])

    monkeypatch.setattr(
        "builtins.input", lambda _: next(answers)
    )

    main()

    output = capsys.readouterr().out

    assert f"Reported confidence: {expected_score}" in output
    assert f"Confidence band: {expected_band}" in output
    assert f"Human selected: {expected_outcome}" in output
    assert "not a calibrated probability" in output
    assert "No real support ticket was routed." in output


def test_invalid_cli_inputs(monkeypatch, capsys):
    answers = iter(["9", "1", "x", "a"])

    monkeypatch.setattr(
        "builtins.input", lambda _: next(answers)
    )

    main()

    output = capsys.readouterr().out

    assert "Enter a number from 1 to 4." in output
    assert "Enter a or d." in output
    assert "Human selected: IT Support" in output
