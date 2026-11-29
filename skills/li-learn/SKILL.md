---
name: li-learn
description: Linkedinio learning. Records a rating, comments, the final posted text, or real LinkedIn results for a post, and updates the rules every future run reads. Use when the user rates a post ("6/10, too long"), pastes the version they actually posted, pastes LinkedIn analytics, or says /li-learn.
---

# Learn

1. **Which post?** Match by slug, title, or "the last one" (newest in `posts/drafts/`).
2. **What arrived?**
   - Rating and words → pass to `li-learner`.
   - Final posted text → save to `posts/published/<slug>.md`, then `li-learner` diffs it against the draft.
   - Results (from LinkedIn post analytics: impressions, members reached, reactions, comments, reposts, saves, sends, profile views, followers gained; and website clicks from the UTM link in their site analytics) → append to `insights/metrics.csv` with `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/li.py add-metrics <slug> key=value …`, then run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/li.py score` and pass its output to `li-learner`.
   - Best time to collect results: 7 days after posting. `/li-review` reminds the user.
3. Show the user the learner's changes (one line each).
4. Commit `insights/ posts/ context/voice.md` and push.
