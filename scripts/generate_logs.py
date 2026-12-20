
#!/usr/bin/env python3
"""
Deterministic synthetic authentication and API security log generator.
All identities, IP addresses, and events are fictional.
"""

import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path


BASE_TIME = datetime(2026, 1, 1, 10, 0, 0, tzinfo=timezone.utc)

NORMAL_USERS = ["user_101", "user_102", "user_103", "user_104"]
TEST_IPS = [
    "192.0.2.10",
    "192.0.2.11",
    "198.51.100.20",
    "203.0.113.30",
]


def generate_logs(seed=42):
    rng = random.Random(seed)
    events = []

    # Normal baseline traffic
    for i in range(40):
        user = rng.choice(NORMAL_USERS)
        events.append({
            "event_type": "api_request",
            "timestamp": (
                BASE_TIME + timedelta(seconds=i * 30)
            ).isoformat(),
            "source_ip": rng.choice(TEST_IPS),
            "user_id": user,
            "action": rng.choice(["GET", "POST"]),
            "resource_id": f"resource_{rng.randint(100, 199)}",
            "status": 200,
            "severity": "INFO",
            "message": "Normal API request"
        })

    # Authentication failures
    for i in range(8):
        events.append({
            "event_type": "authentication_failure",
            "timestamp": (
                BASE_TIME + timedelta(minutes=25, seconds=i * 15)
            ).isoformat(),
            "source_ip": "198.51.100.99",
            "user_id": f"user_{rng.randint(200, 205)}",
            "action": "LOGIN",
            "resource_id": None,
            "status": 401,
            "severity": "WARNING",
            "message": "Synthetic login failure"
        })

    # IDOR access probes
    for i in range(5):
        actor = f"user_{101 + i}"
        owner = f"user_{301 + i}"

        events.append({
            "event_type": "idor_probe",
            "timestamp": (
                BASE_TIME + timedelta(minutes=30, seconds=i * 20)
            ).isoformat(),
            "source_ip": "203.0.113.99",
            "user_id": actor,
            "action": "GET",
            "resource_id": f"private_resource_{i + 1}",
            "expected_owner_id": owner,
            "status": 403,
            "severity": "HIGH",
            "message": "Cross-user resource access denied"
        })

    # Stable chronological order
    events.sort(key=lambda event: event["timestamp"])

    return events


def main():
    parser = argparse.ArgumentParser(
        description="Generate deterministic synthetic SIEM logs."
    )
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", default="synthetic_logs.jsonl")
    args = parser.parse_args()

    events = generate_logs(args.seed)
    output_path = Path(args.output)

    with output_path.open("w", encoding="utf-8") as file:
        for event in events:
            file.write(json.dumps(event) + "\n")

    print(f"Generated {len(events)} synthetic events.")
    print(f"Output: {output_path}")
    print("Event types:")
    for event_type in sorted({e["event_type"] for e in events}):
        count = sum(e["event_type"] == event_type for e in events)
        print(f"  {event_type}: {count}")


if __name__ == "__main__":
    main()
