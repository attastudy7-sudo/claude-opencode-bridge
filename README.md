# claude-opencode-bridge

Route code-change tasks from Claude Code to [opencode](https://opencode.ai) so the heavy lifting (file edits) runs on a cheaper model, saving Claude credits for analysis and planning.

## How it works

```
you: /delegate fix the notes tab font sizes
 │
 ▼
Claude Code   ← analyzes codebase, writes _task.md (detailed spec)
 │
 ▼  (Stop hook fires automatically)
bridge.py     ← reads _task.md, deletes it, calls opencode
 │
 ▼
opencode run  ← executes the spec using your configured model
```

Claude handles the thinking. Opencode handles the typing.

## Requirements

- [Claude Code](https://claude.ai/code) installed
- [opencode](https://opencode.ai/docs/cli/) installed and on your PATH (`opencode --version` should work)
- Python 3.8+

## Install into a project

```bash
# From this repo's directory:
python install.py /path/to/your/project

# Or install into the current directory:
python install.py
```

This copies `/delegate` as a Claude Code slash command and adds a `Stop` hook to `.claude/settings.json`.

## Usage

Inside Claude Code, in your project:

```
/delegate <describe the task>
```

Examples:
```
/delegate reduce the notes tab font sizes — body is too large at 1.115rem, bring it to 0.9rem
/delegate remove all emoji from the AI-generated notes prompts in app/services/ai_service.py
/delegate add a loading spinner to the submit button in templates/auth/login.html
```

Claude will explore the codebase, then write a precise spec to `_task.md`. The Stop hook fires immediately after, bridge.py picks it up, and opencode executes the edits.

## Manual usage (no hook)

If you prefer to trigger the handoff yourself:

```bash
# In Claude Code, run /delegate as above, then in your terminal:
python /path/to/claude-opencode-bridge/bridge.py
```

## Uninstall from a project

```bash
python install.py /path/to/your/project --uninstall
```

## Configuring opencode's model

Set a cheaper model in opencode's config to maximise savings. See [opencode model docs](https://opencode.ai/docs/models/).

## File structure

```
claude-opencode-bridge/
├── bridge.py               # Reads _task.md → runs opencode
├── install.py              # Installs/uninstalls into a project
└── .claude/
    └── commands/
        └── delegate.md     # /delegate slash command prompt
```

## License

MIT
