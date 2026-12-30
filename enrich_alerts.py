import json
import sys


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def enrich(alerts, reputation):
    for alert in alerts:
        ioc = alert.get("indicator", "")
        rep = reputation.get(ioc, {"verdict": "unknown", "source": "none"})
        alert["enrichment"] = rep
        alert["priority"] = "high" if rep["verdict"] == "malicious" else "normal"
    return alerts


if __name__ == "__main__":
    alerts = load(sys.argv[1])
    reputation = load(sys.argv[2])
    for a in enrich(alerts, reputation):
        print(json.dumps(a, indent=2))
