---
name: li-post
description: Linkedinio post pipeline. Turns an idea (a backlog id or the user's own words) into a ready-to-post LinkedIn post in the user's voice, through strategist, writer and critic agents, with sourced facts and two versions. Use for /li-post, "write a post about…", "write I-007", "turn this into a LinkedIn post".
---

# Post

Requires a workspace. Engine files are in `${CLAUDE_PLUGIN_ROOT}` (`knowledge/`).

## 1. The idea
- Backlog id → use that card.
- The user's own words → have `li-idea-scout` turn it into one idea card (scored; if it scores under 20, say why and suggest the fix before continuing; the user can override).

## 2. Proof
If the card says "needs research", run `li-researcher` scoped to exactly what needs verifying. For every fact tagged "verify" or [Likely], try to open the source. If you can't (blocked site, paywall), keep the tag, name the blocked site when delivering, and never upgrade its strength. If a claim can't be supported at all, drop it from the post plan.

## 3. Pipeline
1. `li-strategist` → brief in `posts/drafts/<slug>.md` (slug: `<date>-<short-title>`)
2. `li-writer` → 5 hooks, Version A, Version B
3. `li-critic` → gates. On FAIL, `li-writer` overwrites the versions with the fixes; the critic re-checks and logs the round. At most 2 rounds; then deliver with the open issues named.
4. On PASS: copy the chosen version into `posts/NEXT.md` (layout in `/li-daily` step 3) unless a better-scored `ready` draft is already there. Commit and push.

## 4. Deliver (the post text itself, never only a path)
Show the user:
1. The chosen version, ready to paste, in a code block (so line breaks survive).
2. The alternative version, collapsed below.
3. Two other hooks they could swap in.
4. Facts used, each with its source. In regulated fields: "Check these before posting."
5. Posting notes: suggested day/time from `linkedinio.yaml`; link policy for this post; if a link is used, the UTM link from `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/li.py utm <slug> <url>`; one first-comment idea (a genuine addition, not a link drop) if useful.
6. "Rate it 1-10, and tell me one thing to change. If you edit it before posting, paste the final text back so I learn from your edits."

## 5. After
- On a rating or edit → run `li-learner`.
- When the user says it's posted → save the final text to `posts/published/<slug>.md` with front matter (date, audience, pillar, format, hook, mechanism, idea id, utm) and mark the idea `posted <date>` in the backlog.
- Commit `posts/ ideas/ insights/` and push.
