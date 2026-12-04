---
name: li-daily
description: Linkedinio autonomous run. On a schedule, refreshes research when stale, refills the idea backlog, picks the best idea for today by audience mix and learnings, writes and checks the post, puts it in posts/NEXT.md, pushes, and messages the owner the post text for approval. Never posts. Use when a scheduled task says "run today's LinkedIn post", or the user says /li-daily.
---

# Daily

One finished draft, made without the owner, delivered for approval. **Nothing is ever posted by this run.**

## 0. Setup (each run may be a fresh container)
- Follow the workspace's `CLAUDE.md` step 0 (engine available, `git pull`).
- Read `linkedinio.yaml`. If today isn't a posting day and the owner didn't ask, only refresh research and ideas (step 1), push, and stop.
- **Idempotent:** if `posts/drafts/` already has a draft dated today, don't make another; re-deliver it (step 4).
- Run `python3 $LINKEDINIO/scripts/li.py status` and keep its output: it decides the audience and shows what's waiting on the owner.

## 1. Fuel
- Newest file in `research/` older than 3 days → `/li-research` (rotate the scope by pillar so each pillar is fresh within a week; on Mondays scan news for a P10 reaction).
- Fewer than 5 ideas at 30+/40 that don't need the owner → `li-idea-scout` with count 8, focused on the audience most behind its mix.

## 2. Pick (rules, in order)
1. Audience: `next audience by mix` from status.
2. Highest score for that audience, after learnings (Do more boosts, Do less blocks), skipping ideas that need the owner's input.
3. Every 3rd post, prefer a `[test]` idea or an untested format/hook in `insights/hooks-lab.md` (keep learning). Alternate explanatory posts with mirror posts (P11 inner voice, P12 contrast) unless learnings say otherwise.
4. Never the same hook type or format as the previous draft.
Write the pick and its reasons in one paragraph at the top of the draft.

## 3. Make
`/li-post` steps 2-4 on the pick. When the critic passes, set the draft's front matter `status: ready` and copy the chosen version into `posts/NEXT.md`:
```
# Next post · <date> · <audience>
<one line: why this, which belief it applies>

<post text exactly as it should be pasted>

---
Facts to check before posting: <claim → source>, or "none"
Draft: posts/drafts/<slug>.md · Alternative version and hooks are there.
Waiting on you: <N drafts to rate> · <ideas needing your input, one line each>
```

## 4. Deliver
- Commit and push: `git add -A && git commit -m "li-daily: <slug>" && git push`.
- Message the owner (in the session; and a push notification if the tool exists): the post text in a code block, the facts to check, then "Rate it 1-10 and tell me one thing to change. Paste your final text when you post it." Add one line listing what's waiting on them (from status), most valuable first.

## 5. Learn
Ratings, edits, "posted" replies and idea feedback go to `li-learner` (see `/li-learn`). Commit and push after every learning.

## Scheduling (ask the owner first)
Two patterns work; pick by where the workspace lives:
- **Persistent session** (recommended for a private workspace): create one long-lived session with the workspace repo attached, and a scheduled task that wakes it on posting days about 90 minutes before the posting time with: "Run /li-daily in the linked workspace. Follow CLAUDE.md."
- **Fresh session per run:** only when the scheduled session can clone the private workspace repo. Prompt: "Clone <workspace repo>, follow its CLAUDE.md, run /li-daily."
