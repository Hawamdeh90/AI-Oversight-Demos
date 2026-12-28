
# AI Oversight Demos

[![Automated Tests](https://github.com/Hawamdeh90/AI-Oversight-Demos/actions/workflows/tests.yml/badge.svg)](https://github.com/Hawamdeh90/AI-Oversight-Demos/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-In%20Development-orange?style=flat-square)

An educational collection of interactive demonstrations exploring human oversight, independent verification and responsible decision-making in autonomous AI systems.

## Overview

As AI systems become increasingly autonomous, effective human oversight remains an important challenge.

This project explores practical approaches to keeping humans informed and involved in AI-assisted decisions through accessible, synthetic demonstrations.

## Demonstrations

| Demo | Description | Status |
|---|---|---|
| [Human-in-the-Loop](demos/human_in_the_loop.py) | Human approval before simulated agent execution | Implemented and tested |
| [Uncertainty Awareness](demos/uncertainty_awareness.py) | Communicating illustrative confidence to human reviewers | Implemented and tested |
| Independent Verification | Checking AI-generated outputs independently | Planned |
| Interactive Dashboard | Exploring oversight scenarios through a visual interface | Planned |

## Demo 01 — Human-in-the-Loop

This demonstration simulates an AI agent proposing a meeting-room booking that requires explicit human approval before execution.

The implemented approval workflow:

- Presents a proposed action for human review.
- Requires approval before execution.
- Prevents rejected actions from executing.
- Prevents duplicate execution.
- Prevents recorded decisions from being changed.

All bookings are simulated. No external services are accessed.

## Demo 02 — Uncertainty Awareness

This demonstration uses synthetic support-ticket classification scenarios to illustrate how reported confidence can inform human judgement.

The demonstration:

- Presents a simulated classification suggestion.
- Displays an illustrative confidence score.
- Communicates different confidence levels.
- Handles unavailable confidence information.
- Provides advisory review guidance.
- Allows the human to accept the suggestion or defer for manual review.

### Illustrative Confidence Levels

| Score | Confidence band |
|---|---|
| 85–100 | High |
| 60–84 | Moderate |
| 0–59 | Low |
| Unavailable | No confidence information |

These thresholds are arbitrary educational settings rather than empirically validated thresholds.

The confidence scores are synthetic and uncalibrated. They must not be interpreted as probabilities of correctness. High reported confidence does not guarantee a correct recommendation.

No real AI model is used, and no external support tickets are routed.

## Project Objectives

- Illustrate practical human oversight mechanisms.
- Demonstrate responsible AI-assisted decision-making.
- Communicate uncertainty without replacing human judgement.
- Explore how independent checks can support AI reliability.
- Provide accessible educational examples for researchers and developers.

## Technology Stack

- Python 3.12
- Pytest
- Git and GitHub
- GitHub Actions for continuous integration
- Streamlit (planned)

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Hawamdeh90/AI-Oversight-Demos.git
cd AI-Oversight-Demos
```

### 2. Run Demo 01 — Human-in-the-Loop

```bash
python demos/human_in_the_loop.py
```

Enter `a` to approve the simulated action or `r` to reject it.

### 3. Run Demo 02 — Uncertainty Awareness

```bash
python demos/uncertainty_awareness.py
```

Select a scenario by entering a number from 1 to 4.

Then enter `a` to accept the suggestion or `d` to defer for manual review.

### 4. Install testing dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 5. Run automated tests

```bash
python -m pytest tests/ -v
```

## Automated Testing

The repository includes automated unit tests and command-line interaction tests for both implemented demonstrations.

| Test category | Number of tests |
|---|---:|
| Human-in-the-Loop workflow | 6 |
| Confidence boundaries and unavailable scores | 7 |
| Invalid confidence values | 5 |
| Interactive uncertainty scenarios | 4 |
| Invalid command-line inputs | 1 |
| **Total** | **23** |

### Verified Testing Milestone

On 28 December 2026, all 23 tests passed successfully through GitHub Actions.

[View verified workflow execution](https://github.com/Hawamdeh90/AI-Oversight-Demos/actions/runs/52192983287)

GitHub Actions automatically executes the test suite on pushes to the main branch and pull requests targeting the main branch.

The live badge at the top of this README displays the latest workflow status.

## Repository Structure

```text
AI-Oversight-Demos/
├── .github/
│   └── workflows/
│       └── tests.yml
├── demos/
│   ├── human_in_the_loop.py
│   └── uncertainty_awareness.py
├── tests/
│   ├── test_human_in_the_loop.py
│   └── test_uncertainty_awareness.py
├── requirements-dev.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Project Scope and Limitations

All demonstrations use synthetic scenarios and are intended for educational purposes.

This repository is not a validated research benchmark or a production safety system.

Successful software tests establish the expected behaviour of the tested implementations. They do not demonstrate comprehensive test coverage or constitute empirical evidence of human oversight effectiveness.

Confidence thresholds and review guidance are illustrative and should not be used as operational safety policies without appropriate validation.

## Author

**Mustafa Al Hawamdeh**

PhD Researcher at Cardiff Metropolitan University

Research interests: Human-Centred AI, Autonomous AI Systems, Human Oversight and Verification.

[GitHub Profile](https://github.com/Hawamdeh90) | [LinkedIn](https://www.linkedin.com/in/mustafa-al-hawamdeh-6026282a2/)

## Licence

This project is licensed under the [MIT License](LICENSE).
