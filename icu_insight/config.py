# Illustrative educational thresholds only; not clinical recommendations.
THRESHOLDS = {
    "heart_rate": {"low": 50, "high": 120, "unit": "bpm"},
    "systolic_bp": {"low": 90, "high": 180, "unit": "mmHg"},
    "respiratory_rate": {"low": 8, "high": 30, "unit": "/min"},
    "spo2": {"low": 92, "high": 100, "unit": "%"},
}
REQUIRED_COLUMNS = [
    "hour", "heart_rate", "systolic_bp", "diastolic_bp",
    "respiratory_rate", "spo2", "urine_ml", "intake_ml"
]
