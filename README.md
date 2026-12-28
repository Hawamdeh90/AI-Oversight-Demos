
# AI Oversight Demos

[![Automated Tests](https://github.com/Hawamdeh90/AI-Oversight-Demos/actions/workflows/tests.yml/badge.svg)](https://github.com/Hawamdeh90/AI-Oversight-Demos/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
[![Release](https://img.shields.io/badge/Release-v1.0.0-blue?style=flat-square)](https://github.com/Hawamdeh90/AI-Oversight-Demos/releases/tag/v1.0.0)

An educational collection of interactive demonstrations exploring human oversight, independent verification and responsible decision-making in autonomous AI systems.

## Overview

As AI systems become increasingly autonomous, effective human oversight remains an important challenge.

This project explores practical approaches to keeping humans informed and involved in AI-assisted decisions through accessible, synthetic demonstrations.

## Demonstrations

| Demo | Description | Status |
|---|---|---|
| [Human-in-the-Loop](demos/human_in_the_loop.py) | Human approval before simulated agent execution | Implemented and tested |
| [Uncertainty Awareness](demos/uncertainty_awareness.py) | Communicating illustrative confidence to human reviewers | Implemented and tested |
| [Independent Verification](demos/independent_verification.py) | SHA-256 integrity checking of a simulated document transfer | Implemented and tested |
| [Interactive Dashboard](app.py) | Interactive interface for the three demonstrations | Implemented; headless tests passed |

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

## Demo 03 — Independent Verification

This demonstration illustrates independent integrity checking of a simulated document transfer using SHA-256.

- A simulated agent reports that a document transfer is complete.
- A separate verification function computes the digest of the received bytes.
- The computed digest is compared with a predefined reference digest.
- Unchanged, modified and incomplete documents illustrate match and mismatch outcomes.

The reference digest is assumed to have been obtained from a trusted source. A match establishes consistency with that reference, not the truthfulness or authenticity of the document's contents or the overall reliability of the agent.

All document transfers are synthetic, and no external services are accessed.

## Interactive Dashboard

The Streamlit dashboard provides an overview and separate interactive views for all three demonstrations. It imports and reuses the existing Python modules rather than duplicating their verification or decision logic.

- Review decisions, attempt a simulated action, and reset the approval workflow.
- Inspect illustrative confidence scores and accept or defer simulated suggestions.
- Compute and compare document digests using the independent verification function.

The interface uses session-local state. Refreshing or restarting a session may reset its state; no persistent decision records, real actions or user research data are collected.

### Launch the dashboard

Install the runtime dependency from the repository root:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1
```

Open the local URL printed by Streamlit. The CLI demonstrations remain available separately.

The dashboard has passed automated headless interface tests. The repository owner has also completed manual acceptance testing in a running local browser.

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
- Streamlit 1.69.0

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

### 4. Run Demo 03 — Independent Verification

```bash
python demos/independent_verification.py
```

Select a document scenario by entering a number from 1 to 3. The program displays the reference digest, independently computed digest and verification result.

### 5. Install testing dependencies

```bash
python -m pip install -r requirements-dev.txt
```

### 6. Run automated tests

```bash
python -m pytest tests/ -v
```

## Automated Testing

The repository includes automated unit tests, command-line interaction tests and headless Streamlit interface tests.

| Test category | Number of tests |
|---|---:|
| Human-in-the-Loop workflow | 6 |
| Confidence boundaries and unavailable scores | 7 |
| Invalid confidence values | 5 |
| Interactive uncertainty scenarios | 4 |
| Invalid command-line inputs | 1 |
| Document integrity scenarios | 3 |
| Uppercase digest normalisation | 1 |
| Invalid reference digests | 4 |
| Invalid document content type | 1 |
| Interactive verification scenarios | 3 |
| Invalid verification input | 1 |
| Interactive dashboard navigation and behaviour | 13 |
| **Total** | **49** |

### Verified Testing Milestone

On 28 December 2026, all 36 original tests and 13 new dashboard tests passed through GitHub Actions (49 tests total).

[View verified main-branch workflow execution](https://github.com/Hawamdeh90/AI-Oversight-Demos/actions/runs/52196890447)

GitHub Actions automatically executes the test suite on pushes to the main branch and pull requests targeting the main branch.

The live badge at the top of this README displays the default-branch workflow status. The first public release is available as [v1.0.0](https://github.com/Hawamdeh90/AI-Oversight-Demos/releases/tag/v1.0.0).

## Repository Structure

```text
AI-Oversight-Demos/
├── .github/
│   └── workflows/
│       └── tests.yml
├── .streamlit/
│   └── config.toml
├── demos/
│   ├── human_in_the_loop.py
│   ├── uncertainty_awareness.py
│   └── independent_verification.py
├── tests/
│   ├── test_human_in_the_loop.py
│   ├── test_uncertainty_awareness.py
│   ├── test_independent_verification.py
│   └── test_dashboard.py
├── app.py
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Project Scope and Limitations

All demonstrations use synthetic scenarios and are intended for educational purposes.

This repository is not a validated research benchmark or a production safety system.

Successful software tests establish the expected behaviour of the tested implementations. They do not demonstrate comprehensive test coverage or constitute empirical evidence of human oversight effectiveness.

Confidence thresholds and review guidance are illustrative and should not be used as operational safety policies without appropriate validation. SHA-256 integrity checking depends on the trusted reference digest and does not independently establish authenticity or semantic correctness.

## Author

**Mustafa Al Hawamdeh**

PhD Researcher at Cardiff Metropolitan University

Research interests: Human-Centred AI, Autonomous AI Systems, Human Oversight and Verification.

[GitHub Profile](https://github.com/Hawamdeh90) | [LinkedIn](https://www.linkedin.com/in/mustafa-al-hawamdeh-6026282a2/)

## Licence

This project is licensed under the [MIT License](LICENSE).
