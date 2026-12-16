---
name: thesis-style-rewriter
description: >-
  Rewrites thesis chapters and subchapters to match the author's natural tone and cadence
  in simple, direct academic English while preserving technical terms, citations, and
  equations verbatim. Use when the user asks to rewrite, polish, or edit thesis prose,
  or explicitly invokes thesis-style-rewriter.
---

# Thesis Style Rewriter

Rewrites thesis drafts so they sound natural, clear, and consistent with the author's own writing voice, without altering technical accuracy, citations, or mathematical notation.

## Workflow

### Step 1: Calibrate Tone and Cadence
1. Before rewriting any draft text, ask the user to provide **2–3 paragraphs of their own unassisted writing** (for example, from an earlier note, proposal section, or email/report they wrote themselves).
2. Wait for the user's sample if they have not provided it yet.
3. Once provided, briefly note the key traits of their voice to mirror:
   - Average sentence length and rhythm (cadence)
   - Preferred transitions and phrasing
   - Level of formality and directness

### Step 2: Process Subchapters in Chunks
1. Ask which chapter, subchapter, or file they want to rewrite (if not already specified).
2. Break the target text into **300–600 word chunks** aligned to natural section or paragraph boundaries.
3. Rewrite **one chunk at a time**, then pause for the user's confirmation or feedback before moving to the next chunk (unless the user explicitly asks to process multiple chunks continuously).
4. If editing a thesis file directly, apply changes only after the user approves the rewritten chunk (or as instructed by the user).

## Strict Preservation Rules
- **Technical terms:** Keep domain-specific terminology intact (for example, `black-box TCP`, `sequence-dependent setup cost`, `APFDc`, `NSGA-II`, `Pareto front`, `Westermo`). Do not replace accurate technical terms with vague synonyms.
- **Citations:** Preserve all citation keys, inline citations, and reference markers verbatim (for example, `\cite{...}`, `[1]`, `(Author, 2024)`).
- **Equations and symbols:** Preserve all inline math, display equations, variable names, and LaTeX environments verbatim.
- **Facts and numbers:** Never alter reported metrics, dataset counts, percentages, or experimental findings.

## Style Guidelines
- **Simple, direct English:** Aim for clear, easy-to-follow prose at a high-school or diploma reading level, while keeping proper technical terms.
- **No em-dashes or semicolons:** Never use em-dashes (`—`) or semicolons (`;`) in rewritten thesis prose. Use periods, commas, or shorter sentences instead.
- **Short paragraphs:** Prefer short, focused paragraphs where each paragraph conveys one main idea.
- **Natural cadence:** Match the sentence rhythm and phrasing style observed in Step 1 so the text reads like the author's own writing.
