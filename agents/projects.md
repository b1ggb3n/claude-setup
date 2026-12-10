# Project standard

Every project follows this from day one. The docs are written for the user first, in plain English, and
Claude reads the same files. There is no second copy for agents; a project
`CLAUDE.md`, if any, is a thin pointer plus gotchas.

Templates for every file: `~/agents/templates/` (`{{name}}` and `{{date}}`
are filled in by the `new-project` skill).

Projects live in the projects root: the folder named in
`~/agents/projects-root.txt` (default `~/projects`). It also holds:

- `INDEX.md`: the map, one line per project (name and goal) under
  `## Projects`, retired ones under `## Archive`. `new-project` adds the
  line with "goal not set yet"; replace that with the goal once it is set.
- `archive/`: retired projects, moved there by the `archive-project`
  skill, listed in `archive/README.md`. An archived project keeps its
  README (with an `## Archived` section) and `docs/`, with its last
  `PROJECT.md` and `TODO.md` moved unchanged to `docs/final/`.

## The files

| File | What goes in it |
|---|---|
| `README.md` | What it is, how to run or use it, its files, and the stable facts a fresh chat needs: people and their roles, links, standing rules. Stable, no dated log. |
| `PROJECT.md` | `State:` line, Goal, Scope, Phases, Access needed, Open questions, Next session, dated Status log. |
| `TODO.md` | Ordered tasks for the current and next phase (format below). |
| `docs/DECISIONS.md` | What was decided, why, what else was considered. |
| `docs/BUILD-LOG.md` | What was built or changed, and how. |
| `docs/RUNBOOKS.md` | How to do recurring jobs, exact commands. Kept current. |
| `docs/ISSUES.md` | Problems hit and how they were solved. Open ones marked **Open**. |

README "Use" holds the few commands for normal use. A job with several
steps, or one that maintains, updates, repairs or restores the project,
goes in `RUNBOOKS.md`; the README links to it. Stable facts go in the
README; anything that changes with the work (a status, a date, a pending
approval) goes in `PROJECT.md`.

The `docs/` logs use dated entries (`## 2026-10-27: title`), newest last,
append-only: to change an old decision, add a new entry that replaces it.
One small edit is allowed in `ISSUES.md`: when an **Open** issue is solved,
replace the mark with `Solved YYYY-MM-DD` and add the fix. Leave the
original report as it is.
Runbooks are the exception: one section per job, edited in place, with the
date of the last update in its heading. A log with no entries keeps the
template's comment and gets one line under it, `None yet (checked
YYYY-MM-DD).`, written at a phase end or wrap and re-dated at each later
one; the first real entry replaces it.

When one text (a checklist step, a rule, a setting) is kept in several
files, the README gets a "Changing <thing>" section: every copy, the order
to change them, and how to check each one.

## The State line

One line under the title, in this form:

    State: <Label>, <last-touched date>. <current phase and next step>

Labels: **Active**, **Paused**, **Waiting**, **Done**. A finished project
that still runs is `Done (live: <what runs>)`; plain Done means nothing
runs. The root todo lists live projects in their own group. A project the user puts first adds `**Priority: <why>**` after the date; the root todo lists it at the top. For an order, number them: `**Priority 2: <why>**` (no number counts as 1). Paused and Waiting
give a reason in brackets; Waiting names who or what:
`State: Waiting (on the user: router password), 2026-10-27. Phase 2 ...`.
Update it whenever you add a Status entry. Dates are absolute
(`2026-10-27`), never "yesterday".

## TODO.md format

A script builds the root todo from it, so keep this shape:

    - [ ] 7. **Short task title** (owner: user)
      What to do, in enough detail that a fresh chat can do it.
      Done when: a check anyone can run.

- "Done when" must not hang on another project's changing state (its
  task numbers, its live files); name a test or a fixture instead.
- A task written from an audit finding or a summary checks the claim
  against the live system first and quotes what was seen. (2026-11-30: a
  task was built on a finding that had been untrue for weeks.)
- An open decision for the user, in a task or in Next session, is written
  as the question to ask, in plain words: what to look at and the options,
  so it can go to the user as written. (2026-11-30: "your verdict on W45
  and W46" lost the user a round.)
- Owner is `user`, `Claude`, or `user and Claude`.
- When done: tick the box and add the date after the owner:
  `- [x] 7. **Title** (owner: user) Done 2026-10-27.` Keep done tasks of the
  current phase; fold older phases' done tasks into one Status log line.
- Numbers never repeat within a project, so "task 7" stays unambiguous.
  If tasks are ever renumbered, search the projects root for the project's
  name next to "task N", and fix every hit.
- Numbers are whole numbers, or a whole number plus one lowercase letter
  (`14a`) to slot a task in after it. The script skips any other shape and
  warns.
- The first unticked task is "the next step" in the root todo, so the
  current phase and the next one each need at least one open task.

## Where chats run

- Work on a project in its own folder. State lives in `TODO.md` and
  `PROJECT.md`, so a fresh chat there picks up without old history.

## Facts and sources

- Link every outside fact to its source: a URL or a file path, not "the docs".
- Mark a fact you have not checked yourself: `(unverified: <source>)`. Remove
  the mark once it is checked, or correct the fact.
- Research and its sources go in `docs/RESEARCH.md`, made when first needed:
  dated entries with the question, findings, source links and what is
  unverified. Other files link to it and repeat only the conclusion. There
  is no general notes file.

## Access needed

`PROJECT.md` lists what the work will need before it needs it: accounts,
admin roles, keys, approvals, physical access. One line each: what, why,
who grants it, and whether you have it. Write "None known yet." when empty.
A missing item that blocks the next task makes the project Waiting.

## When you change a project

- Re-read `PROJECT.md` and `TODO.md` right before editing them, and
  before stating the next step later in a session: another session may
  have changed them since. Claude: read project docs with the Read tool,
  not `cat`; only Read brings a "changed on disk" notice.
- Tick or add tasks in `TODO.md`; add a dated Status entry and update the
  `State:` line.
- Log decisions, builds, issues and runbook changes in `docs/`.
- Restructuring docs (moving, splitting, merging): back up first, then run
  `~/agents/doc-drop-check.py <backup> <folder>` and put back or explain
  every sentence it flags.
  Windows: `py -3 "$HOME\agents\doc-drop-check.py" <backup> <folder>`.
- A new or changed rule gets its reason in `agents/reasons.md`, with the
  date if a real incident caused it.
- Propose changes to Goal or Scope; don't make them unasked.
- If you add, move or retire something, update `INDEX.md` in the projects
  root.
- Drafts for the user to review go in the project folder, never in a
  session scratchpad: the scratchpad is gone when the session ends.

## Phases and wrap-up

Work goes in phases, so the user never has to remember where things stand
and a long job can stop at any point without losing anything.

- `## Phases` in `PROJECT.md`: one line per phase with a short "done when";
  mark the current one.
- `## Next session`: at most five lines: next step, open decisions, files
  to read first, anything half-done. Replace it at each wrap-up.
  Anything the user passes on (a message, a note for another chat) is
  there in full, or as the path of a file that holds it, never only a
  label.
- At the start of a session, read `PROJECT.md` and `TODO.md` and tell the
  user where things stand and what's next, in a line or two.
- **Wrap up** (Claude: the `/wrap` skill) when a phase ends, when the user
  says "break this up", "new session", "let's stop" or "wrap up", when
  the context alarm fires (session past 200k tokens), or when the user
  agrees a brainstorm's outcome: write it into the docs, wrap, and start
  the build in a new chat. If the user asks to
  stop, say "I'll finish the docs first", then do it.
- Why: a session's whole context is re-sent every turn. One 36-hour session
  reached 737k tokens and used up the 5-hour limit.

## Where everything stands

Use the `status` skill, or run `~/agents/root-todo.py -`: every project's
`State:` line and next task, from the projects root.
