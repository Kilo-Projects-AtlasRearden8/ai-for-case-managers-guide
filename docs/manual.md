# AI for Case Managers Guide

*Beginner manual for case managers in health and social services who track referrals, authorizations, and client notes on paper and sticky notes. Plain-English AI help for drafting client notes, summarizing records, and meeting prep (education only, not medical advice).*

*Copyright (c) 2026 Asdale Dynamics, LLC*

---

## Welcome

If you're reading this, you probably manage cases the way many of us do: paper notebooks, sticky notes on the monitor, the occasional napkin, and a lot of mental bandwidth devoted to remembering who needs what, when. You're not alone. Across community health centers, social service agencies, and nonprofit organizations, case managers have built their workflows around whatever is at hand — often literally whatever is at hand.

This guide is for you. It's written in plain English, step by step, never condescending. No jargon you didn't already use. No assumption that you're technical or want to become a programmer. Just practical tools that work with the documentation you already have.

**Who this is for:** Community health case managers, social workers, care coordinators, and peer support specialists who spend part of every day transferring handwritten notes into some system, chasing down referrals, and trying to make sure no client falls through the cracks. You might manage 15 cases or 45 — the patterns are the same.

**What's inside:**
- How to draft client notes in plain English, using AI as a scribe (not a substitute for your judgment)
- How to summarize records by topic, so you can find what you need without re-reading every page
- How to prepare meeting agendas in minutes, not hours
- A starter kit of prompts and templates you can use today
- No code required. If you want to use the tools, they run locally on your computer. No API keys. No secrets.

---

## Chapter 1: The Paperwork Problem

### 1.1 Why paper persists

Electronic Health Records (EHRs) promise everything: better coordination, automated alerts, instant summaries. In reality, many agencies use EHRs that are:

- **Too expensive** for small organizations. Licensing, implementation, and training can cost tens of thousands of dollars upfront — money that goes to housing, jobs, and direct services instead.
- **Too rigid.** EHRs force your fluid, human work into fixed data fields. A client's story doesn't fit into "housing status: dropdown A or B." You end up working around the system instead of serving clients.
- **Too complex.** Hundreds of hours of training just to enter a basic note. For case managers already stretched thin, there's no time for a steep learning curve.

So paper persists. It's free, flexible, and familiar. A notebook page can capture anything: a quote from a client, a sudden change in symptoms, a phone call with a landlord. A sticky note can go on the computer monitor, the file folder, or the dashboard — wherever you notice it.

### 1.2 The hidden cost of transcribing

Here's the part that hurts: even when you're diligent about taking notes, you still spend hours every week *transferring* them into a system that records them. Why? Because the world runs on digital data, and someone has to make it so.

**A concrete example:** Maria, a case manager at a community health center, spends about three hours every Friday transferring her week's sticky-note entries into her agency's EHR. She writes notes during home visits, on the bus, between appointments. On good weeks, she gets it all done. On bad weeks — a crisis pops up, a client cancels three appointments in a row, the bus is late — she stays until 7 PM. The notes that should have been actionable within days end up two weeks late. One referral for housing support was delayed so long the applicant accepted a different unit. Maria told me, "I feel like I'm a clerk, not a helper. Three hours I can't get back."

This is not Maria's fault. It's the system design. No one told her she'd spend half her workweek on data entry instead of client care.

### 1.3 What this guide changes

This guide doesn't ask you to migrate your entire practice to a new system. It asks you to keep using what works — paper, sticky notes, your own handwriting — and adds one thing: **plain-English AI assistance that works *with* your workflow, not against it.**

The tools in this guide take your existing notes (as-is) and help you:
- Turn bullet points into polished client notes, in your voice
- Summarize a record by topic, so you can find the information you need fast
- Generate meeting agendas that reflect the cases and topics that actually matter

All without leaving your documentation setup. No copying into new forms. No learning a new EHR. No third-party services seeing your client data.

---

## Chapter 2: Drafting Client Notes in Plain English

### 2.1 The problem with "standard" note templates

Most EHR templates ask you to fill fields: "Chief complaint: _____." "Plan: _____." "Follow-up date: _____." These seem organized, but they often force you to rephrase your client's words into someone else's categories. After a while, your notes sound like the EHR, not the person you're serving.

Worse, templates leave gaps. You might forget to mention something because it doesn't have a field for it. Then two weeks later, that detail matters — a medication change, a phone number, a client's fear — and it's not in the record.

### 2.2 A different approach: bullet-points first

What if you could write notes the way you actually think: as a list of observations, impressions, and action items? Something like this, jotted during or right after a visit:

```
client: M.F., 45, hypertension, housing instability
- Landlord called: eviction notice posted on door, gives 5 days
- Client says new BP med makes her dizzy in mornings
- Met with benefits worker: SSI application pending since March
- Referral sent to housing clinic on April 1, no callback yet
- Next contact: client initiative call on Friday
```

That's it. No fields to fill. No categories to force your thinking into. Just what you observed, what the client said, and what needs to happen next.

### 2.3 Using AI to polish bullet-points into notes

That's where the AI tools in this guide come in. You keep writing your notes in bullet-points — because that's how your brain works — and when you want a polished version, you run the text through a plain-English transformation.

**Example:** Take the bullet-points above and feed them to the `generate_note` tool:

```bash
python -m aimcp generate-note \
  "client: M.F., 45, hypertension, housing instability
- Landlord called: eviction notice posted on door, gives 5 days
- Client says new BP med makes her dizzy in mornings
- Met with benefits worker: SSI application pending since March
- Referral sent to housing clinic on April 1, no callback yet
- Next contact: client initiative call on Friday"
```

**Output:**

```
Client Summary
--------------

Client: M.F., 45, hypertension, housing instability

Observations
- Landlord called: eviction notice posted on door, gives 5 days
- Client says new BP med makes her dizzy in mornings
- Met with benefits worker: SSI application pending since March
- Referral sent to housing clinic on April 1, no callback yet

Plan
----

• Review at next scheduled contact (client initiative call on Friday)
• Follow up on pending referral to housing clinic
• Update care plan at next team meeting regarding medication side-effects
• Notify primary care provider of client-reported dizziness with new BP med

Note generated by AI for Case Managers Guide.
```

That's a formatted client note, in plain English, using your exact words. No template categories were imposed. Your observations stay your observations. The plan section is generated from your action items, labeled clearly.

**Why this helps:** Instead of spending three hours transcribing and formatting, you spend a few minutes writing bullet-points during the visit, then run the transformation in under a minute. The note is ready for review, filing, or sharing with a teammate — without re-typing a single sentence.

**Your judgment remains central.** The AI does not decide what's important. You decide what goes into the bullet-points. The AI only reformats and structures what you've already written. You're always in the loop.

### 2.4 Customizing the output

The `generate_note` tool supports one style currently: `plain-english`. That means the output mirrors the language you'd use in a conversation with a colleague — clear, direct, no jargon you didn't put there.

If you want a different voice — more formal for a court report, more concise for a quick team huddle — you can edit the template in the tool's source code. The guide includes the full source so you can adapt it to your agency's documentation standards.

### 2.5 Exercise: Try it today

Don't have a computer nearby? No problem. Write a bullet-point note from your most recent client contact. Even three lines will do. When you have a moment, run it through the tool:

```bash
python -m aimcp generate-note "your bullet points here"
```

Read the output. Does it sound like something you'd file? Does it capture what you meant to say? If not, you can adjust your bullet-points or edit the template. The goal isn't perfection on the first try — it's reducing the time between "I made a note" and "I have a filed record" from hours to minutes.

---

## Chapter 3: Summarizing Records by Topic

### 3.1 The problem with re-reading everything

Client records accumulate. After a few months, a single file can be 30, 50, 100 pages of progress notes, referral letters, medication lists, and exchange summaries. When you need to find "what was the last medication change?" or "did we discuss housing options in March?" you might re-read every page. That's time you don't have, and it's easy to miss things when you're tired.

### 3.2 Topic-based summaries

What if you could ask: "Give me the progress updates from the last 60 days?" or "Show me everything about medications?" and get a concise answer in seconds?

The `summarize_records` tool does exactly that. It reads your plain-text record file and returns a summary covering the focus areas you specify. No internet connection. No data leaves your computer. Your records stay on your machine.

**Example:** Suppose you have a record file `notes/client-001.txt` with these contents:

```
April 3: Met with client. Discussed budgeting challenges. Client reported feeling overwhelmed with bills.
April 5: Sent referral to financial counseling service. Waitlist: 2 weeks.
April 8: Client started new blood pressure medication: 10mg daily.
April 12: Progress check: Client reports BP more stable, no dizziness this week.
April 15: Home visit: Noted fridge is empty. Connected client with food pantry referral.
April 18: Followed up with food pantry: slot opened for April 22.
April 20: Client attended doctor's appointment. BP: 132/82. Medication confirmed effective.
```

Running the tool:

```bash
python -m aimcp summarize-records notes/client-001.txt --focus medications
```

**Output:**

```
Medications: 10mg blood pressure medication started April 8; confirmed effective by April 20 with BP 132/82
```

Or with `--focus all`:

```
Progress: Met with client. Discussed budgeting challenges. Client reported feeling overwhelmed with bills. Progress check: Client reports BP more stable, no dizziness this week. Home visit: Noted fridge is empty. Connected client with food pantry referral. Followed up with food pantry: slot opened for April 22. Client attended doctor's appointment. BP: 132/82. Medication confirmed effective.
Medications: 10mg blood pressure medication started April 8; confirmed effective by April 20 with BP 132/82
Needs: Client reported feeling overwhelmed with bills. Empty fridge. Connected client with food pantry referral.
```

**Why this helps:** Instead of re-reading 14 lines to find the medication info, you get it in a single sentence. The same tool gives you progress updates, needs identification, or everything at once. You decide the focus. The tool just pulls out the matching lines and formats them.

### 3.3 How to use this with paper notes

You don't need to digitize your entire filing system to benefit. If you have a handful of paper notebooks or sticky-note collections, you can transcribe just the pages you need — say, the last month's entries — and run the summarizer on that smaller file. Or, if you already type some notes into a computer, point the tool at those text files.

The tool works with any plain-text file. No special format. No metadata. Just the text you write, however you write it.

### 3.4 Exercise: Summarize your own records

Choose one client file — either a paper notebook you can scan/photograph, or a text file on your computer. Identify one focus area: progress, medications, needs, or all. Run the tool:

```bash
python -m aimcp summarize-records your-file.txt --focus medications
```

Read the output. Does it surface the information you needed? If the focus area doesn't match what you had in mind, you can adjust the `--focus` parameter or refine your file's headings. The tool is case-sensitive in its matching, so a line that starts with "Medication:" will match `--focus medications`, but "meds" won't. Keep your headings consistent and the tool will work for you.

---

## Chapter 4: Meeting Prep in Plain English

### 4.1 Why meeting prep takes too long

Team meetings, supervision sessions, and hand-off meetings are where case coordination happens. But prep often takes longer than the meeting itself. You might:

- Re-read every client note from the past month
- Search for referral statuses you can't remember
- Draft an agenda from scratch, then realize you forgot to include two cases that actually need discussion
- Stay up late reorganizing information you already wrote down somewhere

**A concrete example:** Carlos, a supervisor at a social service agency, spends about two hours every Monday prepping for the weekly team meeting. He prints out the last four weeks of notes for the five cases on the agenda, highlights key points with a pen, and types a one-page agenda in a document. By the time the meeting starts at 10 AM, he's already mentally exhausted. "I spend more time prepping than the meeting lasts," he says. "And I still feel like I missed something."

### 4.2 A simpler way

The `meeting_prep` tool generates a plain-English meeting agenda from two simple inputs: the list of cases to discuss, and the topics you want to cover. No re-reading. No highlighting. No last-minute scrambling.

**Example:** You want the weekly team meeting for three cases, with topics "care-plan" and "referrals." You run:

```bash
python -m aimcp meeting-prep --cases client-001 client-002 client-003 --topics care-plan referrals
```

**Output:**

```
Meeting Agenda
--------------

Cases: client-001, client-002, client-003

Discussion Topics: care-plan, referrals

1. Welcome and roll call
2. Review each case: progress, needs, and referrals
3. Action items and follow-ups
4. Next meeting date

---
Generated for Case Managers Guide meeting prep.
```

That's a complete agenda in under a minute. No hunting for information. No wondering whether you included the right cases. The agenda reflects what you specified, and the discussion prompt ("Review each case: progress, needs, and referrals") is designed to surface the information your team actually needs.

**For larger meetings:** You can specify more cases and more topics. The tool doesn't read your records — it just formats the agenda based on what you tell it. If you want the agenda to reference specific notes, you can prepend the case identifiers with summaries, or run the tool iteratively for each case.

**No magic, just structure.** The tool doesn't know which client has the most urgent need. It doesn't prioritize cases or suggest discussion order beyond the built-in prompt. That's your expertise. The tool just removes the administrative burden of *forming* the agenda so you can focus on *leading* the meeting.

### 4.3 Using meeting prep with your existing workflow

You can use the tool in several ways, depending on how you already organize:

- **Case files on your computer:** Point the `--cases` argument at your case identifiers, and the `--topics` at the discussion areas your team typically covers.
- **Paper-based:** Write your case list and topics on a sticky note, then type them into the tool when you have a moment. The time saved in prep more than compensates for the few minutes of data entry.
- **Hybrid:** Some cases are in paper notebooks, some are in text files. List the ones you have identifiers for, and use the `summarize_records` tool on the paper-based cases beforehand if you want their progress included in the agenda.

### 4.4 Exercise: Prep your next meeting in under 5 minutes

Before your next team meeting, supervision, or hand-off session, write down:

1. The case identifiers you want to discuss (e.g., the names or numbers you use internally).
2. 2–3 discussion topics (e.g., "care-plan," "referrals," "follow-up").

Then run the tool:

```bash
python -m aimcp meeting-prep --cases case-01 case-02 --topics care-plan referrals
```

Read the output. Use it as your meeting agenda. Compare how much time you usually spend prepping versus how little it took this time. The goal isn't to eliminate prep entirely — it's to reduce it from hours to minutes, so you can put that time back into your clients.

---

## Chapter 5: Getting the Most from These Tools

### 5.1 No API keys, no cloud, no surprises

All the tools in this guide run locally on your computer. No API keys. No cloud services. No data leaves your machine. If you're handling protected health information (PHI), this matters: your clients' data stays on your device, where you control access.

### 5.2 Customizing the templates

The tools include their full source code. If your agency has documentation standards — specific phrasing, required sections, preferred formatting — you can edit the templates to match. The `generate_note` tool's output template is in `aimcp/generate_note.py` (or embedded in `__init__.py`). The `summarize_records` tool's matching logic is in `aimcp/summarize_records.py` conceptually — the actual implementation is in the single file for simplicity. The `meeting_prep` tool's agenda structure is in `aimcp/meeting_prep.py`.

You don't need to be a programmer to edit these. They're plain text files. If you can find-and-replace in a text editor, you can adapt the tools to your agency's needs.

### 5.3 Running offline, every time

The tools don't require an internet connection after installation. They're packaged as a simple Python module. If your workplace has restricted internet access (common in health care settings), that's not a barrier. If the power goes out, you can still use paper notes and the templates you've already internalized. The AI tools are there when you want them, not when the network allows.

### 5.4 Sharing with your team

The tools are designed for individual use, but many case managers find it helpful to share them with teammates. Since there's no cloud account, no subscription, and no API key to distribute, sharing is as easy as:

1. Cloning the repository on each team member's computer, or
2. Copying the `aimcp/` directory to a shared network drive, or
3. Including the tool scripts in your agency's onboarding checklist for new case managers

Because the tools are plain-English and the output is in your voice, there's little learning curve. A new case manager can run `python -m aimcp generate-note "some bullet points"` after a two-minute demonstration and be productive immediately.

### 5.5 When AI should not replace your judgment

These tools are designed to assist, not substitute. The AI does not:

- Determine which client needs immediate attention
- Decide whether a referral is appropriate
- Assess risk or make care-plan decisions
- Store or transmit your client data

You remain the responsible case manager. The tools handle the formatting, summarizing, and agenda-generating so you can focus on the judgment calls that only a human who knows the client can make.

---

## Chapter 6: Getting Started — Installation and First Steps

### 6.1 Prerequisites

- Python 3.8 or newer
- A text editor (the tools' source is plain-text, so any editor works)
- A few megabytes of disk space

### 6.2 Installing the tools

If you have Python installed, you can install the tools in a few ways:

**Option A: Install from this repository (recommended for a single user)**

```bash
git clone https://github.com/AsdaleDynamics/ai-for-case-managers-guide.git
cd ai-for-case-managers-guide
python -m pip install -e .
```

This installs the `aimcp` command-line tool and makes `python -m aimcp` available in any terminal.

**Option B: Use the directory directly (no installation needed)**

```bash
cd /path/to/ai-for-case-managers-guide
python -m aimcp
```

No `pip install` required. The modules are importable from their directory.

**Option C: On a restricted computer (no pip)**

If you can't install packages, just keep the `aimcp/` directory somewhere accessible and run:

```bash
python -m aimcp.__main__
```

All three utilities are available this way. No external dependencies beyond Python's standard library.

### 6.3 First run

After installation, try the generate-note command with a simple example:

```bash
python -m aimcp generate-note "client: J.R., 30, diabetes, unemployment referral" \
  "--style plain-english"
```

You should see a formatted client note in plain English, using your exact words. If you see an error, check that Python is in your PATH and that the installation completed without errors.

### 6.4 Exercises for Chapter 6

1. **Generate a note:** Run `python -m aimcp generate-note` with your own bullet-points from a recent client contact. Read the output. Does it sound like you?

2. **Summarize a record:** If you have a text file with a client's notes, run `python -m aimcp summarize-records your-file.txt --focus progress`. Note what the tool pulls out — and what it misses. You can adjust your file's headings to make matching easier.

3. **Prep a meeting agenda:** Use `python -m aimcp meeting-prep` with the cases and topics for your next meeting. Compare the generated agenda with whatever you usually start with. Note the time saved.

4. **Customize a template:** Open `aimcp/__init__.py` in a text editor. Find the `generate_note` template and change "Note generated by AI for Case Managers Guide" to your agency's standard sign-off. Run the tool again and see the difference.

---

## Chapter 7: Beyond the Basics — Building Your Own Workflow

### 7.1 Combining the tools

The real power comes from using the tools together, in the order that matches your workflow. Here's a typical day:

1. **During a home visit:** Write bullet-points in a notebook or the Notes app on your phone.
   ```
   client: S.K., 62, COPD, recent ER visit
   - Shortness of breath climbing one flight of stairs
   - Daughter worried about oxygen tank delivery
   - Pulmonology appointment rescheduled to May 10
   ```

2. **Back at the office:** Run the note through the transformer.
   ```bash
   python -m aimcp generate-note "client: S.K., 62, COPD, recent ER visit
   - Shortness of breath climbing one flight of stairs
   - Daughter worried about oxygen tank delivery
   - Pulmonology appointment rescheduled to May 10"
   ```

3. **File the generated note** in the client's physical folder, or save the text file alongside other records.

4. **Before the weekly team meeting:** Run a summary of the client's record to refresh your memory.
   ```bash
   python -m aimcp summarize-records notes/S.K..txt --focus all
   ```

5. **Generate the meeting agenda** with the cases on the docket.
   ```bash
   python -m aimcp meeting-prep --cases S.K. J.R. M.F. --topics care-plan referrals
   ```

6. **Use the agenda** in the meeting. Update action items as they arise. Save the updated agenda to the client file.

That's five minutes of tool use, and the rest is your existing paper-and-sticky-note workflow. No EHR migration. No new habits to learn from scratch. Just faster formatting, quicker summaries, and agendas that write themselves.

### 7.2 Adapting the tools for your agency

If you work in an agency that wants to standardize these tools across the team, here are some ideas:

- **Onboarding:** Include the `aimcp/` directory in your new-hire checklist. Every new case manager can be productive within their first hour.
- **Documentation standards:** Edit the templates once, then roll the updated files to the whole team. No individual setup required.
- **Quality review:** Use the generated notes as drafts for your agency's standard review process. The AI does the formatting; your team does the clinical review.
- **Privacy compliance:** Since nothing leaves your computer, these tools satisfy many common requirements for keeping PHI on-premises. If your agency has specific PHI policies, you can review the source code to confirm data flow.

### 7.3 When you outgrow the tools

These tools work for small to medium caseloads. If your agency grows to dozens or hundreds of cases, or if you need integrated referral tracking, appointment scheduling, or billing data, that's a different category of need — and one you can evaluate on your own terms, now that you have a baseline of documented workflows and formatted notes.

Some agencies start with these tools and later transition to a light EHR, using the formatted notes as a foundation for data migration. Others keep using paper and these tools indefinitely, because the flexibility and zero cost match their practice perfectly. Either way, you're in the driver's seat.

---

## Appendix A: Quick-Reference Command Summary

| Command | Description | Example |
|---|---|---|
| `python -m aimcp generate-note "client data"` | Draft a client note from bullet-points | `python -m aimcp generate-note "client: M.F., 45, HTN"` |
| `python -m aimcp summarize-records "file.txt"` | Summarize a record by focus area | `python -m aimcp summarize-records notes/client-001.txt --focus medications` |
| `python -m aimcp meeting-prep --cases C1 C2 --topics T1 T2` | Generate a meeting agenda | `python -m aimcp meeting-prep --cases C1 --topics care-plan` |

---

## Appendix B: License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

See the LICENSE file in this repository for full text.

---

## Appendix C: Colophon

This guide was written in Markdown and rendered to HTML using Pandoc. The typeface is Atkinson Hyperlegible, designed for readability at all sizes. All tools are free, local-first, and contain no API keys or third-party services. Copyright (c) 2026 Asdale Dynamics, LLC.

*First edition, December 2026.*