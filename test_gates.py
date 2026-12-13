#!/usr/bin/env python3
"""ShotGate self-tests: each gate must pass good input and block bad input."""
import subprocess
import sys
import tempfile
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def run(script, *args):
    return subprocess.run(
        [sys.executable, os.path.join(HERE, script), *args],
        capture_output=True, text=True,
    ).returncode


def main():
    fails = []

    # Measure gate: filled sheet passes, empty template blocks.
    if run("check_measure.py", os.path.join(HERE, "examples-measure-sheet-filled.md")) != 0:
        fails.append("measure gate should pass a filled sheet")
    if run("check_measure.py", os.path.join(HERE, "measure-sheet-template.md")) == 0:
        fails.append("measure gate should block an empty template")

    # Prompt gate: complete prompt passes, vague prompt blocks.
    if run("check_prompt.py", os.path.join(HERE, "examples-prompt-ok.txt")) != 0:
        fails.append("prompt gate should pass a complete prompt")
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write("A beautiful woman walks in a hallway, cinematic.\n")
        vague = f.name
    if run("check_prompt.py", vague) == 0:
        fails.append("prompt gate should block a vague prompt")

    # Log gate: two failures of the same class raise the alarm.
    with tempfile.TemporaryDirectory() as d:
        book = os.path.join(d, "ledger.md")
        run("genlog.py", "add", book, "seg1", "image-to-video", "败", "face drift")
        if run("genlog.py", "add", book, "seg1", "image-to-video", "败", "face drift again") == 0:
            fails.append("log gate should alarm on the second same-class failure")

    if fails:
        print("FAILED:")
        for f in fails:
            print(" -", f)
        return 1
    print("All gate tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
