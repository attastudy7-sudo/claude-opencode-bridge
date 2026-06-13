#!/usr/bin/env python3
"""
Installs claude-opencode-bridge into a target project:
  1. Copies .claude/commands/delegate.md  → project/.claude/commands/delegate.md
  2. Adds a Stop hook to project/.claude/settings.json
"""
import sys
import os
import json
import shutil
import argparse

BRIDGE_DIR = os.path.dirname(os.path.abspath(__file__))
BRIDGE_SCRIPT = os.path.join(BRIDGE_DIR, "bridge.py")
DELEGATE_SRC = os.path.join(BRIDGE_DIR, ".claude", "commands", "delegate.md")


def install(project_path: str):
    project_path = os.path.abspath(project_path)

    if not os.path.isdir(project_path):
        print(f"Error: '{project_path}' is not a directory.", file=sys.stderr)
        sys.exit(1)

    # ── 1. Copy /delegate slash command ──────────────────────────────────────
    commands_dir = os.path.join(project_path, ".claude", "commands")
    os.makedirs(commands_dir, exist_ok=True)
    dst = os.path.join(commands_dir, "delegate.md")
    shutil.copy2(DELEGATE_SRC, dst)
    print(f"  ✓  /delegate command → {dst}")

    # ── 2. Patch .claude/settings.json ───────────────────────────────────────
    settings_path = os.path.join(project_path, ".claude", "settings.json")
    settings: dict = {}
    if os.path.exists(settings_path):
        with open(settings_path, encoding="utf-8") as f:
            try:
                settings = json.load(f)
            except json.JSONDecodeError:
                print(f"  ⚠  Could not parse {settings_path} — creating a fresh one.")

    hook_command = f'python "{BRIDGE_SCRIPT}" --auto'

    # Idempotency: don't add the hook twice
    stop_entries = settings.setdefault("hooks", {}).setdefault("Stop", [])
    for entry in stop_entries:
        for h in entry.get("hooks", []):
            if "bridge.py" in h.get("command", ""):
                print(f"  ✓  Stop hook already present in {settings_path}")
                _done(project_path)
                return

    stop_entries.append({
        "hooks": [{"type": "command", "command": hook_command}]
    })

    os.makedirs(os.path.dirname(settings_path), exist_ok=True)
    with open(settings_path, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)
    print(f"  ✓  Stop hook added → {settings_path}")

    _done(project_path)


def uninstall(project_path: str):
    project_path = os.path.abspath(project_path)

    # Remove delegate.md
    dst = os.path.join(project_path, ".claude", "commands", "delegate.md")
    if os.path.exists(dst):
        os.remove(dst)
        print(f"  ✓  Removed {dst}")

    # Remove hook from settings.json
    settings_path = os.path.join(project_path, ".claude", "settings.json")
    if os.path.exists(settings_path):
        with open(settings_path, encoding="utf-8") as f:
            settings = json.load(f)
        stop_entries = settings.get("hooks", {}).get("Stop", [])
        filtered = [
            e for e in stop_entries
            if not any("bridge.py" in h.get("command", "") for h in e.get("hooks", []))
        ]
        settings["hooks"]["Stop"] = filtered
        with open(settings_path, "w", encoding="utf-8") as f:
            json.dump(settings, f, indent=2)
        print(f"  ✓  Hook removed from {settings_path}")

    print("\nUninstalled.")


def _done(project_path: str):
    print(f"\nDone! In Claude Code, inside '{os.path.basename(project_path)}' run:")
    print("  /delegate <describe what you want opencode to do>")


def main():
    parser = argparse.ArgumentParser(description="Install / uninstall claude-opencode-bridge")
    parser.add_argument(
        "project",
        nargs="?",
        default=".",
        help="Target project directory (default: current directory)",
    )
    parser.add_argument(
        "--uninstall",
        action="store_true",
        help="Remove the bridge from the target project",
    )
    args = parser.parse_args()

    if args.uninstall:
        uninstall(args.project)
    else:
        install(args.project)


if __name__ == "__main__":
    main()
