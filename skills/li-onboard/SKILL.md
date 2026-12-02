---
name: li-onboard
description: Linkedinio onboarding. Interviews the user about who they are, their audiences, where they want readers to go, their voice and their limits, then creates their workspace (context files, settings, empty memory) in their own repo. Use when the user says /li-onboard, "set up linkedinio", "interview me", or when another li- skill finds no linkedinio.yaml. Also re-runs a single section ("update my audiences").
---

# Onboard: the interview

The goal is a workspace good enough that the first post sounds like the user and speaks to a real reader. Aim for 20-30 minutes. Ask in rounds; never dump all questions at once.

## 0. Where

- The workspace is the user's own repo, **never the linkedinio repo**. If the current folder is the linkedinio checkout, ask which repo to use.
- If `linkedinio.yaml` exists, ask whether to update a section or start over (never overwrite silently).
- Create the structure: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/li.py init .` (or copy `templates/workspace/` from the linkedinio checkout).

## 1. Import first (saves most of the interview)

Ask: "Do you have anything I can read first?" Accept any of: a brand or voice file (e.g. from another content tool), their LinkedIn About text, 5-10 posts they've written that sound like them (pasted), their website URL, a pitch deck or one-pager. Read everything, then only ask about what's still missing. Quote back what you understood and let them correct it.

## 2. The rounds

Ask 3-5 questions per round. Follow up on vague answers with "give me an example".

**Round A: You and your credibility** → `context/profile.md`
- What do you do, and why should a stranger believe you about it? (titles, years, results, numbers they're allowed to share)
- What have you built, done or seen that almost nobody else in your field has?
- What should people associate with your name after 6 months of posts?

**Round B: Audiences** (repeat per audience; push for at most 4) → `context/audiences.md`
- Who exactly reads this? Describe one real person: their job or situation, their week, their worst day.
- What do they believe now that you think is wrong or incomplete?
- What are they tired of hearing?
- What do they secretly want that they'd never type into a search bar?
- When they land on your site, what should make them think "this is for me"?
- What must they never feel from your posts (sold to, talked down to, scared)?
- Which audience comes first, and what share of posts should each get?

**Round B2: Your point of view** → `context/thesis.md` (the most important file)
- What do you believe about your field that most people in it don't? Push for 3-7 beliefs, each one line.
- What is the problem you focus on? What is *not* your point (things you can mention but never lead with)?
- When news drops in your market, what's your usual take? Pick two recent examples and get their real opinion.
- Read back each belief in one plain sentence and ask "would you say it like that?"

**Round C: Destination and "the food"** → `context/destination.md`
- Where should interested readers end up (URL, page per audience)?
- What will they see there that the post made them want? If the answer is "a generic homepage", say plainly that this is the weakest link in the funnel and note it as a to-do.
- Explain the pull funnel in two lines (post → profile → destination; no direct asks by default) and ask whether they ever want a link in a post. Record the answer as `link_policy`.
- Is the LinkedIn profile ready (headline, Featured, custom button)? Offer `/li-review profile` later.

**Round D: Voice** → `context/voice.md`
- From the pasted posts, extract: sentence length, rhythm, words they use, words they never use, how they open, how they end, punctuation habits, emoji, formality, humour. Show the extract and ask "what's wrong with this?"
- Ask for 2 lines that sound exactly like them, and 2 that would make them cringe.

**Round E: Pillars and limits** → `context/pillars.md`, `context/boundaries.md`
- 3-5 topics per audience they can talk about for a year.
- Regulated field? (health, finance, legal) Then: no individual advice, sourcing rules, consent for real stories, how company claims are attributed, what they never say about competitors.
- Topics, people or companies to never mention.

**Round F: Rhythm** → `linkedinio.yaml`
- Posts per week, preferred days and time zone, language(s), how much time they'll spend reviewing (this decides how many versions to deliver).

## 3. Seed the memory

- Run `li-audience-miner` once for the first audience, so the first ideas use real reader language.
- Write `insights/learnings.md` with their stated preferences under **User preferences** (these are rules from day one).
- Commit: `git add -A linkedinio.yaml context research insights ideas posts && git commit -m "linkedinio: onboard"` and push if a remote exists.

## 4. Close

Show a one-screen summary: audiences with their mix, the destination per audience, the voice in one line, the 3 biggest gaps (e.g. "no proof points with numbers", "homepage doesn't show the product"). Offer the next step: `/li-ideas` for the first batch.
