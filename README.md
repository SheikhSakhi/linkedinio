# linkedinio

A self-learning LinkedIn content system for **Claude Code**. It interviews you, researches your market and your audience the way you would, generates post ideas scored for being catchy, deep and true (real insight in simple words, never clickbait), writes posts in your voice that make the right readers want to visit your site without asking them to, and learns from every rating, every edit you make and every real result.

**Your content never lives here.** Linkedinio is the engine. Your voice, audiences, drafts and results live in your own (private) repo, the *workspace*. Updating the engine never touches your workspace.

## How it works

```
/li-onboard ─► context/ (your point of view, you, audiences, destination, voice, limits)
                   │
/li-research ─► research/ (market, evidence, the words your audience uses)
                   │
/li-ideas ────► ideas/backlog.md (scored /40, each anchored to a belief in thesis.md)
                   │
/li-post ─────► strategist ─► writer ─► critic ─► draft for you to approve
                   │
you rate / edit / post ─► /li-learn ─► insights/learnings.md ─► every future run reads it
                   │
/li-review (weekly) ─► scores vs your own median, funnel report, next experiment
/li-daily (scheduled) ─► all of the above, delivered as one draft. Never posts.
```

## The pull funnel

The post doesn't ask for the click. It shows enough of something real that the right reader wants the rest, opens your profile, and clicks through from there. Links in the post body lose reach, so by default there are none; the learner can test link placement on your own data. Details: [knowledge/pull-funnel.md](knowledge/pull-funnel.md).

## Catchy and deep, never clickbait

The goal is real understanding in simple words: a hook that stops the right reader, then an insight (the *why*, not just the *what*) they keep even if they never click. Every idea is scored 1-5 on eight criteria ([knowledge/idea-rubric.md](knowledge/idea-rubric.md)): stop power, felt pain, proof, desire bridge, **point of view**, freshness, **insight** and **plain words**. Only 28+/40 gets written, and an idea weak on insight, plain words or point of view is dropped whatever its total.

**Opinion over summary.** Research supplies the topic; your `context/thesis.md` supplies the point. Every idea names the belief it applies, and news posts follow one shape: what happened, your take, back to your point. The critic checks the reading level of every draft. The learner re-weights the criteria from your ratings and results, so "catchy" becomes what works for *your* audience. About 30% of ideas deliberately test something new so the system keeps learning.

## Install

In Claude Code:

```
/plugin marketplace add SheikhSakhi/linkedinio
/plugin install linkedinio@linkedinio
```

Then, inside **your own** repo (create a private one, e.g. `my-linkedin`):

```
/li-onboard
```

Requirements: Claude Code, python3 (standard library only), git.

## Commands

| Command | What it does |
|---|---|
| `/li-onboard` | The interview. Imports what you already have (posts, brand files, site), asks only what's missing, creates your workspace. |
| `/li-research [topic\|audience\|niche]` | News, evidence and debates in your niche; the exact words your audience uses. Sourced, dated reports. |
| `/li-ideas [n] [audience]` | Scored ideas, balanced across your audiences, tuned by what has worked. |
| `/li-post <idea id or words>` | Strategy brief, 5 hooks, 2 versions, critic gates (stop test, full payoff, insight, plain words, voice, AI slop, truth, compliance). |
| `/li-learn` | Rating, your edited final text, or analytics → rules every run reads. |
| `/li-review [profile]` | Weekly scores against your own median, funnel report, one experiment. Profile audit. |
| `/li-daily` | The scheduled run: research, ideas, one finished draft for approval. |

## Agents

| Agent | Job |
|---|---|
| `li-researcher` | Market and topic research with a sourced facts table |
| `li-audience-miner` | Verbatim audience language from public places they talk |
| `li-idea-scout` | Diverge 3x, score, keep the best, explore vs exploit |
| `li-strategist` | One audience, one message, one desire mechanism |
| `li-writer` | Your voice, 5 hooks, 2 versions |
| `li-critic` | PASS or numbered fixes |
| `li-learner` | Ratings, edits and results → rules, hook lab, idea weights, voice |

## Principles

- **Nothing invented.** No made-up numbers, studies, quotes or stories presented as real. Composites are labelled.
- **Never posts for you.** Linkedinio drafts; you post. No scraping, no automation of your account.
- **Your edits teach it most.** Paste back what you actually posted; the learner diffs it against the draft.
- **Regulated fields** (health, finance, law): the critic enforces your `boundaries.md`; you still check every fact before posting.

Workspace layout: [docs/WORKSPACE.md](docs/WORKSPACE.md). Example (fictional): [examples/](examples/). Licence: MIT.
