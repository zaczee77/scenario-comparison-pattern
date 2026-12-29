"""Scenario comparison reference demo.

Plain Python, no external packages, no network calls.
Every scenario, kind, and amount below is invented for illustration.
This compares plans only and executes no scenario.
"""


KNOWN_KINDS = ["base", "hiring", "cut", "expansion"]

SAMPLE_SCENARIOS = [
    {"id": "item 1", "kind": "base", "cash": 120000, "burn": 20000},
    {"id": "item 2", "kind": "hiring", "cash": 120000, "burn": 30000},
    {"id": "item 3", "kind": "cut", "cash": 120000, "burn": 15000},
    {"id": "item 4", "kind": "expansion", "cash": 120000, "burn": 24000},
    {"id": "item 5", "kind": "base", "cash": 90000, "burn": 20000},
    {"id": "item 6", "kind": "hiring", "cash": 60000, "burn": 20000},
    {"id": "item 6", "kind": "hiring", "cash": 60000, "burn": 20000},
    {"id": "", "kind": "base", "cash": 50000, "burn": 10000},
    {"id": "item 9", "kind": "cut", "cash": 50000, "burn": None},
    {"id": "item 10", "kind": "lottery", "cash": 50000, "burn": 10000},
]


def compare(scenarios):
    accepted = []
    rejections = []
    seen_ids = set()

    for scenario in scenarios:
        scenario_id = scenario.get("id", "")
        if not scenario_id:
            rejections.append("missing identifier")
            continue
        if scenario_id in seen_ids:
            rejections.append("duplicate item")
            continue
        burn = scenario.get("burn")
        if burn is None:
            rejections.append("missing burn")
            continue
        if burn <= 0:
            rejections.append("invalid burn")
            continue
        kind = scenario.get("kind", "")
        if kind not in KNOWN_KINDS:
            rejections.append("unknown kind")
            continue
        seen_ids.add(scenario_id)
        runway = round(scenario["cash"] / burn, 1)
        accepted.append({"id": scenario_id, "kind": kind, "runway": runway})

    longest = max(accepted, key=lambda entry: entry["runway"])
    shortest = min(accepted, key=lambda entry: entry["runway"])

    return {
        "received": len(scenarios),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "runways": {entry["id"]: entry["runway"] for entry in accepted},
        "longest": longest["id"],
        "longest_runway": longest["runway"],
        "shortest": shortest["id"],
        "shortest_runway": shortest["runway"],
        "scenarios_executed": 0,
    }


def main():
    result = compare(SAMPLE_SCENARIOS)

    print("Scenario comparison reference demo")
    print("All sample scenarios, kinds, and amounts are invented.")
    print(f"Scenarios received: {result['received']}")
    print(f"Scenarios accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for item_id in sorted(result["runways"]):
        print(f"Runway for {item_id}: {result['runways'][item_id]} months")
    print(f"Longest runway: {result['longest']} at {result['longest_runway']} months")
    print(f"Shortest runway: {result['shortest']} at {result['shortest_runway']} months")
    print(f"Scenarios executed: {result['scenarios_executed']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing burn",
        "missing identifier",
        "unknown kind",
    ]
    assert result["runways"] == {
        "item 1": 6.0,
        "item 2": 4.0,
        "item 3": 8.0,
        "item 4": 5.0,
        "item 5": 4.5,
        "item 6": 3.0,
    }
    assert result["longest"] == "item 3"
    assert result["longest_runway"] == 8.0
    assert result["shortest"] == "item 6"
    assert result["shortest_runway"] == 3.0
    assert result["scenarios_executed"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()
