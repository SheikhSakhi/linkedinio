---
name: li-research
description: Linkedinio research. Researches the user's market, a topic or an audience the way they would, then writes a dated report and audience language into their workspace. Use for /li-research, "what's happening in my niche", "research <topic> for a post", "what does my audience care about".
---

# Research

Requires a workspace (`linkedinio.yaml`); if missing, offer `/li-onboard`.

1. **Scope.** From the user's words: a topic, an audience, a pillar, or `niche` (default: a scan across all pillars, weighted by the audience mix).
2. **Run in parallel** (one message, two agents):
   - `li-researcher` with the scope → `research/<date>-<scope-slug>.md`
   - `li-audience-miner` for the scope's audience (or the first audience in the mix)
3. **Platform check (monthly).** If `research/platform-notes.md` is missing or older than 30 days, ask `li-researcher` to refresh what LinkedIn rewards now, with sources, into that file. Workspace data beats generic claims.
4. **Report back** in 10 lines max: the 3 strongest openings, the 3 most striking audience phrases, and any fact that changes a pillar.
5. **Offer** to turn the openings into ideas (`/li-ideas --from research/<file>`).
6. Commit `research/` and push.
