# Consulting Agent Army

**Five AI agents that work a business problem the way a top-tier strategy consulting team does: frame it from first principles, research the company and its competitors, diagnose the client's own data, model the finance (EBITDA, CM1/CM2/CM3, unit economics), and deliver a detailed report plus a simple, executive-ready PowerPoint deck.**

Built as a [Claude Code](https://docs.claude.com/en/docs/claude-code) plugin: plain Markdown agents, one orchestrator command, a reference library and a tested deck builder.

![agents](https://img.shields.io/badge/agents-5-00A862)
![license](https://img.shields.io/badge/license-MIT-blue)

> Independent project. Uses widely published consulting methods (hypothesis-driven problem solving, MECE issue trees, the Pyramid Principle). Not affiliated with or endorsed by any consulting firm, and it uses no firm's name, logo or template.

---

## The army

| # | Agent | Plays the role of | What it produces | Model |
|---|---|---|---|---|
| 1 | [`researcher`](agents/researcher.md) | Research and insights lead, 30 years | Cited fact base: company profile and 5-year financials, industry size and profit pools, **competitor benchmark table**, the problem in the literature, **3-5 analogous case studies** (including a failure), expert-call guide. Every number tagged `[reported]`, `[estimate]`, `[derived]` or `[unverified]` | Opus |
| 2 | [`consultant`](agents/consultant.md) | Senior partner, 30+ years leading profitability, growth, cost, operations and innovation turnarounds; finance-literate | **Frames** the problem (SCQ, SMART problem statement, **first-principles equation**, MECE issue tree, hypotheses, data request); runs the **internal diagnostic** on company documents and data (files and connectors); **synthesises** the answer: root causes, case lessons, options, recommendation, initiatives, roadmap, risks | Opus |
| 3 | [`finance-expert`](agents/finance-expert.md) | CFO advisor / PE operating partner, 30+ years | Baseline P&L, **contribution cascade (CM1, CM2, CM3, EBITDA)**, **unit economics** (AOV, CAC, LTV, payback), profit tree, **price-volume-mix and EBITDA bridges**, initiative sizing (base / upside / downside), scenarios, sensitivities, working capital, FCF, NPV / IRR. Reproducible model with checks that must tie | Opus |
| 4 | [`deck-builder`](agents/deck-builder.md) | Storyliner, 30 years of board and CEO decks | Ghost deck of **action titles** that tell the story on their own, the right chart for each message, a real **16:9 PowerPoint** built and linted with [`build_deck.py`](scripts/build_deck.py), checked visually | Sonnet |
| 5 | [`partner-review`](agents/partner-review.md) | Senior partner quality review ("red team") | Checks the answer, storyline, MECE logic, evidence, **numbers that tie across report, model and slides**, feasibility, and the 5 toughest CEO / CFO / board questions; sends work back until it is client-ready | Opus |

## How it flows

```mermaid
flowchart LR
    B[Client brief] --> C1[2 Consultant<br/>frame: SCQ, first principles,<br/>issue tree, hypotheses]
    C1 --> G1{{GATE 1<br/>Client confirms problem<br/>and data request}}
    G1 --> R[1 Researcher<br/>fact base, competitors,<br/>case studies]
    G1 --> C2[2 Consultant<br/>internal diagnostic<br/>docs + data]
    R --> F[3 Finance expert<br/>P&L, CM1-3, unit economics,<br/>bridges, scenarios]
    C2 --> F
    F -- unreconciled --> C2
    F --> C3[2 Consultant<br/>synthesis + recommendation]
    C3 --> D[4 Deck builder<br/>storyline + PowerPoint]
    D --> P[5 Partner review]
    P -- REWORK --> C3
    P -- APPROVED --> G2{{GATE 2<br/>Client accepts<br/>report + deck}}
```

Every hand-off is a file in `engagement/`:

| File | Written by |
|---|---|
| `00-status.md` | orchestrator: stage, verdicts, loops, open questions |
| `01-brief.md` | consultant (`BRIEF: READY`) |
| `02-fact-base.md` | researcher (`RESEARCH: COMPLETE` / `GAPS`) |
| `03-diagnostic.md` | consultant (`DIAGNOSTIC: COMPLETE`) |
| `04-financials.md` + `model/` | finance-expert (`FINANCIALS: TIED` / `UNRECONCILED`) |
| `05-report.md` | consultant (`REPORT: READY`) |
| `06-deck.json` + `06-deck.pptx` | deck-builder (`DECK: BUILT`) |
| `07-partner-review.md` | partner-review (`PARTNER: APPROVED` / `REWORK`) |

## What the deck looks like

A 12-slide sample for a **fictional** company with made-up numbers ([spec](examples/sample-deck.json), [pptx](examples/sample-deck.pptx)):

| | |
|---|---|
| ![Executive summary](docs/preview/slide-02.png) | ![P&L cascade](docs/preview/slide-04.png) |
| ![Issue tree](docs/preview/slide-05.png) | ![Channel chart](docs/preview/slide-06.png) |
| ![Portfolio matrix](docs/preview/slide-08.png) | ![EBITDA bridge](docs/preview/slide-09.png) |

Slide types: `title`, `section`, `exec_summary`, `bullets`, `columns`, `kpi`, `chart` (column, bar, stacked, line, with highlight), `waterfall` (P&L cascades and EBITDA bridges, including ones that cross zero), `table`, `matrix_2x2`, `issue_tree` (with hypothesis status), `roadmap`. The builder also lints the deck: action titles longer than two lines, data slides without a source, too many or too long bullets.

## Install

**Option A: as a plugin**
```
/plugin marketplace add tusshaarpd/consulting-agent-army
/plugin install consulting-agent-army@consulting-agent-army
```
Then `pip install python-pptx` for the deck builder.

**Option B: copy into a project or your user config**
```bash
git clone https://github.com/tusshaarpd/consulting-agent-army
bash consulting-agent-army/scripts/install.sh --user          # or a project path
```
```powershell
.\consulting-agent-army\scripts\install.ps1 -User              # or -Project C:\path
```
This copies the agents and `/consult`, puts the references and deck builder in `~/.claude/consulting-army/`, and installs python-pptx.

## Use

1. Put the client's documents and data (annual reports, management accounts, order or SKU data, board decks) in `engagement/inputs/`, or connect a data source (Drive, a database, a BI tool) in Claude Code. Without internal data the army still works outside-in from public sources and says so.
2. Run:
```
/consult Acme Foods (D2C snacks, India): revenue 400 Cr, EBITDA -7.5%. How do we reach +10% EBITDA in 24 months without stalling growth?
```
3. Approve the problem statement and data request at Gate 1. Review the report and deck at Gate 2.

Or call one agent on its own:
```
Use the researcher agent to benchmark Acme against its five closest listed peers
Use the finance-expert agent to build a CM1/CM2/CM3 cascade by channel from engagement/inputs/orders.csv
Use the deck-builder agent to turn engagement/05-report.md into a 12-slide deck
```

## Design principles

1. **First principles before frameworks.** Write the business as an equation, find the true limit of each term, then borrow methods from other companies and industries.
2. **Hypothesis-driven and MECE.** An issue tree, a hypothesis per branch, and the 80/20 analyses that will decide the answer first. Kill a favourite hypothesis when the data says so.
3. **Answer first.** Pyramid Principle in the report; action titles on every slide; the titles alone tell the story.
4. **Every number has a source and ties.** Facts, estimates and judgement are labelled; the finance model has checks that must pass; partner review spot-checks numbers across report, model and slides.
5. **Finance is the language of the answer.** Every initiative is sized in EBITDA and cash, with base, upside and downside, and no double counting.
6. **Clients own the decisions.** Two gates: confirm the problem, accept the deliverable.
7. **Client data stays private.** Internal data never goes into web searches or leaves the machine; personal data is anonymised.

## Repository layout

```
agents/            researcher.md  consultant.md  finance-expert.md  deck-builder.md  partner-review.md
commands/          consult.md                 (the /consult orchestrator)
reference/         frameworks.md  finance.md  slide-standards.md
scripts/           build_deck.py  validate.py  install.sh  install.ps1
examples/          sample-deck.json  sample-deck.pptx   (fictional data)
docs/preview/      slide images
.claude-plugin/    plugin.json  marketplace.json
```

## Quality checks on this repo

`python scripts/validate.py` checks every agent's frontmatter and required content, that `/consult` calls all five agents and has both gates, that the references and manifests exist and parse, and that the deck builder builds the sample deck with a clean lint and no values PowerPoint would reject. The sample deck was also opened and rendered in Microsoft PowerPoint to check every slide by eye.

## The agent armies

| Army | For |
|---|---|
| **Consulting** (this repo) | Strategy problems: research, first-principles diagnosis, recommendation and deck |
| [Finance](https://github.com/tusshaarpd/finance-agent-army) | CFO office: close, forecast, cash, cost, capital, board pack |
| [Process Re-engineering](https://github.com/tusshaarpd/process-reengineering-army) | Redesign and automate end-to-end processes |
| [Audit](https://github.com/tusshaarpd/audit-agent-army) | Risk-based internal audit, controls testing, analytics, ITGC, fraud |
| [SDLC](https://github.com/tusshaarpd/sdlc-agent-army) | Build software: PM, architect, data engineer, developer, QA, DevOps, security |

## Author

**Tushar Prasad**, AI product leader. [GitHub](https://github.com/tusshaarpd) · [LinkedIn](https://linkedin.com/in/tusharprasad6a15315a)

MIT licensed.
