# AI for Case Managers Guide

A beginner manual and toolkit for case managers in health and social services who track referrals, authorizations, and client notes on paper and sticky notes. Plain-English AI help for drafting client notes, summarizing records, and meeting prep (education only, not medical advice).

**Copyright (c) 2026 Asdale Dynamics, LLC** — MIT License

---

## What This Is

If you manage cases with paper notebooks, sticky notes on your monitor, and a lot of mental bandwidth — this is for you. No EHR migration required. No API keys. No cloud services. Just practical tools that work with the documentation you already have.

**Three things this toolkit helps you do:**

1. **Draft client notes** — Turn bullet points into polished, structured notes in your voice
2. **Summarize records** — Pull topic-specific info (medications, progress, needs) from long record files in seconds
3. **Prep meetings** — Generate agendas for team reviews, supervision, or hand-offs in under a minute

---

## Quick Start

### Option A: Install (recommended)
```bash
git clone https://github.com/AsdaleDynamics/ai-for-case-managers-guide.git
cd ai-for-case-managers-guide
python3 -m pip install -e .
```

### Option B: Use directly (no install)
```bash
cd /path/to/ai-for-case-managers-guide
python3 -m aimcp --help
```

---

## Usage Examples

### Draft a client note from bullet points
```bash
python3 -m aimcp generate-note "client: M.F., 45, hypertension, housing instability
- Landlord called: eviction notice posted on door, gives 5 days
- Client says new BP med makes her dizzy in mornings
- Met with benefits worker: SSI application pending since March
- Referral sent to housing clinic on April 1, no callback yet
- Next contact: client initiative call on Friday"
```

### Summarize a client record by topic
```bash
# Medications only
python3 -m aimcp summarize-records examples/client-MF-001.txt --focus medications

# Progress notes
python3 -m aimcp summarize-records examples/client-MF-001.txt --focus progress

# All topics
python3 -m aimcp summarize-records examples/client-MF-001.txt --focus all
```

### Prepare a meeting agenda
```bash
# Basic agenda
python3 -m aimcp meeting-prep client-MF-001 client-JR-002 --topics care-plan referrals

# With custom topics
python3 -m aimcp meeting-prep MF-001 JR-002 SK-003 --topics care-plan authorizations follow-up housing
```

### Use the Python functions directly in your own scripts
```python
from aimcp import generate_note, summarize_records, meeting_prep

note = generate_note("client: M.F., 45, hypertension\n- Landlord: eviction notice 5 days\n- New BP med causing dizziness")
summary = summarize_records("examples/client-MF-001.txt", focus="medications")
agenda = meeting_prep(["client-MF-001", "client-JR-002"], ["care-plan", "referrals"])
```

---

## Project Contents

| Directory | Description |
|-----------|-------------|
| `docs/` | Complete beginner manual (Markdown, ~4,300 words) |
| `site/` | Static HTML site for offline reading |
| `prompts/` | Reusable plain-English prompt library for any AI assistant |
| `examples/` | Sample client record files for testing |
| `aimcp/` | Python package with three core utilities |
| `tests/` | Automated tests (run offline, no dependencies) |

---

## The Manual

Read the full guide at `docs/manual.md` or open `site/index.html` in a browser.

**Chapters:**
1. The Paperwork Problem — why paper persists and what it costs
2. Drafting Client Notes in Plain English — bullet points to polished notes
3. Summarizing Records by Topic — finding what you need fast
4. Meeting Prep in Plain English — agendas that write themselves
5. Getting the Most from These Tools — customization, privacy, team sharing
6. Getting Started — installation and first-run exercises
7. Beyond the Basics — building your workflow, adapting for your agency

---

## Prompt Library

The `prompts/` directory contains ready-to-use prompts for:
- `basic_client_note.txt` — Structured note from bullet points
- `referral_tracker.txt` — Extract referrals into a tracking table
- `medication_summary.txt` — Pull medication history with dates and doses
- `meeting_agenda.txt` — Generate meeting agendas with action items
- `README.md` — Full prompt catalog with usage tips

Use these with any AI assistant (ChatGPT, Claude, local LLMs) — just copy, paste your data, and review the output.

---

## Privacy & Safety

- **No data leaves your computer** — all tools run locally using only Python's standard library
- **No API keys, no accounts, no cloud** — works offline on restricted networks
- **Education only, not medical advice** — you remain the responsible case manager; AI only formats what you provide
- **HIPAA-aware design** — no PHI stored or transmitted by these tools

---

## Running Tests

```bash
python3 -m pytest tests/
# 10 tests, all pass offline in ~0.03s
```

---

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

See [LICENSE](LICENSE) for full text.