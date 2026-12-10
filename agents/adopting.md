# Bringing an older project into the standard

Some projects were started before the standard in `agents/projects.md`, or
under another system. Their files do the same jobs (state, tasks, notes,
decisions) but under other names or in another shape. This module says how
to convert them.
Claude: the `adopt` skill does it step by step.

## The rule

The standard wins. The old files are an earlier version of the standard
files, not a second system to keep alive or to copy.

- Never change the standard, its file names or its formats to match an
  old project.
- Never skip a standard file because the project does not have it yet.
  "There is no `TODO.md`" means "the tasks are somewhere else, or nowhere":
  find them and convert them, or start the file from the template.
- Never keep two copies of the same job, such as an old task list next to
  a new `TODO.md`. One of them goes stale and agents will disagree about
  which one is true.
- Convert by what a file holds, not by what it is called. One old file
  often holds several jobs; split it.

Why it matters: the `wrap` and `archive-project` skills and
`root-todo.py` read the standard files by name and format. A project that
keeps its own shape is invisible to them.

## How to spot an old project

- No `PROJECT.md`, or one without a `State:` line in the standard form.
- No `TODO.md`, or tasks not in the standard format.
- Files that hold state, tasks, plans, notes or logs under other names.
- A `README.md` that holds everything: what the project is, plus status,
  tasks, decisions and a running log.
- A project `CLAUDE.md` (or other agent file) that holds state or tasks
  instead of a thin pointer plus gotchas.

## Where each job goes

| What the old content is | Where it goes in the standard |
|---|---|
| What the project is, how to run it, its files, people, links, standing rules | `README.md` |
| Current status, "where we are", what's next | `PROJECT.md`: the `State:` line and `## Next session` |
| Goal, scope, plan, milestones or stages | `PROJECT.md`: Goal, Scope, `## Phases` |
| Open questions, things waiting on someone | `PROJECT.md`: Open questions (and Waiting in the `State:` line) |
| Accounts, approvals or access the work needs | `PROJECT.md`: Access needed |
| A dated diary or progress log | `PROJECT.md`: Status log |
| Task lists, checklists, backlogs | `TODO.md`, in the standard task format |
| Why something was chosen | `docs/DECISIONS.md` |
| What was built or changed, and how | `docs/BUILD-LOG.md` |
| Steps or commands for jobs that recur | `docs/RUNBOOKS.md` |
| Problems hit and their fixes | `docs/ISSUES.md` |
| Research, findings and their sources | `docs/RESEARCH.md` |
| Notes for agents only | the project `CLAUDE.md`, kept short; state and tasks move out |

Content that fits none of these: ask the user. Do not drop it.

## How to convert

1. Read the standard (`agents/projects.md`) and every text file in the
   project. Skip secrets (`agents/secrets.md`).
2. Write a plan: a table of each old file (or section) and where its
   content goes, plus the standard files to start from the templates. Put
   it in the project folder as `ADOPT-PLAN.md` and show it to the user.
3. Wait for a clear yes. Change nothing before it.
4. Make the standard files from `agents/templates/` and move the content
   in. Keep the wording where it is still true; reshape it only to fit the
   format (task format, `State:` line, dated log entries).
5. Move the old files, unchanged, into `docs/pre-standard/`. Delete them
   only when the user says so.
6. Check: every standard file exists, no `{{` is left, the `State:` line
   and tasks are in the standard form, and the project shows up in the
   root todo. Add the project to the index if it is missing. Run the drop
   check against a copy of the project taken before step 4:
   `~/agents/doc-drop-check.py <copy> <project> --skip docs/pre-standard`.
   Put back or explain every sentence it flags.
   Windows: `py -3 "$HOME\agents\doc-drop-check.py" <copy> <project> --skip docs/pre-standard`.
7. Log the conversion: a Status entry in `PROJECT.md` and an entry in
   `docs/BUILD-LOG.md`. Remove `ADOPT-PLAN.md` or move it into `docs/`.

Do not commit or push unless the user asks.
