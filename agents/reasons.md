# Why the standard is built this way

Read this when someone asks why, or before changing a rule.

- **README apart from `docs/`:** the README says what is true now and changes rarely; `docs/` holds history and procedures, which grow. Merged, the description gets buried in the log.
- **Four standing files in `docs/`** (`RESEARCH.md` only when needed): each answers one question: why is it like this, what changed, has this broken before, how do I do it. One dated log is harder to scan; one file per entry makes too many files.
- **Append-only logs:** an old entry shows what was known at the time and what was already rejected. Runbooks are edited in place because people follow them, and an outdated step does harm.
- **Use or runbook:** Use is for someone using the project, a runbook for someone keeping it working.
- **Facts in the README:** people, links and standing rules rarely change, and a fresh chat can't guess them.
- **Research inside the project:** two places means two versions of the truth. No notes file, because loose notes hide tasks, decisions and facts.
- **Archived projects keep everything:** a summary drops details, and the folder may not be in git.
- **Status labels:** to see at a glance what is current, on a break or blocked.
- **Separate `TODO.md`:** `PROJECT.md` stays goal and state, and a fresh chat finds its tasks at once.
- **Access needed:** a missing role or approval shows up before it blocks the work.
- **Unverified marks:** an unmarked guess gets repeated as fact.
- **Absolute dates:** "yesterday" is wrong the next day.
- **Folding old done tasks:** the list stays short; the Status log keeps the history.
- **Short, replaced Next session:** it is read at every start, and an old handoff misleads.
- **Goal and Scope need the user's yes:** they define what was agreed.
- **Read tool for project docs:** a chat once offered a task from an outdated copy.
- **Wrap after a brainstorm:** one chat did the brainstorm, the setup and a build step, and neared 200k tokens.
- **`archive-project` is manual only:** it moves a whole project.
- **`new-project` makes no server or git repo:** Claude Code may run only while the PC is on, and the projects root may already be a git repo.
