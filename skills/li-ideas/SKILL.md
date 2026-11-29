---
name: li-ideas
description: Linkedinio idea engine. Generates catchy, true post ideas scored against an explicit rubric (stop power, felt pain, proof, desire bridge, only-you, freshness), balanced across the user's audiences and tuned by what has worked. Use for /li-ideas, "give me post ideas", "what should I post", "ideas for <audience>".
---

# Ideas

Requires a workspace. Arguments (optional): a count (default 10), an audience or pillar, `--from <research file>`, `--fresh` (research first).

1. **Freshness.** If the newest `research/` file is older than 7 days, or `--fresh` is given, run `/li-research niche` first (or the given audience/pillar). Ideas built on stale research are generic.
2. **Generate.** Run `li-idea-scout` with the count, focus and research file. It diverges 3x, scores, and keeps only 28+/40 with Insight and Plain words at 3+.
3. **Show** the user a ranked list, one line each: `id · audience · hook draft · score · [test]`. Then the top 3 in full, with why they'd work and what proof each needs.
4. **Ask** which to write ("write I-004", "write the top 2"), which to drop and why. A dropped idea with a reason is a learning: pass "dropped: <reason>" to `li-learner`.
5. Commit `ideas/backlog.md` and push.

The backlog should always have at least 10 ideas scored 30+/40. When it runs below that, `/li-daily` refills it automatically.
