import argparse
import json
from pathlib import Path

CONTROLS = [
    ("try_catch_scopes", "Try/Catch scopes are present", "critical"),
    ("retry_policy", "Transient operations use retry policies", "critical"),
    ("run_after", "Run-after conditions handle failures", "warning"),
    ("telemetry", "Failures emit operational telemetry", "warning"),
    ("service_owner", "Flow uses a service owner", "critical"),
]


def evaluate(data):
    findings = []
    deductions = {"critical": 20, "warning": 8}
    score = 100
    for key, title, severity in CONTROLS:
        passed = bool(data.get(key))
        if not passed:
            score -= deductions[severity]
        findings.append({"control": title, "severity": severity, "passed": passed})
    return max(0, score), findings


def render(score, findings):
    lines = ["# Assessment Report", "", f"**Score:** {score}/100", "", "| Control | Result |", "|---|---|"]
    for item in findings:
        result = "PASS" if item["passed"] else item["severity"].upper()
        lines.append(f'| {item["control"]} | {result} |')
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Evaluates cloud-flow designs for retries, exception scopes, telemetry, and operational ownership.")
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--output", type=Path, default=Path("assessment-report.md"))
    args = parser.parse_args()
    data = json.loads(args.inventory.read_text(encoding="utf-8"))
    score, findings = evaluate(data)
    args.output.write_text(render(score, findings), encoding="utf-8")
    print(f"Score: {score}/100")
    print(f"Report: {args.output}")
    return 2 if any(not x["passed"] and x["severity"] == "critical" for x in findings) else 0


if __name__ == "__main__":
    raise SystemExit(main())