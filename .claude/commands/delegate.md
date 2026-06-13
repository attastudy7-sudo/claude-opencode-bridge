Analyze the task below and write a complete, self-contained implementation prompt to a file called `_task.md` in the current working directory.

The prompt will be executed by an AI coding agent (opencode) that has no memory of this conversation, so it must be fully self-contained. Write it as if briefing a skilled developer who just joined the project cold.

Your prompt MUST include:
- The goal in one sentence
- Exact file paths to create or modify (relative to project root)
- The precise changes needed — what to add, remove, or change, with line numbers or surrounding context where relevant
- Paste in short relevant code snippets inline so the agent doesn't need to re-explore
- Acceptance criteria — how to verify the change is correct

Rules you MUST follow:
- Do NOT make any direct file edits yourself
- Do NOT call Edit, Write, MultiEdit, or Bash tools that modify source files
- Your ONLY file operation is writing `_task.md`
- Keep the prompt under 3500 words so opencode handles it in one pass
- Write the prompt in plain imperative English — no meta-commentary, no "here is the prompt"

Task: $ARGUMENTS
