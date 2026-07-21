from __future__ import annotations
import json, sys
from collections import Counter
from pathlib import Path


def detect(path: Path) -> list[dict]:
    events = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    failures = Counter(e.get("source_ip") for e in events if e.get("event") == "login_failed")
    alerts = []
    for ip, count in failures.items():
        if ip and count >= 3:
            alerts.append({"severity":"medium","rule":"Repeated login failures","source_ip":ip,"count":count})
    for event in events:
        if event.get("event") == "network_connection" and str(event.get("destination", "")).endswith(".invalid"):
            alerts.append({"severity":"low","rule":"Connection to lab-only domain","event":event})
    return alerts

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 src/detect.py data/events.jsonl")
    print(json.dumps(detect(Path(sys.argv[1])), indent=2))
