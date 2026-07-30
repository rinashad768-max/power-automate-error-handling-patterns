# Power Automate Reliability Analyzer

Evaluates cloud-flow designs for retries, exception scopes, telemetry, and operational ownership.

This dependency-free Python project demonstrates governance-as-code, architecture standards, automated validation, and CI/CD quality gates for Microsoft Dynamics 365 and Power Platform delivery.

## Controls

- Try/Catch scopes are present
- Transient operations use retry policies
- Run-after conditions handle failures
- Failures emit operational telemetry
- Flow uses a service owner

## Run locally

Requires Python 3.10 or newer.

```bash
python analyzer.py sample.json --output assessment-report.md
```
Run the automated tests:

```bash
python -m unittest -v
```
The analyzer exits with code 2 when a critical control fails, making it suitable for an Azure DevOps or GitHub Actions release gate.

## Architecture

```mermaid
flowchart LR
    A["Tenant-neutral JSON inventory"] --> B["Governance rules engine"]
    B --> C["Weighted readiness score"]
    B --> D["Control findings"]
    C --> E["Markdown assessment report"]
    D --> E
    E --> F["Human review or CI/CD gate"]
```
## Portfolio talking point

> I translated enterprise Dynamics 365 and Power Platform architecture standards into an automated, testable quality gate that delivery teams can run without exposing tenant data.

## License

MIT