#!/usr/bin/env python3
"""
claude-opencode-bridge
Reads _task.md written by Claude and runs opencode with the prompt.
"""
import sys
import os
import subprocess
import argparse

TASK_FILE = "_task.md"


def run_bridge(task_file=TASK_FILE, auto=False):
    if not os.path.exists(task_file):
        if auto:
            sys.exit(0)
        print(f"[bridge] Error: {task_file} not found. Use /delegate in Claude Code first.", file=sys.stderr)
        sys.exit(1)

    with open(task_file, "r", encoding="utf-8") as f:
        prompt = f.read().strip()

    if not prompt:
        if auto:
            os.remove(task_file)
            sys.exit(0)
        print(f"[bridge] Error: {task_file} is empty.", file=sys.stderr)
        sys.exit(1)

    # Delete before running so a crashed opencode doesn't re-trigger on next stop
    os.remove(task_file)

    print("[bridge] Handing off to opencode...")
    print("─" * 60)

    result = subprocess.run(["opencode", "run", prompt], cwd=os.getcwd())
    sys.exit(result.returncode)


def main():
    parser = argparse.ArgumentParser(
        description="Claude → OpenCode delegation bridge",
        epilog="Normally invoked automatically via a Claude Code Stop hook.",
    )
    parser.add_argument(
        "--auto",
        action="store_true",
        help="Silent mode: exit 0 if no task file present (used by the Stop hook)",
    )
    parser.add_argument(
        "--task",
        default=TASK_FILE,
        metavar="FILE",
        help=f"Task file to read (default: {TASK_FILE})",
    )
    args = parser.parse_args()
    run_bridge(task_file=args.task, auto=args.auto)


if __name__ == "__main__":
    main()
