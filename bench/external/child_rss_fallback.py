"""Measure one Linux child in a small, isolated Python process."""

import os
import signal
import subprocess
import sys
from pathlib import Path


def main():
    output, *command = sys.argv[1:]
    child = subprocess.Popen(command, start_new_session=True)

    def stop(_signum, _frame):
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass

    signal.signal(signal.SIGALRM, stop)
    signal.alarm(180)
    try:
        _, status, usage = os.wait4(child.pid, 0)
    finally:
        signal.alarm(0)
    child.returncode = os.waitstatus_to_exitcode(status)
    Path(output).write_text(f"{usage.ru_maxrss}\n")
    return child.returncode if child.returncode >= 0 else 128 - child.returncode


if __name__ == "__main__":
    sys.exit(main())
