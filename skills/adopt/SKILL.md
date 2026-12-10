---
name: adopt
description: Convert a project made before the standard, or under another system, into the standard file set without losing content. Use for /adopt, "bring this project into the standard", "convert this project", or when a project's files don't follow ~/agents/projects.md (no PROJECT.md or TODO.md, a README that holds everything, tasks or status under other names).
---

# Bring a project into the standard

The standard is `~/agents/projects.md`; the conversion rules are in
`~/agents/adopting.md`. Read both first. The standard wins: never adapt it
to the old files, never skip a standard file because it is missing.

1. **Which project.** The folder you were opened in, or the one the user
   names (look in the projects root first: `~/agents/projects-root.txt`,
   default `~/projects`). If it already follows the standard, say so and
   stop.
2. **Read everything.** List the folder and read every text file: README,
   notes, task lists, logs, agent files such as `CLAUDE.md`. Skip secrets
   and `.env` files (`~/agents/secrets.md`). Do not change anything yet.
3. **Write the plan** to `ADOPT-PLAN.md` in the project folder:
   - A table: each old file or section, what it holds, and where it goes
     (use the "Where each job goes" table in `~/agents/adopting.md`).
   - The standard files that will be started from `~/agents/templates/`.
   - Anything that fits nowhere, or that you are unsure about, as a
     question for the user.
   - The draft `State:` line and the first open task.
   - The old files that will move to `docs/pre-standard/`.
4. **Show the plan and stop.** Give the user a short summary and the file
   path, then wait for a clear yes. Answers to your questions are not a yes.
5. **Convert.** On the yes:
   - Copy the whole project folder to a temporary folder first, for the
     check in step 6.
   - Make each missing standard file from its template; fill `{{name}}`
     with the folder name and `{{date}}` with today's date.
   - Move the content in, keeping the wording where it is still true.
     Reshape only to fit the format: tasks into the `TODO.md` format, a
     dated Status log, the `State:` line, dated `docs/` entries.
   - Move the old files, unchanged, into `docs/pre-standard/`. Delete
     nothing. An old file whose name is also a standard file (often
     `README.md`): copy it there first, then rewrite it in place.
6. **Check:**
   - `README.md`, `PROJECT.md`, `TODO.md` and the four `docs/` files exist.
   - No `{{` is left in them.
   - Nothing was lost: run the drop check, and put back or explain every
     sentence it flags:
     `python3 ~/agents/doc-drop-check.py <copy> <project> --skip docs/pre-standard`
     (Windows: `py -3 "$HOME\agents\doc-drop-check.py"` with the same
     arguments).
   - The project appears in the root todo: `python3 ~/agents/root-todo.py -`
     (Windows: `py -3 "$HOME\agents\root-todo.py" -`).
   - It has a line in `INDEX.md` in the projects root; add one if not.
7. **Log and report.** Add a Status entry in `PROJECT.md` and an entry in
   `docs/BUILD-LOG.md` naming what moved where. Move `ADOPT-PLAN.md` into
   `docs/`. Tell the user what changed, the `State:` line and the next task.

Do not commit or push. If the project is a git repo, leave the changes for
the user to review.
