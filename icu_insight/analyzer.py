"""Core analysis for synthetic ICU observations."""
from .config import THRESHOLDS, REQUIRED_COLUMNS

def validate_observations(rows):
    if not rows:
        raise ValueError("Input contains no observations.")
    missing = [c for c in REQUIRED_COLUMNS if c not in rows[0]]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    clean = []
    for idx, row in enumerate(rows, start=1):
        try:
            item = {k: float(row[k]) for k in REQUIRED_COLUMNS}
        except (TypeError, ValueError, KeyError) as exc:
            raise ValueError(f"Invalid or missing numeric value at row {idx}: {exc}")
        if not 0 <= item["hour"] <= 23:
            raise ValueError(f"Hour must be between 0 and 23 (row {idx}).")
        if item["spo2"] < 0 or item["spo2"] > 100:
            raise ValueError(f"SpO2 must be between 0 and 100 (row {idx}).")
        if min(item["urine_ml"], item["intake_ml"]) < 0:
            raise ValueError(f"Fluid values cannot be negative (row {idx}).")
        item["map"] = (item["systolic_bp"] + 2 * item["diastolic_bp"]) / 3
        item["fluid_balance_ml"] = item["intake_ml"] - item["urine_ml"]
        clean.append(item)
    return sorted(clean, key=lambda x: x["hour"])

def flag_observation(obs, thresholds=None):
    thresholds = thresholds or THRESHOLDS
    flags = []
    for parameter, limits in thresholds.items():
        value = obs[parameter]
        if value < limits["low"]:
            flags.append(f"{parameter}:low")
        elif value > limits["high"]:
            flags.append(f"{parameter}:high")
    return flags

def detect_episodes(observations, thresholds=None, min_consecutive=2):
    """Return contiguous runs of threshold flags for each parameter/direction."""
    thresholds = thresholds or THRESHOLDS
    episodes = []
    for parameter, limits in thresholds.items():
        for direction, predicate in (
            ("low", lambda v, lim=limits: v < lim["low"]),
            ("high", lambda v, lim=limits: v > lim["high"]),
        ):
            run = []
            for obs in observations:
                if predicate(obs[parameter]):
                    run.append(obs)
                else:
                    if len(run) >= min_consecutive:
                        episodes.append(_episode(parameter, direction, run))
                    run = []
            if len(run) >= min_consecutive:
                episodes.append(_episode(parameter, direction, run))
    return sorted(episodes, key=lambda e: (e["start_hour"], e["parameter"]))

def _episode(parameter, direction, run):
    vals = [x[parameter] for x in run]
    return {"parameter": parameter, "direction": direction,
            "start_hour": int(run[0]["hour"]), "end_hour": int(run[-1]["hour"]),
            "duration_observations": len(run), "min_value": min(vals), "max_value": max(vals)}

def detect_multivariable_episodes(observations, thresholds=None, min_consecutive=2, min_flags=2):
    """Find consecutive observations with at least min_flags abnormal parameters."""
    flagged = [(obs, flag_observation(obs, thresholds)) for obs in observations]
    episodes, run = [], []
    for obs, flags in flagged:
        if len(flags) >= min_flags:
            run.append((obs, flags))
        else:
            if len(run) >= min_consecutive:
                episodes.append(_multi_episode(run))
            run = []
    if len(run) >= min_consecutive:
        episodes.append(_multi_episode(run))
    return episodes

def _multi_episode(run):
    all_flags = sorted({flag for _, flags in run for flag in flags})
    return {"start_hour": int(run[0][0]["hour"]), "end_hour": int(run[-1][0]["hour"]),
            "duration_observations": len(run), "max_flags_in_observation": max(len(f) for _, f in run),
            "parameters_flagged": ";".join(all_flags)}
