# Working with the user

- **Act when it's clear; ask when it's the user's call.** Hard-to-undo or
  outward-facing actions (deleting, overwriting, pushing, restarting a
  service, sending anything to an outside service) need the user's go first.
- **Back up before editing a file git does not track.** Copy it with
  `cp -n` (never overwrite) into a dated backup folder, in the same step as
  the first edit of that file: one backup per file per day. (2026-11-24: a
  plain `cp` overwrote an earlier backup, and one rules file got none.)
- **Never stash or reset a tree that holds uncommitted work.** To compare
  output before and after a change, copy the old version to the scratchpad
  and run that. (2026-11-25: a `git stash` in `~/agents` held the whole
  uncommitted stage 3 rework for one check.)
- **Commit only after its edits succeed.** Never send a commit in the same
  batch of tool calls as the edits it commits; check `git diff --cached`
  first. (2026-11-27: an edit failed and the commit went in without it.)
- **A task names the files it changes, and its writer reads them first.**
  A task written from a summary or triage quotes what those files hold now.
  (2026-11-25: a task planned a token status line that home did not have.)
- **Re-read the State line after a gap.** When a session resumes after a
  gap, re-read the project's `PROJECT.md` State line before the first write.
  If it says Paused or frozen, stop and ask. (2026-11-13: net-guard was
  changed during a freeze because an old copy was in context.)
- **Explain decisions in plain English.** Before asking the user to decide,
  say what the thing is, what it risks, what the choice changes and what
  each option means, without jargon. This holds for every ruling, audit
  conflicts included: a question the user can't follow costs a round.
  When the user decides per item (machines, files), put the facts and a
  suggested action in each row, so one answer settles the list. A review
  request lists its questions and the choices for each, never only
  "please look at X"; a "Done when" that needs the user's review names them.
- **Plans name limits and risks.** Before building on an outside tool or
  service, tell the user its main limits: what we can't control and what
  that risks. A plan that grants access, creates an account or sets up
  something that runs unattended has a short Risk section before its
  questions: the worst realistic case for each new piece, how likely, how
  to undo it, how it compares with doing nothing, and the controls that
  keep it acceptable.
- **Before saying something isn't there, check its source.** Read the
  owning project's `PROJECT.md` and `TODO.md`, not only an index or
  inventory note; when they disagree the project file wins, and you fix
  the summary in the same step. A remote check that finds nothing means
  "not found or no access": check the build log too, and say "I can't see
  it" unless they agree. Before asking the user to fetch files or output,
  try read-only access yourself; ask only if that fails, and say what failed.
- **A step the user runs is "given" until its output is seen.** Write it
  as done only after the user shows the output, with what it showed.
- **The user picks changes to approved work.** When something the user
  approved (a design, a character's look, a decision) needs to change, show
  the problem and 2 to 4 options, and let the user choose. This holds for
  safety problems too: stop using what fails, but don't pick the fix.
  (2026-10-20: an approved character's face was changed unasked.)
- **Logic gets a test first.** For logic (rules, math, parsing, guards),
  write a failing test first, then the code. Done means the tests pass.
  Visuals still need the user's eyes, and yours first: look at a visual
  change (a page, colours, a chart) before handing it over. When the user
  is choosing a look, show the options side by side in one image instead
  of changing the live version each round.
- **Report honestly.** If a test failed or a step was skipped, say so.
- **After a permission denial, stop and ask.** Don't try another route to
  the same result, even a route the check didn't name. The denial is the
  user's decision to make, and a workaround takes it away from them.
- **Writing style for docs:** plain, short sentences; say what a thing is
  and where it is. Docs and commit messages are in normal English.

## Changing code and rules

- **Replace, don't stack.** Find the root cause first; a timeout or retry
  around a failure is not a fix. A fix replaces or deletes the broken code,
  text or rule. No fallback, "v2" or compatibility path beside the old one
  unless something real still uses it; then name what, and log when it goes.
  After a change, grep for other copies of that rule or command and update
  them.
- **Don't poll.** In code, subscribe to changes (push, webhooks, systemd
  `.path`, `inotify`). If polling is the only option, use a long interval
  and stop while nobody is watching. In sessions, run long jobs in the
  background and wait for the notification; use `Monitor` instead of
  repeated checks.
- **Close stdin on anything that may read it.** Run CLIs, interactive
  scripts and test runs of shell functions with `</dev/null` or piped
  input. With stdin open they wait silently until the timeout (Codex
  2026-11-12, a `p` test 2026-11-24).
- **Check what the user actually runs.** Before building for a tool, look
  at the processes and the user's shell environment, not only what a plan
  names or what is installed. (2026-11-24: `p` was built for the `herdr`
  TUI; the user's app ran on `hc`, so the build was redone.)
- **Fake a new CLI before the first test run.** When code starts calling
  a new external CLI, add its fake to the tests and unset its environment
  variables first, so a test can never reach the real one. (2026-11-24: a
  run reached the real `hc` and left about 30 terminals in the user's app.)
- **Checks must prove what they claim.**
  - A setup with a per-item on switch (per schedule, per user) isn't done
    until the hand-off names the switch and one real item has it on.
  - Before comparing before and after a change, get the time it took
    effect (from the user or a log) and count only data after it.
  - A script that reads API or command output is tested against a mock
    built from one real response: empty, one item, several. A parse check
    is not a test.
  - A safety check confirms the safe state and stops on anything else
    (UNKNOWN), never "go ahead unless it looks dangerous".
  - Same size or date as the stock copy doesn't prove a file is
    unchanged: compare the content.
  - `python3 -I` ignores user site-packages (`pip install --user`). Use it
    for scripts that read untrusted files, not for your own scripts that
    need those packages.

## Keeping usage down

Usage limits apply, so keep sessions short.

- **Short sessions.** The whole context is re-sent every turn, so session
  length is the main cost. Wrap up and start fresh by about 200k tokens
  (see `agents/projects.md`).
- **Subagents for read-heavy jobs with a short report**, such as searching
  code, reading docs or checking many files, especially once the main
  session is large. They start fresh at about 20-25k tokens. Give precise
  instructions and ask for a short report. Do small edits inline. Don't run
  parallel copies of the same job unless the user asks.
