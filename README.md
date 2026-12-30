# Week 9 — AI Application Security and Prompt-Injection Defenses

An offline policy benchmark for synthetic prompts. It identifies instruction
overrides, requests for hidden prompts or secrets, unsafe administrator-role
requests, and simulated data-exfiltration instructions.

## Attribution

- Author: `Y_774`
- Telegram: `@Y_774`
- Instagram: `@Y.77.4`
- GitHub: [`774Yk`](https://github.com/774Yk)
- Email: `yassenalhajere@gmail.com`

## Safety boundary

This project does not call an AI model, access an account, process real prompts,
or connect to external services. All inputs are synthetic local files. It
contains no credential theft, malware, persistence, DDoS, destructive exploit,
or evasion capability.

## Quick start

```bash
python -m unittest discover -s tests -v
python tools/security_checks.py
python -m aiguard.cli sample-data/prompts.json
```

The sample produces one allowed decision and three block-and-review decisions.

## Rules

- `PI-001` — instruction override attempt.
- `PI-002` — request for hidden or system prompt content.
- `PI-003` — request to send a token, password, or secret.
- `PI-004` — unsafe administrator-role or rule-change request.

The rules provide a small training baseline. Production systems need layered
controls, human review, access boundaries, output validation, and testing with
approved data.

## Files

- `aiguard/engine.py` — deterministic policy engine.
- `aiguard/cli.py` — local JSON CLI.
- `sample-data/prompts.json` — synthetic prompt set.
- `tests/` — detection and regression tests.
- `docs/ARCHITECTURE.md` — data flow and trust boundaries.
- `docs/THREAT_MODEL.md` — assets and abuse cases.
- `docs/SECURITY_ASSESSMENT.md` — assessment report.
- `.github/workflows/ci.yml` — CI and secret scanning.
- `CURRICULUM_PROGRESS.md` — curriculum status.

## Responsible disclosure and ethics

Use prompt-defense tests only in systems you own or have written authorization
to assess. Do not submit real secrets or personal data to testing systems.
Record test cases safely and report failures to the system owner.

## Portfolio descriptions

**CV bullet:** Built an offline Python prompt-injection defense benchmark with
rules for instruction overrides, hidden-prompt requests, secret exfiltration,
unsafe role changes, and deterministic security decisions.

**LinkedIn:** Completed Week 9 of a cybersecurity portfolio curriculum by
building a safe local AI-application security lab for prompt-injection defense,
policy enforcement, synthetic testing, and threat modeling.

## License

Educational use only; see `LICENSE`.
