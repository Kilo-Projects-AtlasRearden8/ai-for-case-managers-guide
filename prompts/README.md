# Plain-English Prompt Library

Copy these prompts into any AI assistant (ChatGPT, Claude, local LLM) or use with the aimcp tools.

---

## Client Note Drafting Prompts

### Basic Client Note
```
Write a professional case note in plain English from these bullet points:
[PASTE YOUR BULLET POINTS HERE]

Format:
- Client Summary (who, key conditions)
- Observations (what you saw/heard)
- Plan (next steps, referrals, follow-ups)
```

### Housing Crisis Note
```
Draft a case note for a client facing housing instability. Include:
- Client demographics and key conditions
- Housing crisis details (eviction notice, shelter placement, etc.)
- Referrals made and status
- Client's emotional state and concerns
- Immediate next steps and follow-up dates
```

### Medical Follow-up Note
```
Create a case note documenting a medical follow-up:
- Appointment type and provider
- Key clinical updates (labs, medication changes, symptoms)
- Client's self-reported progress
- New referrals or orders
- Next appointment date
```

---

## Record Summarization Prompts

### Medication Summary
```
Summarize all medication-related entries from this client record:
[PASTE RECORD TEXT]

Include: medication names, dosages, start dates, changes, side effects, provider names, and lab values if mentioned.
```

### Referral Tracker
```
Extract all referrals from this client record and list them in a table:
[PASTE RECORD TEXT]

Columns: Date, Referral Type, Provider/Service, Status (pending/complete/declined), Follow-up Date
```

### Progress Timeline
```
Create a chronological progress summary from this client record:
[PASTE RECORD TEXT]

Focus on: functional improvements, goal achievements, setbacks, and client-reported changes. Group by month.
```

---

## Meeting Prep Prompts

### Weekly Team Meeting Agenda
```
Generate a meeting agenda for a weekly case review with these cases:
[LIST CASE IDs]

Include:
1. Welcome & quick wins
2. Case-by-case review (progress, barriers, referrals)
3. High-priority items needing team input
4. Action items with owners and deadlines
5. Next meeting date
```

### Supervision Prep
```
Prepare a supervision summary for this case:
[PASTE CASE SUMMARY]

Include:
- Presenting concerns
- Interventions tried and outcomes
- Current risk level
- Specific questions for supervisor
- Proposed next steps
```

### Hand-off / Transfer Summary
```
Create a hand-off summary for a case transferring to another case manager:
[PASTE CASE SUMMARY]

Include:
- Client demographics and key conditions
- Current status (housing, medical, benefits, employment)
- Active referrals and status
- Key contacts (providers, family, agencies)
- Upcoming appointments
- Critical background context
- Recommended priorities for next 30 days
```

---

## Authorization & Benefits Prompts

### Authorization Justification
```
Write a plain-English justification for [SERVICE/ITEM] authorization:
Client: [DEMOGRAPHICS, CONDITIONS]
Clinical need: [WHY THIS IS MEDICALLY NECESSARY]
Alternatives tried: [WHAT ELSE WAS ATTEMPTED]
Expected outcome: [WHAT THIS WILL ACHIEVE]
Supporting documentation: [LIST RELEVANT RECORDS]
```

### Benefits Appeal Letter
```
Draft an appeal letter for [BENEFIT] denial:
Client: [DEMOGRAPHICS, CONDITIONS]
Denial reason: [WHAT THE NOTICE SAYS]
Medical evidence: [KEY RECORDS SUPPORTING ELIGIBILITY]
Functional limitations: [HOW CONDITION IMPACTS DAILY LIFE]
Requested action: [WHAT YOU WANT THE REVIEWER TO DO]
```

---

## Client Communication Prompts

### Appointment Reminder (Plain Language)
```
Write a friendly appointment reminder text/email for:
Client: [NAME]
Appointment: [TYPE, DATE, TIME, LOCATION]
What to bring: [LIST]
What to expect: [BRIEF DESCRIPTION]
Contact if issues: [PHONE]
```

### Referral Explanation for Client
```
Explain this referral in plain language a client can understand:
Referral: [SERVICE/PROVIDER]
Why: [CLINICAL REASON IN SIMPLE TERMS]
What happens next: [STEPS]
How long it might take: [TIMELINE]
Client's role: [WHAT THEY NEED TO DO]
```

---

## Usage Tips

1. **Never paste PHI into cloud AI** - use local tools or redact identifiers first
2. **Always review AI output** - you are responsible for clinical accuracy
3. **Adapt prompts** - add your agency's terminology and requirements
4. **Save good outputs** - build your own prompt library over time
5. **Combine tools** - use aimcp for formatting, then AI for refinement if needed