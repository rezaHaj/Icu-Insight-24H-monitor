# ICU Insight — 24-Hour ICU Vital-Sign Episode Analyzer

A student-level educational Python project for analyzing **synthetic, de-identified** ICU observations. It validates observations, calculates MAP and fluid balance, detects threshold-based episodes, and exports CSV/JSON/text reports plus a timeline chart.

> **Clinical safety:** This is an educational decision-support prototype, not a medical device. Thresholds are illustrative and must not be used to diagnose, triage, or guide real patient care. Always follow local protocols and clinical judgment.

## Requirements
- Python 3.9+
- `matplotlib` (optional; required only for chart export)

Install:
```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python main.py
```
Use another CSV:
```bash
python main.py --input data/sample_24h.csv --output exports
```

## Input columns
`hour, heart_rate, systolic_bp, diastolic_bp, respiratory_rate, spo2, urine_ml, intake_ml`

## Features
- Input validation and helpful error messages
- MAP calculation: `(SBP + 2 × DBP) / 3`
- Hourly fluid balance and cumulative 24-hour balance
- Configurable threshold checks
- Consecutive episode detection per vital sign
- Multivariable episode detection (at least two abnormal parameters in consecutive observations)
- CSV, JSON, text and optional PNG exports
- Unit tests using Python's standard `unittest`

## Project structure
- `main.py` — command-line entry point
- `icu_insight/analyzer.py` — validation and analysis logic
- `icu_insight/config.py` — illustrative thresholds
- `icu_insight/reporting.py` — export functions
- `data/sample_24h.csv` — synthetic 24-hour sample
- `tests/` — automated tests

## Ethical and technical note
All included patient observations are fabricated for demonstration. The software does not connect to hospital systems and does not store identifiable health information.
