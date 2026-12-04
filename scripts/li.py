#!/usr/bin/env python3
"""linkedinio helper: exact, deterministic work the agents shouldn't do by hand.

Commands:
  init [dir]                         create a workspace from templates/workspace (never overwrites)
  utm <slug> <url>                   print the URL with UTM tags for one post
  add-metrics <slug> key=value ...   append or update a row in insights/metrics.csv
  score [--json]                     score every post with metrics against the workspace median
  readability <file or text>         reading grade, long sentences and long words (plain-words check)
  status [--json]                    pipeline view: drafts to rate, ideas ready, owner input needed, audience mix

Run from inside a workspace (a folder with linkedinio.yaml) or pass --workspace <dir>.
Standard library only.
"""
from __future__ import annotations

import csv
import json
import re
import shutil
import statistics
import sys
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ENGINE = Path(__file__).resolve().parent.parent
TEMPLATE = ENGINE / "templates" / "workspace"

METRIC_FIELDS = [
    "slug", "collected", "impressions", "reached", "reactions", "comments",
    "reposts", "saves", "sends", "profile_views", "followers", "site_clicks",
]
# Depth signals weigh more than likes (knowledge/platform.md); the funnel is the goal.
ENGAGEMENT_WEIGHTS = {"reactions": 1, "comments": 3, "reposts": 2, "saves": 4, "sends": 4}
FUNNEL_WEIGHTS = {"profile_views": 1, "followers": 2, "site_clicks": 5}
GROUP_KEYS = ["audience", "pillar", "format", "hook", "mechanism"]


def find_workspace(argv: list[str]) -> Path:
    if "--workspace" in argv:
        i = argv.index("--workspace")
        ws = Path(argv[i + 1]).resolve()
        del argv[i:i + 2]
        return ws
    here = Path.cwd().resolve()
    for d in [here, *here.parents]:
        if (d / "linkedinio.yaml").exists():
            return d
    sys.exit("No workspace found (no linkedinio.yaml here or above). Run /li-onboard or `li.py init`.")


def cmd_init(argv: list[str]) -> None:
    target = Path(argv[0] if argv else ".").resolve()
    if (target / ".claude-plugin" / "plugin.json").exists() and (target / "agents").is_dir():
        sys.exit("This looks like the linkedinio engine repo. Your workspace belongs in your own repo.")
    created, kept = [], []
    for src in sorted(TEMPLATE.rglob("*")):
        if src.is_dir():
            continue
        dst = target / src.relative_to(TEMPLATE)
        if dst.exists():
            kept.append(str(dst.relative_to(target)))
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        created.append(str(dst.relative_to(target)))
    print(f"workspace: {target}")
    print(f"created {len(created)} files" + (f", kept {len(kept)} existing" if kept else ""))
    for f in created:
        print(f"  + {f}")


def cmd_utm(argv: list[str]) -> None:
    if len(argv) < 2:
        sys.exit("usage: li.py utm <slug> <url>")
    slug, url = argv[0], argv[1]
    parts = urlsplit(url)
    query = dict(parse_qsl(parts.query))
    query.update({"utm_source": "linkedin", "utm_medium": "organic", "utm_campaign": "linkedinio", "utm_content": slug})
    print(urlunsplit(parts._replace(query=urlencode(query))))


def read_metrics(ws: Path) -> list[dict]:
    path = ws / "insights" / "metrics.csv"
    if not path.exists():
        return []
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def write_metrics(ws: Path, rows: list[dict]) -> None:
    path = ws / "insights" / "metrics.csv"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=METRIC_FIELDS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in METRIC_FIELDS})


def cmd_add_metrics(ws: Path, argv: list[str]) -> None:
    if not argv:
        sys.exit("usage: li.py add-metrics <slug> impressions=1234 comments=12 ...")
    slug, pairs = argv[0], argv[1:]
    new = {"slug": slug, "collected": date.today().isoformat()}
    for p in pairs:
        if "=" not in p:
            sys.exit(f"bad pair: {p} (expected key=value)")
        k, v = p.split("=", 1)
        k = k.strip().lower().replace("-", "_").replace(" ", "_")
        if k not in METRIC_FIELDS:
            sys.exit(f"unknown metric: {k}. Known: {', '.join(METRIC_FIELDS[2:])}")
        v = v.strip().replace(",", "")
        try:
            float(v)
        except ValueError:
            sys.exit(f"not a number: {k}={v}")
        new[k] = v
    rows = read_metrics(ws)
    for r in rows:
        if r["slug"] == slug:
            r.update(new)
            break
    else:
        rows.append(new)
    write_metrics(ws, rows)
    print(f"saved metrics for {slug}")


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    meta = {}
    for line in text.split("\n")[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta


def num(r: dict, k: str) -> float:
    try:
        return float(r.get(k) or 0)
    except ValueError:
        return 0.0


def cmd_score(ws: Path, argv: list[str]) -> None:
    rows = [r for r in read_metrics(ws) if num(r, "impressions") > 0]
    if not rows:
        print("No posts with impressions in insights/metrics.csv yet.")
        return
    meta = {}
    pub = ws / "posts" / "published"
    if pub.is_dir():
        for p in pub.glob("*.md"):
            meta[p.stem] = front_matter(p)

    posts = []
    for r in rows:
        imp = num(r, "impressions")
        eng = sum(w * num(r, k) for k, w in ENGAGEMENT_WEIGHTS.items()) / imp * 1000
        fun = sum(w * num(r, k) for k, w in FUNNEL_WEIGHTS.items()) / imp * 1000
        posts.append({"slug": r["slug"], "impressions": imp, "engagement": eng, "funnel": fun, **{k: meta.get(r["slug"], {}).get(k, "?") for k in GROUP_KEYS}})

    def med(key: str) -> float:
        m = statistics.median(p[key] for p in posts)
        return m if m > 0 else 1e-9

    m_imp, m_eng, m_fun = med("impressions"), med("engagement"), med("funnel")
    for p in posts:
        p["reach_x"] = round(p["impressions"] / m_imp, 2)
        p["engagement_x"] = round(p["engagement"] / m_eng, 2)
        p["funnel_x"] = round(p["funnel"] / m_fun, 2)
        # Funnel is the goal, so it carries the most weight.
        p["score"] = round(0.25 * p["reach_x"] + 0.30 * p["engagement_x"] + 0.45 * p["funnel_x"], 2)
        p["outlier"] = p["score"] >= 2.0

    groups = {}
    for key in GROUP_KEYS:
        buckets: dict[str, list[float]] = {}
        for p in posts:
            buckets.setdefault(p[key], []).append(p["score"])
        groups[key] = {k: {"runs": len(v), "mean_score": round(statistics.mean(v), 2)} for k, v in sorted(buckets.items())}

    out = {"posts": sorted(posts, key=lambda p: -p["score"]), "groups": groups,
           "medians": {"impressions": m_imp, "engagement_per_1k": round(m_eng, 2), "funnel_per_1k": round(m_fun, 2)}}
    if "--json" in argv:
        print(json.dumps(out, indent=2))
        return
    print(f"{len(posts)} posts. Medians: impressions {m_imp:.0f}, engagement/1k {m_eng:.1f}, funnel/1k {m_fun:.2f}")
    print("score = 0.25 reach + 0.30 engagement + 0.45 funnel, each vs workspace median (1.0 = typical)\n")
    print(f"{'score':>6} {'reach':>6} {'eng':>6} {'funnel':>6}  slug  (audience · hook · format · mechanism)")
    for p in out["posts"]:
        flag = " ★" if p["outlier"] else ""
        print(f"{p['score']:>6} {p['reach_x']:>6} {p['engagement_x']:>6} {p['funnel_x']:>6}  {p['slug']}  ({p['audience']} · {p['hook']} · {p['format']} · {p['mechanism']}){flag}")
    for key, g in groups.items():
        print(f"\nby {key}: " + "; ".join(f"{k} {v['mean_score']} ({v['runs']})" for k, v in g.items()))


def syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|[^laeiouy]ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def extract_section(text: str, name: str | None) -> str:
    """The post body only: a named section, else Version A, else Post, else the whole text."""
    sections = {m.group(1).strip().lower(): m.end() for m in re.finditer(r"^##\s+(.+)$", text, flags=re.M)}
    for want in ([name.lower()] if name else ["version a", "post"]):
        key = next((k for k in sections if k.startswith(want)), None)
        if key is not None:
            rest = text[sections[key]:]
            nxt = re.search(r"^##\s", rest, flags=re.M)
            return rest[:nxt.start()] if nxt else rest
    if name:
        sys.exit(f"section not found: {name}")
    return text


def cmd_readability(argv: list[str]) -> None:
    section = None
    if "--section" in argv:
        i = argv.index("--section")
        section = argv[i + 1]
        del argv[i:i + 2]
    if not argv:
        sys.exit("usage: li.py readability <file or text> [--section 'Version A']")
    p = Path(argv[0])
    text = p.read_text(encoding="utf-8") if len(argv) == 1 and p.is_file() else " ".join(argv)
    text = re.sub(r"^---.*?---\s*", "", text, flags=re.S)
    text = extract_section(text, section)
    text = re.sub(r"^#.*$", "", text, flags=re.M)
    text = re.sub(r"```", "", text)
    # Lines inside a paragraph are one flow; a line without end punctuation runs into the next.
    paragraphs = [" ".join(l.strip() for l in para.splitlines() if l.strip()) for para in re.split(r"\n\s*\n", text)]
    sentences = []
    for para in paragraphs:
        sentences += [x.strip() for x in re.split(r"(?<=[.!?])[\"'”’)]*\s+", para) if re.search(r"[A-Za-z]", x)]
    words = re.findall(r"[A-Za-z][A-Za-z'’-]*", " ".join(paragraphs))
    if not words or not sentences:
        sys.exit("no text")
    syl = [syllables(w) for w in words]
    wps = len(words) / len(sentences)
    spw = sum(syl) / len(words)
    grade = 0.39 * wps + 11.8 * spw - 15.59  # Flesch-Kincaid grade level
    long_sent = [x for x in sentences if len(re.findall(r"[A-Za-z]+", x)) > 20]
    hard = sorted({w for w, n in zip(words, syl) if n >= 4 and not w[0].isupper()})
    chars = len("\n".join(l.rstrip() for l in text.strip().splitlines()))
    print(f"grade {grade:.1f} (target <= 8; patients <= 7) · {chars} characters · {len(words)} words · {len(sentences)} sentences · {wps:.1f} words/sentence")
    if long_sent:
        print("sentences over 20 words:")
        for x in long_sent:
            print(f"  - {x}")
    if hard:
        print("long words (4+ syllables), check each is needed or explained: " + ", ".join(hard))


def parse_mix(ws: Path) -> dict[str, float]:
    mix, inside = {}, False
    for line in (ws / "linkedinio.yaml").read_text(encoding="utf-8").splitlines():
        if line.startswith("audience_mix:"):
            inside = True
            continue
        if inside:
            m = re.match(r"^\s+([\w-]+):\s*([0-9.]+)", line)
            if m:
                mix[m.group(1)] = float(m.group(2))
            elif line.strip() and not line.startswith((" ", "\t")):
                break
    return mix


def parse_ideas(ws: Path) -> list[dict]:
    path = ws / "ideas" / "backlog.md"
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8").split("## Used and dropped")[0]
    ideas = []
    for block in re.split(r"^### ", text, flags=re.M)[1:]:
        head = block.splitlines()[0]
        score = re.search(r"=\s*(\d+)\s*/\s*40", block)
        status = re.search(r"- Status:\s*(.+)", block)
        aud = re.search(r"- Audience:\s*([\w-]+)", block)
        st = status.group(1).strip() if status else ""
        ideas.append({"id": head.split(" ")[0], "title": head.split("·", 1)[-1].strip(),
                      "score": int(score.group(1)) if score else 0, "status": st,
                      "audience": aud.group(1) if aud else "?",
                      "needs_owner": "needs" in st.lower() or "hold" in st.lower(),
                      "used": st.startswith(("drafted", "posted", "dropped"))})
    return ideas


def cmd_status(ws: Path, argv: list[str]) -> None:
    drafts, published = [], []
    for folder, bucket in (("drafts", drafts), ("published", published)):
        d = ws / "posts" / folder
        for p in sorted(d.glob("*.md")) if d.is_dir() else []:
            m = front_matter(p)
            bucket.append({"slug": p.stem, "status": m.get("status", "draft" if folder == "drafts" else "posted"),
                           "audience": m.get("audience", "?"), "rating": m.get("rating", "")})
    pub_slugs = {p["slug"] for p in published}
    to_rate = [d for d in drafts if d["slug"] not in pub_slugs and not d["rating"] and d["status"] in ("draft", "ready")]
    ideas = [i for i in parse_ideas(ws) if not i["used"]]
    ready = sorted([i for i in ideas if not i["needs_owner"] and i["score"] >= 30], key=lambda i: -i["score"])
    needs = [i for i in ideas if i["needs_owner"]]
    mix = parse_mix(ws)
    recent = [p for p in published if p["slug"][:10] >= (date.today().fromordinal(date.today().toordinal() - 14)).isoformat()]
    actual = {a: sum(1 for p in recent if p["audience"] == a) / len(recent) if recent else 0.0 for a in mix}
    behind = sorted(mix, key=lambda a: actual[a] - mix[a])
    metrics = {r["slug"] for r in read_metrics(ws)}
    no_results = [p["slug"] for p in published if p["slug"] not in metrics and p["slug"][:10] <= date.today().fromordinal(date.today().toordinal() - 7).isoformat()]
    out = {"drafts_to_rate": to_rate, "ideas_ready": ready, "needs_owner": needs, "published": len(published),
           "published_14d": len(recent), "mix_target": mix, "mix_14d": actual, "next_audience": behind[0] if behind else None,
           "results_due": no_results}
    if "--json" in argv:
        print(json.dumps(out, indent=2))
        return
    print(f"published: {len(published)} total, {len(recent)} in 14 days · next audience by mix: {out['next_audience']}")
    print("mix 14d vs target: " + ", ".join(f"{a} {actual[a]:.0%}/{mix[a]:.0%}" for a in mix))
    print(f"\ndrafts waiting for your rating ({len(to_rate)}):")
    for d in to_rate:
        print(f"  - {d['slug']} ({d['audience']})")
    print(f"\nideas ready to write, 30+/40 ({len(ready)}):")
    for i in ready[:8]:
        print(f"  - {i['id']} {i['score']}/40 {i['audience']}: {i['title']}")
    print(f"\nneed your input ({len(needs)}):")
    for i in needs:
        print(f"  - {i['id']} {i['audience']}: {i['status']}")
    if no_results:
        print("\nresults due (posted 7+ days ago, no metrics): " + ", ".join(no_results))


def main() -> None:
    argv = sys.argv[1:]
    if "--workspace" in argv and argv.index("--workspace") == 0 and len(argv) > 2:
        argv = argv[2:3] + argv[0:2] + argv[3:]  # allow `li.py --workspace DIR <command> ...`
    if not argv or argv[0] in {"-h", "--help", "help"}:
        print(__doc__)
        return
    cmd, rest = argv[0], argv[1:]
    if cmd == "init":
        cmd_init(rest)
    elif cmd == "utm":
        cmd_utm(rest)
    elif cmd == "add-metrics":
        ws = find_workspace(rest)
        cmd_add_metrics(ws, rest)
    elif cmd == "status":
        ws = find_workspace(rest)
        cmd_status(ws, rest)
    elif cmd == "readability":
        cmd_readability(rest)
    elif cmd == "score":
        ws = find_workspace(rest)
        cmd_score(ws, rest)
    else:
        sys.exit(f"unknown command: {cmd}\n{__doc__}")


if __name__ == "__main__":
    main()
