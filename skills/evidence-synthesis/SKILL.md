---
name: evidence-synthesis
description: Turn fragmented transcripts, messages, logs, PR threads, and docs into sourced decisions, actions, dependencies, risks, and open questions. Use when synthesizing research or status updates.
license: MIT
metadata:
  version: "1.0.0"
  category: research
  attribution: "THIRD_PARTY_NOTICES.md"
---
# Evidence Synthesis

Convert scattered source records into an auditable brief where every consequential claim traces back to its exact source and facts stay separate from inferences.

## When to Use

- Summarizing meeting notes, video transcripts, incident logs, PR discussions, or research batches.
- Producing decision logs, action trackers, architecture briefs, or feasibility assessments.
- Skip when source records are unavailable or the user wants a verbatim transcript only.

## Procedure

1. Define the requested scope, audience, time window, and decision to support.
2. Read every available record completely and preserve stable source identifiers (URL, file path, author, timestamp, commit SHA).
3. Extract explicit decisions, commitments, requests, owners, dates, dependencies, blockers, and changed facts.
4. Reconcile revisions by preferring the newest authoritative source while keeping conflicting claims visibly flagged instead of silently overwriting history.
5. Separate directly observed facts from inferred owners, dates, urgency, metrics, or recommendations; mark every inference explicitly as tentative.
6. Format the deliverable with inline source identifiers beside consequential claims and finish with open questions needing human confirmation.

## Gotchas

- Never turn speculation, brainstorming, or secondary commentary into confirmed decisions or verbatim quotes.
- Never invent owners, deadlines, metrics, URLs, or licenses absent from source records.
- Do not send messages, file issues, or mutate external systems without separate user authorization.
