# CLAUDE.md

All project guidelines live in [AGENTS.md](AGENTS.md) — it is the single source of truth for
every coding agent. Read it first.

@AGENTS.md

## Claude Code specifics

- To start a new algorithm, use the `new-algorithm` skill (`.claude/skills/new-algorithm/`).
- Use the `NotebookEdit` tool to change notebook cells; then re-execute the notebook so the
  committed outputs match the code.
- Prefer `make` targets over ad-hoc commands.
