"""Run a command while holding a named lock, so parallel agents don't clash.

Usage:
  python _tests/locked.py build -- python _source/build.py block-print
  python _tests/locked.py browser -- python my_screenshots.py

Lock names:
  build    anything that writes production/ or words.txt (build.py, merge.py, merge_lines.py),
           and page_check, so it never reads a half-written site
  browser  Playwright runs (screenshots, axe); at most 2 at once, the owner's limit
"""
import os
import pathlib
import subprocess
import sys
import time

LOCKS = pathlib.Path(__file__).resolve().parent / 'locks'
SLOTS = {'build': 1, 'browser': 2}
STALE_SECONDS = 1800


def take(name: str) -> pathlib.Path:
    LOCKS.mkdir(exist_ok=True)
    while True:
        for slot in range(SLOTS.get(name, 1)):
            path = LOCKS / f'{name}-{slot}'
            try:
                path.mkdir()
                return path
            except FileExistsError:
                if time.time() - path.stat().st_mtime > STALE_SECONDS:
                    path.rmdir()
        time.sleep(2)


def main() -> int:
    if len(sys.argv) < 4 or sys.argv[2] != '--':
        print(__doc__)
        return 2
    held = take(sys.argv[1])
    try:
        return subprocess.run(sys.argv[3:]).returncode
    finally:
        held.rmdir()


if __name__ == '__main__':
    sys.exit(main())
