# The workspace contract

Linkedinio is the engine. **Your workspace is your own repo** (private is recommended). The engine keeps no state: every skill and agent reads and writes only the files below, in the workspace it was run from. Never put a workspace inside the linkedinio repo.

A folder is a workspace when it has `linkedinio.yaml` at its root. Skills look in the current directory, then the git root. If none is found, they offer `/li-onboard`.

```
<your-repo>/
├── CLAUDE.md                  runbook every session follows (loads the engine even without the plugin)
├── .claude/settings.json      installs the linkedinio plugin for this repo
├── linkedinio.yaml            settings: name, language, cadence, audience mix, link policy, engine version
├── context/                   written by /li-onboard, refined by the learner; every agent reads it
│   ├── thesis.md              your point of view: the beliefs every post returns to (most important file)
│   ├── profile.md             who you are, credibility, proof points (true, as written)
│   ├── audiences.md           one section per audience: pains, life, words they use, current belief,
│   │                          belief to shift, what makes them want to click, what they must never feel
│   ├── destination.md         where clicks go and "the food": what each audience sees when it lands
│   ├── voice.md               how you sound: Do / Don't / Sounds right / Sounds wrong, LinkedIn form rules
│   ├── pillars.md             content pillars per audience, with the mix
│   ├── boundaries.md          compliance, consent, claims, topics to avoid
│   └── voice-*.md             optional extra voices (e.g. voice-captions.md); the writer reads all of them
├── research/
│   ├── YYYY-MM-DD-<topic>.md  research reports with sources
│   ├── audience-language.md   verbatim phrases mined from where the audience talks (grows over time)
│   └── watchlist.md           creators and outlets worth tracking (public, no scraping)
├── ideas/
│   └── backlog.md             scored ideas (the idea engine writes here; used ideas are marked)
├── posts/
│   ├── NEXT.md                always the single best ready-to-post draft (what the owner opens first)
│   ├── drafts/<slug>.md       front matter status: draft → ready → posted | rejected; brief + versions + critic
│   └── published/<slug>.md    the final text as posted, date, audience, pillar, hook type, UTM link
└── insights/
    ├── history.md             one row per post: rating, your edits, results
    ├── metrics.csv            real results per post (pasted or exported from LinkedIn analytics)
    ├── learnings.md           rules every run reads first (Do more / Do less / Preferences / Open questions)
    └── hooks-lab.md           hook and format types: runs, mean rating, mean score, status
```

## Rules for the engine

1. **Opinion over summary.** Research supplies the topic; `context/thesis.md` supplies the point. Every idea and post names the belief it applies.
2. **Read before writing.** Every agent reads `context/*`, `insights/learnings.md`, and the relevant part of `ideas/backlog.md` before producing anything.
3. **Nothing invented.** No made-up numbers, studies, quotes, or patient or customer stories presented as real. Composite or illustrative stories are labelled as such in the post.
4. **Never posts.** Linkedinio drafts. You post. (LinkedIn's terms restrict automation on personal profiles; scraping is out.)
5. **Memory lives in git.** Cloud containers reset. Each skill ends by committing the workspace files it changed.
6. **Your edits and idea feedback are data.** When you change a draft before posting, the published text is saved and the learner compares it with the draft.
