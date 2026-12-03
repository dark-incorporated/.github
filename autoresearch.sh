#!/usr/bin/env bash
# Scores the /dark-inc-feature-research --exhaustive run on "diminutive UI design in game editor"
# against the command's own deliverable spec (.omp/commands/dark-inc-feature-research.md §1, §9-§11)
# and the guide skill (.omp/skills/dark-inc-research-guide/SKILL.md).
#
# Offline and deterministic: it reads the document, the guide, the README line, figures.json and the
# cite ledger, and runs `art/guide_figure.py --check`. It never calls home-still or the network.
#
# The cite ledger is ground truth for quotations and for "read": one JSON object per line,
#   {"store": ..., "doc_id": ..., "quote": ..., "ok": true|false, ...}
# appended only from home-still `cite` responses. It lives outside the repository so a
# discarded run cannot revert facts about the corpus.
#
# RESEARCH_STEM overrides the document stem (used to validate the parser on older documents).
set -euo pipefail
cd "$(dirname "$0")"

STEM="${RESEARCH_STEM:-2026-11-29-diminutive-ui-design-in-game-editor}"
SLUG="${STEM#????-??-??-}"
LEDGER="${RESEARCH_CITE_LEDGER:-${XDG_STATE_HOME:-$HOME/.local/state}/dark-inc-research/$SLUG/cites.jsonl}"

FIG_CHECK=missing
SPEC="docs/research/media/$STEM/figures.json"
if [[ -f "$SPEC" ]]; then
  if python3 art/guide_figure.py "$SPEC" --check >/dev/null 2>&1; then FIG_CHECK=pass; else FIG_CHECK=fail; fi
fi

python3 - "$STEM" "$LEDGER" "$FIG_CHECK" <<'PY'
import json, os, re, sys

stem, ledger_path, fig_check = sys.argv[1:4]
doc_path = f"docs/research/{stem}.md"
guide_path = f"docs/research/{stem}.guide.md"
spec_path = f"docs/research/media/{stem}/figures.json"

metrics = {}
def emit(name, value):
    metrics[name] = value

def clamp(x):
    return max(0.0, min(1.0, x))

def norm(s):
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u2018", "'").replace("\u2019", "'")
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u2026", "...")
    s = re.sub(r"\s+", " ", s).strip().strip(".,;:").lower()
    return s

# ---- cite ledger -------------------------------------------------------------------------
verified_quotes, verified_docs = set(), set()
if os.path.exists(ledger_path):
    for line in open(ledger_path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        if rec.get("ok") is True:
            verified_quotes.add((rec["doc_id"], norm(rec["quote"])))
            verified_docs.add(rec["doc_id"])
emit("ledger_verified", len(verified_quotes))

if not os.path.exists(doc_path):
    emit("research_score", 0.0)
    for k, v in metrics.items():
        print(f"METRIC {k}={v}")
    sys.exit(0)

text = open(doc_path, encoding="utf-8").read()
lines = text.splitlines()

# ---- sections ----------------------------------------------------------------------------
def sections(lines):
    out, name, buf = {}, "_head", []
    order = []
    for ln in lines:
        m = re.match(r"^## (.+?)\s*$", ln)
        if m:
            out[name] = buf
            name, buf = m.group(1), []
            order.append(name)
        else:
            buf.append(ln)
    out[name] = buf
    return out, order

secs, order = sections(lines)
def sec(name):
    return "\n".join(secs.get(name, []))

REQ = ["The question", "Sources", "What the sources say", "The Dark Factory today", "Ideas",
       "Dropped ideas", "Guidance this contradicts", "Alternatives and what would decide them",
       "Method and limits"]

# ---- A. structure (15) -------------------------------------------------------------------
head = "\n".join(lines[:12])
a1 = 1.0 if (lines and lines[0].startswith("# ") and re.search(
    r"Written \d{4}-\d{2}-\d{2} at \.github commit [0-9a-f]{7,40}\. \*\*Status: findings and proposals, not a decision\.\*\* Adopted through",
    head)) else 0.0
a2 = (("--exhaustive" in head) + bool(re.search(r"syntheses.{0,40}`[0-9a-f]{8}-[a-z0-9-]+`", head))
      + bool(re.search(rf"Guide: \[{re.escape(stem)}\.guide\.md\]\({re.escape(stem)}\.guide\.md\)", head))) / 3
pos = [order.index(r) for r in REQ if r in order]
lis = []
for p in pos:  # longest increasing subsequence of the required headings' positions
    i = next((k for k, v in enumerate(lis) if v >= p), None)
    if i is None:
        lis.append(p)
    else:
        lis[i] = p
a3 = len(lis) / len(REQ)

in_code, prose, wraps = False, 0, 0
for i, ln in enumerate(lines):
    if ln.startswith("```"):
        in_code = not in_code
        continue
    if in_code or not ln.strip() or ln.lstrip().startswith(("|", "#", "<")):
        continue
    prose += 1
    nxt = lines[i + 1] if i + 1 < len(lines) else ""
    if (not re.search(r"[.!?:;)|*`\"\u201d>\]]\s*$", ln) and nxt.strip()
            and re.match(r"^\s*[a-z]", nxt) and not re.match(r"^\s*([-*]|\d+\.)\s", nxt)):
        wraps += 1
a4 = clamp(1 - 10 * wraps / max(prose, 1))

unquoted = re.sub(r"(\"[^\"\n]*\"|\u201c[^\u201d\n]*\u201d)", "", text)
retired = len(re.findall(r"bevy-coven|\b[Cc]oven\b|[Gg]rimoire|[Cc]auldron|\b[Tt]he Familiar\b", unquoted))
a5 = 1.0 if retired == 0 else 0.0
A = 3 * a1 + 2 * a2 + 6 * a3 + 2 * a4 + 2 * a5
emit("retired_names", retired)
emit("hard_wraps", wraps)

# ---- B. sources (25) ---------------------------------------------------------------------
def kind_of(k):
    k = k.lower()
    for name, keys in [("patent", ["patent"]), ("standard", ["standard", "spec", "iso ", "w3c", "wcag"]),
                       ("thesis", ["thesis", "dissertation"]), ("book", ["book", "chapter"]),
                       ("talk", ["talk", "video", "transcript", "slides", "presentation", "gdc"]),
                       ("code", ["code", "source", "repo"]),
                       ("forum", ["forum", "reddit", "hacker news", "thread", "post"]),
                       ("paper", ["paper", "article", "preprint", "proceedings"]),
                       ("web", ["web", "doc", "vendor", "blog", "page", "manual", "guide", "issue"])]:
        if any(x in k for x in keys):
            return name
    return "other"

rows = []
cols = None
for ln in secs.get("Sources", []):
    if not ln.startswith("|"):
        cols = None if not ln.strip() else cols
        continue
    cells = [c.strip() for c in ln.strip().strip("|").split("|")]
    low = [c.lower() for c in cells]
    if "confidence" in low:
        cols = {name: low.index(name) for name in low}
        continue
    if cols is None or set(ln.replace("|", "").strip()) <= set("-: "):
        continue
    get = lambda key: next((cells[i] for n, i in cols.items() if n.startswith(key) and i < len(cells)), "")
    rows.append({"kind": kind_of(get("kind")), "where": get("where"),
                 "conf": get("confidence").strip("* ").lower(), "rel": get("relevance")})

def verified_read(r):
    if r["conf"] != "read":
        return False
    if r["kind"] == "code" and re.search(r"https?://\S*(github|gitlab|codeberg)\S*(/blob/|/tree/|/commit/|@)[0-9a-f]{7,40}", r["where"]):
        return True
    return any(i in verified_docs for i in re.findall(r"`([^`]+)`", r["where"]))

n_read = sum(r["conf"] == "read" for r in rows)
n_vread = sum(verified_read(r) for r in rows)
kinds = {r["kind"] for r in rows if r["conf"] in ("read", "reported") and r["kind"] != "other"}
b1 = clamp(n_vread / 60)
b2 = clamp(len(kinds) / 7)
good_rows = sum(bool(re.search(r"`[^`]+`|https?://|10\.\d{4}", r["where"]))
                and bool(re.match(r"^RQ\d", r["rel"])) and len(r["rel"].split()) <= 20 for r in rows)
b3 = good_rows / len(rows) if rows else 0.0
fp = [r for r in rows if r["kind"] in ("forum", "patent")]
b4 = (1 - sum(r["conf"] == "read" for r in fp) / len(fp)) if fp else (1.0 if rows else 0.0)
src = sec("Sources")
b5 = (("Acquired, not yet read" in src) + ("Could not obtain" in src)) / 2
meth = sec("Method and limits")
b6 = (0.5 * bool(re.search(r"[Ss]top reason.{0,80}(saturation|cap|ceiling)", meth))
      + 0.25 * bool(re.search(r"[Pp]rovider", meth) and re.search(r"quer", meth))
      + 0.25 * bool(re.search(r"fail|refus|error|rate-limit", meth)))
B = 12 * b1 + 4 * b2 + 3 * b3 + 2 * b4 + 2 * b5 + 2 * b6
emit("sources_rows", len(rows))
emit("sources_read", n_read)
emit("sources_read_verified", n_vread)
emit("source_kinds", len(kinds))

# ---- C. evidence (20) --------------------------------------------------------------------
QUOTE = re.compile(r"(?:\"|\u201c)([^\"\u201d\n]{12,}?)(?:\"|\u201d)\s*\(([^`\n]*?)`([^`\n]+)`")
def quotes(s):
    return [(m.group(3), norm(m.group(1))) for m in QUOTE.finditer(s)]
q_all = quotes(text)
q_say = quotes(sec("What the sources say"))
v_all = sum(q in verified_quotes for q in q_all)
v_say = sum(q in verified_quotes for q in q_say)
c1 = clamp(v_say / 50)
c2 = v_all / len(q_all) if q_all else 0.0
items, cur = [], None
for ln in secs.get("What the sources say", []):
    if re.match(r"^\s*([-*]|\d+\.)\s", ln):
        cur = [ln]
        items.append(cur)
    elif cur is not None and ln.startswith("  ") and ln.strip():
        cur.append(ln)
    else:
        cur = None
labelled = sum(bool(re.search(r"measured|reasoned|reported", " ".join(it), re.I)) for it in items)
c3 = labelled / len(items) if items else 0.0
C = 10 * c1 + 6 * c2 + 4 * c3
emit("quotes_total", len(q_all))
emit("quotes_verified", v_all)
emit("claims_labelled_pct", round(100 * c3, 1))

# ---- D. ideas (25) -----------------------------------------------------------------------
ideas_sec = secs.get("Ideas", [])
ideas, cur = [], None
for ln in ideas_sec:
    m = re.match(r"^### I(\d+)\. (.+)", ln)
    if m:
        cur = {"n": int(m.group(1)), "body": []}
        ideas.append(cur)
    elif cur is not None:
        cur["body"].append(ln)
table = {}
for ln in ideas_sec:
    cells = [c.strip() for c in ln.strip().strip("|").split("|")] if ln.startswith("|") else []
    if cells and re.fullmatch(r"I\d+", cells[0]) and len(cells) >= 8:
        nums = cells[-6:]
        if all(re.fullmatch(r"\d+", c) for c in nums):
            table[int(cells[0][1:])] = [int(c) for c in nums]
REC = re.compile(r"\*\*Recommended \(owner, \d{4}-\d{2}-\d{2}\)\.?\*\*")
fields = [r"\*\*Problem", r"\*\*Mechanism", r"\*\*Sketch", r"\*\*Why new", r"\*\*Test", r"\*\*Critic",
          r"Owner's annotation"]
complete = []
recommended = []
for idea in ideas:
    body = "\n".join(idea["body"])
    got = sum(bool(re.search(f, body)) for f in fields)
    got += bool(re.search(r"Prior art.*https?://", body, re.S))
    sc = table.get(idea["n"])
    got += bool(sc and all(1 <= x <= 5 for x in sc[:5]) and sum(sc[:5]) == sc[5])
    complete.append(got / (len(fields) + 2))
    if REC.search(body):
        recommended.append(idea["n"])
d1 = clamp(len(ideas) / 6)
d2 = sum(complete) / len(complete) if complete else 0.0
k = len(recommended)
d3 = (min(k, 5) / 5) if k <= 10 else 0.5
seq = [table[i["n"]] for i in ideas if i["n"] in table]
if len(seq) >= 2:
    ok = sum(a[5] > b[5] or (a[5] == b[5] and a[0] >= b[0]) for a, b in zip(seq, seq[1:]))
    d4 = ok / (len(seq) - 1)
else:
    d4 = 1.0 if seq else 0.0
drop = [ln for ln in secs.get("Dropped ideas", [])
        if (ln.startswith("|") and not set(ln.replace("|", "").strip()) <= set("-: ") and "Why dropped" not in ln)
        or re.match(r"^\s*-\s+\S", ln)]
d5 = clamp(len(drop) / 3)
alt = sec("Alternatives and what would decide them")
d6 = (sum(bool(re.search(rf"\bI{n}\b", alt)) for n in recommended) / k) if k else 0.0
D = 5 * d1 + 8 * d2 + 3 * d3 + 3 * d4 + 3 * d5 + 3 * d6
emit("ideas", len(ideas))
emit("ideas_recommended", k)
emit("idea_completeness_pct", round(100 * d2, 1))

# ---- E. contradictions (5) ---------------------------------------------------------------
g = sec("Guidance this contradicts")
hits = len(re.findall(r"`[\w./-]+:\d+(?:-\d+)?`", g))
none_found = "None found" in g and len([l for l in g.splitlines() if l.strip()]) >= 3
e1 = 1.0 if none_found else clamp(hits / 3)
E = 5 * e1

# ---- F. guide (10) -----------------------------------------------------------------------
f1 = 0.0
readme = open("docs/research/README.md", encoding="utf-8").read()
m = re.search(rf"^- \[`{re.escape(stem)}\.md`\]\({re.escape(stem)}\.md\): .+\. \*\*Findings and proposals\*\*; (\d+) ideas, (\d+) recommended; \[guide\]\({re.escape(stem)}\.guide\.md\)\.$",
              readme, re.M)
f1 += 1.0 if (m and int(m.group(1)) == len(ideas) and int(m.group(2)) == k) else 0.0
f2 = f3 = 0.0
if os.path.exists(guide_path):
    f1 += 1.0
    gt = open(guide_path, encoding="utf-8").read()
    kinds_g = {"mermaid": "```mermaid" in gt, "svg": bool(re.search(r"\.svg\"", gt))}
    if os.path.exists(spec_path):
        figs = json.load(open(spec_path))["figures"]
        kinds_g["still"] = any(f.get("kind") == "still" for f in figs)
        kinds_g["concept"] = any(f.get("kind") == "concept" for f in figs)
    f2 = 2.0 * (fig_check == "pass") + 1.0 * (sum(kinds_g.values()) / 4)
    # The guide skill's own measurement (SKILL.md, "Writing for a decision").
    t = gt.split("\n## Sources")[0]
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    keep = [l for l in t.splitlines() if l.strip() and not re.match(r"\s*(<|\*[^*]|\||#)", l)]
    s = [x for l in keep for x in re.split(r"(?<=[.!?])\s+", re.sub(r"`[^`]*`", "X", l)) if len(x.split()) > 2]
    n = [len(x.split()) for x in s] or [0]
    words = len(" ".join(keep).split())
    mean = sum(n) / len(n)
    over = 100 * sum(x > 25 for x in n) / len(n)
    refs = [l for l in keep if re.search(r"`[^`]*\.(rs|py|md|toml|json):\d|\b[0-9a-f]{8}\b", l)]
    w_ok = 1.0 if 1200 <= words <= 2000 else (words / 1200 if words < 1200 else 2000 / words)
    f3 = 5 * (w_ok + (1.0 if mean < 20 else clamp((30 - mean) / 10)) + (1.0 if over <= 15 else clamp(1 - (over - 15) / 35))
              + (0.0 if refs else 1.0) + ("## What you are deciding" in gt)) / 5
    emit("guide_words", words)
    emit("guide_mean_sentence", round(mean, 1))
F = f1 + f2 + f3
emit("figure_check_pass", int(fig_check == "pass"))

for name, v in [("A_structure", A), ("B_sources", B), ("C_evidence", C), ("D_ideas", D), ("E_guidance", E), ("F_guide", F)]:
    emit(name, round(v, 2))
score = round(A + B + C + D + E + F, 2)
print(f"METRIC research_score={score}")
for k2, v in metrics.items():
    print(f"METRIC {k2}={v}")
PY
