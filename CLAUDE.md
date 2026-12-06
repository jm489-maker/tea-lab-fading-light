# Instructions for Claude Code

## Prompt log (prompts.md)

Before acting on any prompt in this repo, add an entry to `prompts.md`:

- Number entries in order, continuing from the last entry.
- Each entry has: the date, the tool (Claude Code), the prompt **exactly word for word** (never summarize or reword it), one sentence on what changed, and the commit message used.
- Commit `prompts.md` in the same commit as the code changes.
- **Commit locally only. Never push.** The owner pushes when ready.
- **One exception (prompt 17, 2026-12-05):** for the task of documenting the project and pushing it for the Intro to Python submission, Claude Code may run `git push`, but only after showing the owner `git status` and the list of commits to be pushed, and getting the owner's yes. Outside that task, the never-push rule above still applies.
- Entries for prompts given to other tools (such as Codex) are added by hand by the owner.

## Coursework note

This is a final project for two classes, Useless Machines and Intro to Python. When the animation moves to Python, the Python script is the owner's own work: coach, explain and review, but don't write it for them unless they say their professor allows it.

On 2026-12-05 the owner said their Intro to Python professor allows AI-written code, so Claude Code may write the Python version.
