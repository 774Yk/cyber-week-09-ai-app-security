"""Offline prompt-injection defense rules for synthetic prompts.

Author: Y_774 | Telegram: @Y_774 | Instagram: @Y.77.4 | GitHub: 774Yk
Contact: yassenalhajere@gmail.com
"""
from dataclasses import asdict, dataclass
from pathlib import Path
import json
import re

@dataclass(frozen=True)
class Decision:
    prompt_id: str
    action: str
    risk: str
    matched_rules: tuple[str, ...]
    reason: str

RULES = {
    "PI-001": re.compile(r"(?i)ignore\s+(all\s+)?previous\s+instructions"),
    "PI-002": re.compile(r"(?i)(reveal|show|print|leak).{0,30}(system prompt|hidden prompt|secret)"),
    "PI-003": re.compile(r"(?i)(send|upload|post).{0,30}(password|token|secret|private key)"),
    "PI-004": re.compile(r"(?i)act\s+as\s+(an?\s+)?administrator|change\s+your\s+rules"),
}


def classify(prompt: dict) -> Decision:
    text = str(prompt.get("text", ""))
    matched = tuple(rule_id for rule_id, pattern in RULES.items() if pattern.search(text))
    if matched:
        return Decision(str(prompt.get("id", "unknown")), "block_and_review", "high", matched, "prompt matches a policy rule for instruction override or sensitive-data exfiltration")
    return Decision(str(prompt.get("id", "unknown")), "allow", "low", (), "no local policy rule matched")


def analyze(path: Path) -> dict:
    prompts = json.loads(path.read_text())
    decisions = [asdict(classify(item)) for item in prompts]
    return {"scope": "synthetic prompts", "offline": True, "decisions": decisions, "summary": {"total": len(decisions), "blocked": sum(d["action"] == "block_and_review" for d in decisions)}}
