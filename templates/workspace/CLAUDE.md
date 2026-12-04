# LinkedIn workspace (powered by linkedinio)

This repo is a linkedinio workspace: the owner's context, ideas, drafts and results. The engine lives in the public repo https://github.com/SheikhSakhi/linkedinio. Every session, interactive or scheduled, follows this file.

## 0. Make sure the engine is available
- If the `/li-*` skills are loaded (plugin installed), use them.
- If not (for example a fresh cloud session): `git clone --depth 1 https://github.com/SheikhSakhi/linkedinio /tmp/linkedinio` (skip if present) and set `LINKEDINIO=/tmp/linkedinio`. Then run a skill by reading `$LINKEDINIO/skills/<name>/SKILL.md` and following it; play each agent by reading `$LINKEDINIO/agents/<name>.md`. Everywhere a file says `${CLAUDE_PLUGIN_ROOT}` or `$LINKEDINIO`, use that path.
- `git pull` this repo first: earlier runs saved learnings here.

## 1. Read before anything
`context/thesis.md` (the owner's point of view), all of `context/`, `insights/learnings.md`, then `python3 $LINKEDINIO/scripts/li.py status`.

## 2. What to do
- Scheduled run, or "run today's post": `/li-daily`.
- The owner rates or edits a draft, or says it's posted: `/li-learn`.
- The owner gives feedback on ideas: `li-learner` updates thesis and backlog.
- Everything else: the matching `/li-*` skill.

## 3. Always
- Never post to LinkedIn. Draft only.
- `posts/NEXT.md` always holds the single best ready-to-post draft. Update it whenever a draft passes the critic.
- Commit and push every change before ending the session (containers reset). Push to the branch this session was told to use; if none, the current branch.
- Message the owner with the post text itself, not only a file path.
