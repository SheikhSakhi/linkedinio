---
name: li-daily
description: Linkedinio autonomous run. On a schedule, refreshes research when stale, refills the idea backlog, picks the best idea for today by the audience mix and learnings, writes and checks the post, and delivers it for approval. Never posts. Use when a scheduled task says "run today's LinkedIn post", or the user says /li-daily.
---

# Daily

One finished draft, made without the user, delivered for approval. **Nothing is ever posted by this run.**

## 0. Setup (each run may be a fresh container)
- Find the workspace (`linkedinio.yaml`). `git pull --ff-only` so earlier learnings are present.
- Read `linkedinio.yaml` (cadence, mix, days). If today isn't a posting day and the user didn't ask, only refresh research and ideas, then stop.

## 1. Fuel
- Newest research older than 3 days → `/li-research niche` (scope rotates by pillar so every pillar is fresh within a week).
- Fewer than 10 ideas scored 30+/40 in the backlog → `li-idea-scout` with count 10.

## 2. Pick (rules, in order)
1. Audience: the one most below its target share over the last 14 days of `insights/history.md`.
2. From that audience's ideas, highest score after applying learnings (Do more boosts, Do less blocks).
3. Every 3rd post, prefer a `[test]` idea so the system keeps learning.
4. Never the same hook type or format as the previous post.
Write the pick and its reasons in one paragraph at the top of the draft.

## 3. Make
Run `/li-post` steps 2-4 on the pick.

## 4. Deliver
Same as `/li-post` step 4, prefixed with: "Today's draft for <audience>: <one-line why>". Add 3 backup ideas from the backlog in one line each, in case they don't like this one.

## 5. Learn and save
Ratings, edits and "posted" replies go to `li-learner` (per `/li-post` step 5). Commit and push everything changed: `git add -A research ideas posts insights && git commit -m "li-daily: <slug>" && git push`.

## Scheduling
Ask the user before creating a schedule. Suggested: a scheduled task in their workspace repo on posting days, about 90 minutes before their posting time, with the prompt "Run /li-daily in this workspace."
