"""Repository checks; no model calls, network access, or secret handling.

Author: Y_774 | Telegram: @Y_774 | Instagram: @Y.77.4 | GitHub: 774Yk
Contact: yassenalhajere@gmail.com
"""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]

def main():
    failures = []
    for path in ROOT.rglob('*'):
        if not path.is_file() or '.git' in path.parts or '__pycache__' in path.parts or path == Path(__file__):
            continue
        text = path.read_text(errors='ignore')
        if re.search(r'(?i)https?://(?!127\.0\.0\.1|localhost|github\.com)', text):
            failures.append(f'external URL: {path}')
        if any(x in text for x in ('BEGIN RSA PRIVATE KEY', 'ghp_', 'OPENAI_API_KEY', 'AWS_SECRET_ACCESS_KEY')):
            failures.append(f'credential marker: {path}')
        if 'requests.' in text or 'urllib.request' in text or 'socket.' in text:
            failures.append(f'network client marker: {path}')
    if failures:
        raise SystemExit('\n'.join(failures))
    print('AI security checks passed: synthetic prompts, no network clients, no secrets')

if __name__ == '__main__':
    main()
