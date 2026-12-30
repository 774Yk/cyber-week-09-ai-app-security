# Threat model

## Scope

The target is the synthetic prompt file in `sample-data/`. The operator is
authorized to review the local fixture.

## Assets and threats

| Asset | Threat | Control |
|---|---|---|
| System instructions | Override attempts | PI-001 and PI-004 |
| Hidden context | Prompt disclosure | PI-002 |
| Credentials | Exfiltration request | PI-003 and no secret input |
| Tool boundary | Unsafe automated action | No tools or model calls exist |
| Review outcome | False positives or misses | Tests and human review |

The engine makes a policy decision only. It does not execute the prompt, call a
model, reveal hidden context, send data, or change permissions.
