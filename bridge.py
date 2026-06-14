#!/usr/bin/env python3
"""
claude-opencode-bridge
Reads _task.md written by Claude and runs opencode with the prompt
in a new visible terminal window so the user can watch progress.
"""
import sys
import os
import subprocess
import argparse
import shutil

TASK_FILE = "_task.md"


def _launch_in_new_terminal(task_file, cwd):
    """Open a new terminal window and run opencode there so output is visible."""
    abs_task = os.path.abspath(task_file)

    # Windows Terminal (wt) — preferred if available
    if shutil.which("wt"):
        cmd = [
            "wt", "--title", "opencode — delegate task",
            "cmd", "/k",
            f'cd /d "{cwd}" && opencode run "{abs_task}" & echo. & echo [bridge] Done. Press any key to close. & pause >nul',
        ]
        subprocess.Popen(cmd)
        return

    # Fallback: plain cmd.exe in a new window
    inner = f'cd /d "{cwd}" && opencode run "{abs_task}" & echo. & echo [bridge] Done. Press any key to close. & pause >nul'
    subprocess.Popen(["cmd", "/c", "start", "cmd", "/k", inner])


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

    cwd = os.getcwd()
    print(f"[bridge] Launching opencode in new terminal window...")
    print(f"[bridge] Task: {os.path.abspath(task_file)}")
    print(f"[bridge] Working dir: {cwd}")

    _launch_in_new_terminal(task_file, cwd)

    # Give the new terminal a moment to open, then remove the task file
    # so the Stop hook doesn't re-fire it on the next Claude response.
    import time
    time.sleep(2)
    if os.path.exists(task_file):
        os.remove(task_file)

    print("[bridge] opencode is running in the new window. Returning to Claude Code.")
    sys.exit(0)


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
