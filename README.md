# AI Visibility and Claim-Verifiability Tracker for Consumer Skincare Brands

**MKT 7970-02 MS Marketing Capstone | Wright State University**
Aeshani Kumar | December 2026

---

## What This Project Does

This project tracks how four AI assistants (ChatGPT, Gemini, Copilot, and Perplexity) represent consumer skincare brands to prospective buyers. Over eight weekly collection rounds, 30 customer-intent prompts were posed to each assistant across 10 competing brands, producing 3,661 scored data rows.

Every response was coded against a three-layer rubric:

- **Layer 1 (Visibility):** Was the brand named, in what position, how was it framed?
- **Layer 2 (Stated Reason):** Why did the AI recommend it? (evidence-based, attribute-based, prominence-based, or none given)
- **Layer 3 (Claim Verifiability):** Is the claim traceable to a credible source, or stated bare?

The central finding: 68.9% of source-type classifications traced to brand-owned marketing material. Only 4.7% pointed to independent editorial sources and 0.9% to peer-reviewed literature.

---

## Repository Contents

| File | Description |
|------|-------------|
| `collection-log-complete.xlsx` | Full dataset: 720 responses, 3,661 scored brand mentions, all 8 rounds |
| `collection-log-looker-ready.xlsx` | Looker Studio-ready version with helper columns (round, assistant, prompt_id) |
| `Aeshani_Kumar_Final_Report.docx` | Final written report (23 pages, 6 exhibits) |
| `Aeshani_Kumar_Case_Study.pdf` | One-page recruiter-facing case study |
| `AI_Visibility_Tracker_Presentation.pptx` | Presentation deck |
| `prompts.yaml` | The 30 customer-intent prompts by category |
| `brands.yaml` | The 10 watchlist brands with market segments |
| `rubric.yaml` | The three-layer scoring rubric definition |
| `RUNBOOK.md` | Step-by-step collection protocol for replication |
| `Looker_Studio_Blueprint.md` | Dashboard build specification (data source, charts, filters, theme) |

---

## How to Read the Dashboard

**Live dashboard:** [AI Visibility Tracker on Looker Studio](https://datastudio.google.com/reporting/a2a62b86-14c2-4e2d-a490-1edc93727c47)

### Default View

The dashboard opens filtered to the **10 watchlist brands**. Top-line scorecards (1,382 watchlist mentions, 72.6% brand-owned sourcing) reflect this filtered view.

### Filters

| Filter | What It Does |
|--------|-------------|
| **Watchlist Only** | Toggle between the 10 watchlist brands (default) and the full 238-brand dataset |
| **Assistant** | Filter by AI assistant (ChatGPT, Gemini, Copilot, Perplexity) |
| **Round** | Filter by collection round (R1 through R8) |
| **Prompt Category** | Filter by prompt type (open-recommendation, concern, ingredient, budget, comparison, claim-check, sustainability, social) |

### Which Charts Respect Filters vs. Locked to Watchlist

| Chart | Responds to Filters? | Notes |
|-------|---------------------|-------|
| **Share of Voice** | Locked to watchlist brands | Chart-level filter; always shows the 10 watchlist brands regardless of the Watchlist Only toggle |
| **Watchlist Visibility** | Locked to watchlist brands | Same chart-level filter |
| **Source Type Mix** | Yes, responds to all filters | Includes all 3,661 mentions so the full source-attribution picture is visible |
| **Mention Context** | Yes, responds to all filters | |
| **Stated Reason** | Yes, responds to all filters | |

### Where the Numbers Reconcile with the Report

| Dashboard Number | Report Reference | Value |
|-----------------|-----------------|-------|
| Total scored rows | Methodology section | 3,661 |
| Watchlist mentions | Findings section | 1,382 (37.7% of total) |
| Brand-owned sourcing (watchlist) | Findings section | 72.6% |
| Source cited: Yes | Findings section | 11.8% (433 of 3,661) |
| Distinct brands | Methodology section | 238 |

---

## Scoring Rubric Summary

**Eight prompt categories** span the consumer decision journey:

| Category | Prompts | Tests |
|----------|---------|-------|
| Open-Recommendation | P01-P03 | Baseline brand visibility |
| Skin Concern | P04-P09 | AI personalization by condition |
| Ingredient | P10-P14 | Attribute-level retrieval |
| Budget & Value | P15-P18 | Price-sensitivity framing |
| Brand Comparison | P19-P21 | Head-to-head behavior |
| Claim Check | P22-P26 | Claim verifiability (core research question) |
| Sustainability | P27-P28 | Ethical and environmental positioning |
| Social / Channel | P29-P30 | Whether social-media buzz translates to AI visibility |

**Source-type classifications:**
brand_owned | peer_reviewed | independent_editorial | retailer | regulatory | unsourced

**Intracoder reliability:** 87.3% overall agreement (2,027 of 2,322 paired judgments across a 10% re-coded sample).

---

## Replication

To run this audit on a different product category:

1. Define your brand watchlist and market segments (`brands.yaml`)
2. Write 30 customer-intent prompts across the eight categories (`prompts.yaml`)
3. Lock the scoring rubric before collection begins (`rubric.yaml`)
4. Follow the collection protocol in `RUNBOOK.md` for each weekly round
5. Score responses in `collection-log-complete.xlsx` using the rubric
6. Upload the Looker-ready file to Google Sheets and build the dashboard per `Looker_Studio_Blueprint.md`

---

## Tools Used

- **Data collection:** ChatGPT (OpenAI), Gemini (Google), Copilot (Microsoft), Perplexity
- **Logging and scoring:** Google Sheets
- **Dashboard:** Looker Studio
- **Report and presentation:** Claude Code (document generation assistance)
- **Analysis:** Excel

---

## AI Usage Statement

AI appears in this project in two distinct roles:

**As the object of study:** ChatGPT, Gemini, Copilot, and Perplexity are what this project measures. Their outputs are the raw data. No assumption is made that their answers are correct; auditing their reliability is the point.

**As build assistance:** Claude and Claude Code assisted with document formatting, chart generation, and pressure-testing the scoring rubric against edge cases. Every finding traces to data collected and scored against a rubric defined before collection began.

---

## License

This repository is shared for academic and professional portfolio purposes.
