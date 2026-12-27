<!-- git-workflow: v1 -->
## Git workflow
- forge: github                # github | gitlab
- status: fork-submodule       # production | development | fork-submodule
- origin: this fork            # writable: push work branches here, open MRs/PRs here
- upstream: none (stripped snapshot)  # documentation only — the repo this fork was cut from
  # (e.g. https://github.com/nervosnetwork/merkle-tree.git). No clone carries an
  # `upstream` git remote; agents never fetch or push it.
  # If no live upstream exists: "none (stripped snapshot)".
- default branch: main         # protected — never push directly
  # (branch-model change 2026-12-27, human decision: the stardome-stripped
  # integration branch was retired; PRs #13/#14/#15 already squash-merged into
  # main. main is the single integration branch.)
- submodules are checked out DETACHED at the pinned commit: never commit on a detached
  HEAD — always spin the work branch from origin/main first
- one unit of work = one short-lived branch, spun from origin/main:
  - feat/<short-descriptive-name>   # features; OpenSpec change ⇒ feat/<change-id>
  - bug/<short-descriptive-name>    # bug fixes
- merge back: squash PR into main, then delete the work branch
- consumption: the parent repo bumps the submodule pointer to the merged commit —
  do not merge the submodule branch inside the parent
- NEVER:
  - push directly to a protected branch (incl. upstream main/master)
  - force-push a protected branch
  - reuse an already-merged branch
  - commit directly into main/master/dev