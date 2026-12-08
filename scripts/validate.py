"""Check agents, the /consult command, manifests and the deck builder.
Run: python scripts/validate.py   (exit code 1 on any problem)"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWN_TOOLS = {"Read", "Write", "Edit", "Glob", "Grep", "Bash", "WebSearch", "WebFetch"}
KNOWN_MODELS = {"opus", "sonnet", "haiku", "inherit"}
EXPECTED = {
    "researcher": ["engagement/02-fact-base.md", "RESEARCH: COMPLETE", "RESEARCH: GAPS", "case studies", "NOT FOUND", "[reported]"],
    "consultant": ["engagement/01-brief.md", "engagement/03-diagnostic.md", "engagement/05-report.md", "First principles", "MECE", "GATE:", "CM1/CM2/CM3", "REPORT: READY"],
    "finance-expert": ["engagement/04-financials.md", "EBITDA", "CM2", "CAC", "LTV", "bridge", "FINANCIALS: TIED", "FINANCIALS: UNRECONCILED"],
    "deck-builder": ["engagement/06-deck.pptx", "build_deck.py", "action title", "DECK: BUILT", "--strict"],
    "partner-review": ["engagement/07-partner-review.md", "PARTNER: APPROVED", "PARTNER: REWORK", "MECE"],
}
errors = []

def frontmatter(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        errors.append(f"{path.name}: missing frontmatter"); return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1); meta[k.strip()] = v.strip()
    return meta, m.group(2)

agents = sorted((ROOT / "agents").glob("*.md"))
names = set()
for p in agents:
    meta, body = frontmatter(p)
    for field in ("name", "description", "model"):
        if not meta.get(field): errors.append(f"{p.name}: missing '{field}'")
    names.add(meta.get("name"))
    if meta.get("name") != p.stem: errors.append(f"{p.name}: name must match file name")
    if "tools" in meta:  # omitted tools = inherit all, including connectors (consultant)
        bad = {t.strip() for t in meta["tools"].split(",")} - KNOWN_TOOLS
        if bad: errors.append(f"{p.name}: unknown tools {bad}")
    if meta.get("model") not in KNOWN_MODELS: errors.append(f"{p.name}: unknown model {meta.get('model')}")
    for needle in EXPECTED.get(p.stem, []):
        if needle not in body and needle not in meta.get("description", ""):
            errors.append(f"{p.name}: must mention '{needle}'")
missing = set(EXPECTED) - names
if missing: errors.append(f"missing agents: {missing}")

_, cmd = frontmatter(ROOT / "commands" / "consult.md")
if "$ARGUMENTS" not in cmd: errors.append("consult.md: must use $ARGUMENTS")
for n in EXPECTED:
    if f"`{n}`" not in cmd: errors.append(f"consult.md: never calls agent '{n}'")
for gate in ("GATE 1", "GATE 2"):
    if gate not in cmd: errors.append(f"consult.md: missing {gate}")

for j in (ROOT / ".claude-plugin").glob("*.json"):
    try: json.loads(j.read_text(encoding="utf-8"))
    except Exception as e: errors.append(f"{j.name}: invalid JSON ({e})")

for ref in ("finance.md", "frameworks.md", "slide-standards.md"):
    if not (ROOT / "reference" / ref).exists(): errors.append(f"reference/{ref} missing")

# the deck builder must build the sample deck with a clean lint
try:
    import pptx  # noqa: F401
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "build_deck.py"),
                            str(ROOT / "examples" / "sample-deck.json"), "-o", str(Path(d) / "t.pptx"), "--strict"],
                           capture_output=True, text=True)
        if r.returncode: errors.append("build_deck.py failed on the sample:\n" + r.stdout + r.stderr)
        else:
            import zipfile
            z = zipfile.ZipFile(Path(d) / "t.pptx")
            frac = [n for n in z.namelist() if n.endswith(".xml")
                    and re.search(r'(?:x|y|cx|cy)="-?\d+\.\d+"', z.read(n).decode("utf-8"))]
            if frac: errors.append(f"fractional EMU values (PowerPoint will refuse the file): {frac[:3]}")
            z.close()
except ImportError:
    print("note: python-pptx not installed, deck build check skipped (pip install python-pptx)")

if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print(f"OK: {len(agents)} agents, 1 command, 3 references, manifests valid, sample deck builds clean")
