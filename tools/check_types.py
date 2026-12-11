"""Check expected consumer diagnostics and runtime/stub agreement."""

import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / 'tests/typing'


def main():
    mypy = [sys.executable, '-m', 'mypy', '--strict', '--no-error-summary']
    subprocess.run([*mypy, str(FIXTURES / 'positive.py')], check=True)
    negative = FIXTURES / 'negative.py'
    expected = Counter(
        (number, code)
        for number, line in enumerate(negative.read_text().splitlines(), 1)
        if '# E: ' in line
        for code in line.split('# E: ')[1].split()
    )
    result = subprocess.run([*mypy, str(negative)], capture_output=True, text=True)
    actual = Counter(
        (int(number), code)
        for number, code in re.findall(
            r'negative\.py:(\d+): error: .*?\[([\w-]+)\]$', result.stdout, re.MULTILINE
        )
    )
    if result.returncode != 1 or result.stderr or actual != expected:
        sys.exit(result.stdout + result.stderr + f'Expected {expected}, got {actual}')
    print(f'Matched {sum(actual.values())} expected mypy diagnostics.', flush=True)
    subprocess.run(
        [
            sys.executable,
            '-m',
            'mypy.stubtest',
            'rankedcollections',
            '--allowlist',
            str(FIXTURES / 'stubtest.allowlist'),
        ],
        check=True,
    )


if __name__ == '__main__':
    main()
