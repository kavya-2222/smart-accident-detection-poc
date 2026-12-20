import argparse
import csv
from pathlib import Path


def score_event(row: dict) -> tuple[float, str, str]:
    impact = float(row["impact_score"])      # I (0-10)
    tilt = float(row["tilt_score"])          # T (0-10)
    stillness = float(row["stillness_score"])# M (0-10)
    speed = float(row["speed_score"])        # V (0-10)

    # Preliminary design weights from submission
    severity = 0.40 * impact + 0.25 * tilt + 0.20 * stillness + 0.15 * speed

    if severity <= 3.0:
        level, action = "LOW", "Log 60s CSV only; no external alert"
    elif severity <= 6.0:
        level, action = "MEDIUM", "SMS + sequential calls to emergency contacts"
    else:
        level, action = "HIGH", "Priority SMS, repeated calls, 112 flow & live tracking"

    return round(severity, 2), level, action


def main() -> None:
    parser = argparse.ArgumentParser(description="Replay sample crash events.")
    parser.add_argument(
        "--input",
        default="sample_data/pothole_vs_crash.csv",
        help="Path to CSV file with event scores",
    )
    args = parser.parse_args()

    path = Path(args.input)
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sev, level, action = score_event(row)
            print(
                f"{row['event_id']} ({row['scenario']}): "
                f"S={sev}/10 [{level}] -> {action}"
            )


if __name__ == "__main__":
    main()
