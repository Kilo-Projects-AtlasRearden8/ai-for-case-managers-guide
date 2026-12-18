# STATUS: AI for Case Managers Guide

## What was built

- **idea.md** — Project brief with concrete problem statement, target group, current workflow pain points, alternative tools, and VERDICT: BUILD
- **LICENSE** — MIT License with copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`
- **README.md** — Comprehensive project overview with Usage section containing working copy-paste CLI commands, installation options, project contents table, manual chapter summaries, prompt library description, privacy/safety notes, and test instructions
- **docs/manual.md** — Complete beginner manual (~4,300 words, 7 chapters + appendices) covering:
  - The paperwork problem — why paper persists and the hidden cost of transcribing
  - Drafting client notes in plain English from bullet-points using AI
  - Summarizing records by topic (progress, medications, needs, all)
  - Meeting prep agenda generation in plain English
  - Customizing templates and running offline with no API keys
  - Installation, first-run exercises, and combining tools in a workflow
  - Beyond-the-basics guidance on adapting tools for agency use
- **aimcp/** — Python package with three core utilities:
  - `generate_note()` — Formats bullet-point client data into a structured plain-English client note
  - `summarize_records()` — Pulls topic-specific entries from a plain-text record file (keyword-based matching)
  - `meeting_prep()` — Generates a meeting agenda from a list of cases and discussion topics
- **pyproject.toml** — Project metadata with `aimcp` console script entry point
- **site/** — Static HTML site (5 pages: index, docs, prompts, tools, license) with working internal navigation, command examples, and prompt/tool references
- **prompts/** — Reusable plain-English prompt library (5 files: basic_client_note, referral_tracker, medication_summary, meeting_agenda, README with 12+ prompts)
- **examples/** — Two realistic client record files for testing (client-MF-001.txt: housing crisis + hypertension; client-JR-002.txt: diabetes + employment journey)
- **tests/** — 10 pytest tests covering all three utilities, running entirely offline with no external dependencies

## How to run it

### Install
```bash
git clone https://github.com/AsdaleDynamics/ai-for-case-managers-guide.git
cd ai-for-case-managers-guide
python3 -m pip install -e .
```

### Or use directly (no install)
```bash
cd /path/to/ai-for-case-managers-guide
```

### Draft a client note
```bash
python3 -m aimcp generate-note "client: M.F., 45, hypertension, housing instability
- Landlord called: eviction notice posted on door, gives 5 days
- Client says new BP med makes her dizzy in mornings"
```

### Summarize a record by topic
```bash
# Medication entries (use "medication" singular for included examples)
python3 -m aimcp summarize-records examples/client-MF-001.txt --focus medication

# Progress notes
python3 -m aimcp summarize-records examples/client-MF-001.txt --focus progress

# All topics
python3 -m aimcp summarize-records examples/client-MF-001.txt --focus all
```

### Prepare a meeting agenda
```bash
python3 -m aimcp meeting-prep MF-001 JR-002 --topics care-plan referrals housing
```

### Use in Python scripts
```python
from aimcp import generate_note, summarize_records, meeting_prep
note = generate_note("your bullet points here")
summary = summarize_records("examples/client-MF-001.txt", focus="medication")
agenda = meeting_prep(["MF-001", "JR-002"], ["care-plan", "referrals"])
```

### Read the manual
- Markdown: `docs/manual.md`
- Static HTML: open `site/index.html` in a browser

### Run all tests (offline, no network)
```bash
python3 -m pytest tests/
# 10 tests pass in ~0.02s
```

## Verification results

- **pytest**: 10/10 tests pass offline (0.02s)
- **CLI**: All three commands work correctly:
  - `generate-note` — formats bullet points into structured notes
  - `summarize-records` — extracts keyword-matched entries (use "medication", "progress", "needs", "all")
  - `meeting-prep` — generates agendas from case IDs and topics
- **Manual**: ~4,300 words (exceeds 3,000+ requirement)
- **HTML site**: 5 pages with working internal links and command examples
- **Prompt library**: 5 prompt files + catalog README
- **Example data**: 2 realistic client records for immediate testing
- **License**: MIT with `Copyright (c) 2026 Asdale Dynamics, LLC`
- **Credit**: Asdale Dynamics, LLC credited in README and LICENSE
- **No secrets/API keys**: All tools run locally using only Python's standard library
- **No .github/workflows**: Avoided as instructed
- **Git**: Initialized and committed with plain messages (no Co-authored-by trailers)

## Known gaps

- The `summarize_records` tool uses simple case-sensitive keyword matching; a production system would use a local LLM or NLP library for more intelligent topic extraction
- The manual's keyword guidance could be more explicit — users need to know exact terms like "medication" (not "medications") for the included examples
- The static HTML site is a rendering scaffold; a full Pandoc-to-HTML build would produce more polished output from the Markdown source
- No Docker container or virtualenv isolation script included — run directly on Python 3.8+
- The prompt library assumes user has access to an AI assistant; the local `aimcp` tools provide zero-dependency alternatives
- No CLI help text for subcommands (e.g., `python3 -m aimcp generate-note --help` shows main help) — minor usability issue