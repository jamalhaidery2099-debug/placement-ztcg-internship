
# Placement ZTCG Internship – Security Lab

A practical cybersecurity project focused on repository
security, secret detection, vulnerability disclosure,
and synthetic security telemetry generation.

## Project Features

- Hardened Git ignore rules.
- Gitleaks secret-scanning configuration.
- Security vulnerability disclosure policy.
- Deterministic synthetic SIEM log generator.
- Authentication failure and IDOR probe simulation.
- Normal API traffic baseline.

## Repository Structure

```text
placement-ztcg-internship/
├── .gitignore
├── .gitleaks.toml
├── SECURITY.md
├── README.md
└── scripts/
    └── generate_logs.py
```

## Requirements

- Python 3.10+
- Git
- Gitleaks

## Installation

Clone the repository:

```bash
git clone https://github.com/jamalhaidery2099-debug/placement-ztcg-internship.git
cd placement-ztcg-internship
```

## Generate Synthetic SIEM Logs

Run:

```bash
python scripts/generate_logs.py
```

Generate using a custom seed:

```bash
python scripts/generate_logs.py --seed 42
```

Specify an output file:

```bash
python scripts/generate_logs.py --output test_logs.jsonl
```

## Expected Output

The generator creates 53 synthetic events:

| Event Type | Count |
|---|---:|
| Normal API requests | 40 |
| Authentication failures | 8 |
| IDOR probes | 5 |
| Total | 53 |

Output format: JSON Lines (JSONL).

## Secret Scanning

Check Gitleaks version:

```bash
gitleaks version
```

Scan Git repository:

```bash
gitleaks git .
```

Scan directory:

```bash
gitleaks dir .
```

## Security Policy

See [SECURITY.md](SECURITY.md) for vulnerability
reporting instructions, scope, and disclosure policy.

## Synthetic Data Notice

All users, IP addresses, resources, and security events
are fictional. No production credentials or real user
data are included.

## Author

Jamal Haidery

Cybersecurity / DevSecOps Internship Project
