# AI for Case Managers Guide

A beginner manual and static HTML site for case managers in health and social services who track referrals, authorizations, and client notes on paper and sticky notes. Plain-English AI help for drafting client notes, summarizing records, and meeting prep (education only, not medical advice).

## Quick Start

Generate a client note template:

```bash
python -m aimcp.generate_note --input "client: M.F., 45, hypertension, housing instability" --style "plain-english"
```

Summarize a client record:

```bash
python -m aimcp.summarize_records --file "notes/client-001.txt" --focus "progress, medications, needs"
```

Prepare a meeting agenda:

```bash
python -m aimcp.meeting_prep --cases "client-001,client-002,client-003" --topics "care-plan, referrals, follow-up"
```

## Contents

- [Docs](docs/) - Full beginner manual in Markdown
- [HTML Site](site/) - Static web version for offline reading
- [AI Prompts](prompts/) - Reusable plain-English prompt library
- [Tools](tools/) - Small CLI utilities for common workflows

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.