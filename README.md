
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
| Uncertainty Awareness | Communicating uncertainty to human reviewers | Planned |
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

## Project Objectives

- Illustrate practical human oversight mechanisms.
- Demonstrate responsible AI-assisted decision-making.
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

### 2. Run the demonstration

```bash
python demos/human_in_the_loop.py
```

Enter `a` to approve the simulated action or `r` to reject it.

### 3. Install testing dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 4. Run automated tests

```bash
python -m pytest tests/ -v
```

## Automated Testing

The human-in-the-loop demonstration includes six unit tests.

| Test | Expected behaviour |
|---|---|
| Initial state | No action has executed |
| Execution without approval | Execution blocked |
| Approved execution | Action executes once |
| Rejected execution | Execution blocked |
| Duplicate execution | Duplicate action blocked |
| Decision modification | Recorded decision cannot be changed |

GitHub Actions automatically executes the test suite on pushes to the main branch and pull requests targeting the main branch.

The latest workflow status is displayed in the badge at the top of this README.

## Repository Structure

```text
AI-Oversight-Demos/
├── .github/
│   └── workflows/
│       └── tests.yml
├── demos/
│   └── human_in_the_loop.py
├── tests/
│   └── test_human_in_the_loop.py
├── requirements-dev.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Project Scope

All demonstrations use synthetic scenarios and are intended for educational purposes.

This repository is not a validated research benchmark or a production safety system.

Successful software tests establish the expected behaviour of the implemented demonstration. They do not constitute empirical evidence of human oversight effectiveness.

## Author

**Mustafa Al Hawamdeh**

PhD Researcher at Cardiff Metropolitan University

Research interests: Human-Centred AI, Autonomous AI Systems, Human Oversight and Verification.

[GitHub Profile](https://github.com/Hawamdeh90) | [LinkedIn](https://www.linkedin.com/in/mustafa-al-hawamdeh-6026282a2/)

## Licence

This project is licensed under the [MIT License](LICENSE).
