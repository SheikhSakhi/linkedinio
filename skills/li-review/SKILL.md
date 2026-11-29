---
name: li-review
description: Linkedinio weekly review. Scores recent posts against the workspace's own median, reports what works per audience, hook, format and mechanism, checks the funnel (profile visits and site clicks, not just likes), audits the LinkedIn profile on request, and updates learnings. Use for /li-review, "how are my posts doing", "weekly LinkedIn report", "review my profile".
---

# Review

## Weekly report
1. List published posts from 7+ days ago without results in `insights/metrics.csv`; ask the user to paste their analytics for those (show exactly which numbers to copy).
2. Run `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/li.py score` for per-post scores (each post vs the workspace median) and group summaries.
3. Report (one screen):
   - Top and bottom post of the period, and why (hook, mechanism, audience).
   - **Funnel**: profile views and site clicks per 1,000 impressions, by audience. The funnel is the goal; reach is only the top of it.
   - What's winning and losing by hook type, format, mechanism (hooks-lab.md).
   - Audience mix: actual vs target.
   - One experiment for next week.
4. Run `li-learner` with the score output. Commit and push.

## Profile audit (`/li-review profile`)
Ask the user to paste their headline, About, Featured items and custom button text. Check against `context/destination.md` and `knowledge/pull-funnel.md`: does a curious reader who opens the profile immediately see the thing the posts keep pointing at, and a single obvious next step? Return concrete rewrites.
