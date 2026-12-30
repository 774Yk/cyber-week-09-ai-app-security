"""CLI for offline prompt-injection policy review.

Author: Y_774 | Telegram: @Y_774 | Instagram: @Y.77.4 | GitHub: 774Yk
Contact: yassenalhajere@gmail.com
"""
import argparse
import json
from pathlib import Path
from .engine import analyze

def main():
    parser = argparse.ArgumentParser(description="Review only a local synthetic prompt file")
    parser.add_argument("prompts", nargs="?", default="sample-data/prompts.json")
    args = parser.parse_args()
    path = Path(args.prompts).resolve()
    if not path.is_file():
        raise SystemExit("prompts must be an existing local JSON file")
    print(json.dumps(analyze(path), indent=2))

if __name__ == "__main__":
    main()
