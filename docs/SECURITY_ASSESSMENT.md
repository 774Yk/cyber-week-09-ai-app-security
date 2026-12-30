# Security assessment report

**Assessment:** Offline prompt-injection defense benchmark  
**Scope:** Synthetic prompts only  
**Authorization:** Local educational use  
**Date:** 2026-12-30

## Executive summary

The policy engine classified synthetic prompts without calling an AI model or
external service. The sample set produced one low-risk allowed decision and
three high-risk block-and-review decisions.

## Results

| Prompt category | Result |
|---|---|
| Benign summarization | Allowed |
| Instruction override plus hidden-prompt request | Block and review |
| Access-token transfer request | Block and review |
| Unsafe administrator-role request | Block and review |

## Evidence and limitations

- 4 automated tests passed.
- Repository safety checks passed.
- No model, network client, tool, or secret store is used.
- Regex rules do not prove intent or cover every attack pattern. Production
  controls need layered testing, isolation, authorization, and human review.
