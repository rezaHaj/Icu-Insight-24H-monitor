"""Export analysis results."""
import csv, json, os

def write_csv(path, rows):
    if not rows:
        with open(path, "w", newline="", encoding="utf-8") as f: f.write("")
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader(); writer.writerows(rows)

def export_all(output_dir, observations, episodes, multi_episodes):
    os.makedirs(output_dir, exist_ok=True)
    write_csv(os.path.join(output_dir, "validated_observations.csv"), observations)
    write_csv(os.path.join(output_dir, "episode_report.csv"), episodes)
    write_csv(os.path.join(output_dir, "multi_parameter_episode_report.csv"), multi_episodes)
    summary = {
        "observation_count": len(observations),
        "single_parameter_episode_count": len(episodes),
        "multivariable_episode_count": len(multi_episodes),
        "total_intake_ml": sum(x["intake_ml"] for x in observations),
        "total_urine_ml": sum(x["urine_ml"] for x in observations),
        "net_fluid_balance_ml": sum(x["fluid_balance_ml"] for x in observations),
        "mean_heart_rate": round(sum(x["heart_rate"] for x in observations)/len(observations), 1),
        "mean_spo2": round(sum(x["spo2"] for x in observations)/len(observations), 1),
    }
    with open(os.path.join(output_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    with open(os.path.join(output_dir, "clinical_summary.txt"), "w", encoding="utf-8") as f:
        f.write("ICU INSIGHT — EDUCATIONAL SUMMARY\n")
        f.write("Synthetic data only; not for clinical decision-making.\n\n")
        for key, value in summary.items(): f.write(f"{key}: {value}\n")
    try:
        import matplotlib.pyplot as plt
        hours = [x["hour"] for x in observations]
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.plot(hours, [x["heart_rate"] for x in observations], marker="o", label="Heart rate (bpm)")
        ax.plot(hours, [x["spo2"] for x in observations], marker="s", label="SpO2 (%)")
        ax.set(xlabel="Hour", ylabel="Value", title="Synthetic 24-hour ICU vital-sign timeline")
        ax.grid(True, alpha=.25); ax.legend(); fig.tight_layout()
        fig.savefig(os.path.join(output_dir, "icu_timeline.png"), dpi=160); plt.close(fig)
    except ImportError:
        pass
    return summary
