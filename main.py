import argparse, csv, os
from icu_insight.analyzer import validate_observations, detect_episodes, detect_multivariable_episodes
from icu_insight.reporting import export_all

def load_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def main():
    parser = argparse.ArgumentParser(description="Analyze synthetic 24-hour ICU observations.")
    parser.add_argument("--input", default="data/sample_24h.csv")
    parser.add_argument("--output", default="exports")
    args = parser.parse_args()
    try:
        observations = validate_observations(load_csv(args.input))
        episodes = detect_episodes(observations)
        multi = detect_multivariable_episodes(observations)
        summary = export_all(args.output, observations, episodes, multi)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print("ICU Insight analysis completed.")
    print(f"Observations: {summary['observation_count']}")
    print(f"Single-parameter episodes: {summary['single_parameter_episode_count']}")
    print(f"Multivariable episodes: {summary['multivariable_episode_count']}")
    print(f"Reports saved to: {os.path.abspath(args.output)}")

if __name__ == "__main__":
    main()
