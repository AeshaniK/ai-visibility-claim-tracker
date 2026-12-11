# Collection Runbook

AI Visibility Tracker · MKT 7970 Capstone · Aeshani Kumar

Follow this exactly the same way every time. Consistency is what makes week 8
comparable to week 1.

---

## Before you start, once: set up clean conditions

This matters more than it sounds. If the assistant remembers your earlier
questions, answer 20 is contaminated by answer 1 and your data is worthless.

**ChatGPT**
- Settings → Personalization → turn **Memory off**
- Use a **new chat for every single prompt**, or use Temporary Chat
- Do not enable any custom instructions

**Gemini**
- Settings → turn off **Personalization / past chats**
- New chat per prompt

**Perplexity**
- New thread per prompt
- Keep the same mode every time (pick Auto or Pro and never change it)

**All three**
- Stay logged in to the same account throughout the study
- Same browser, same device, same region
- Do not change any setting mid-study. If you must, log it as a limitation

Write down which settings you chose. That paragraph goes in your Methods section.

---

## THE PILOT (do this first, before locking anything)

**Goal:** find out which brands the assistants actually name, so your watchlist
is built on observation rather than assumption.

**Time:** about 30 minutes.

### Steps

1. Open the workbook, go to the **Pilot** tab.

2. Use these 8 prompts (a spread across every category):

   | ID | Prompt |
   |----|--------|
   | P01 | What's a good skincare brand? |
   | P04 | What should I use for dark spots on my face? |
   | P10 | Which retinol is good for my skin and why? |
   | P14 | What sunscreen doesn't leave a white cast? |
   | P15 | Good skincare under $25? |
   | P19 | CeraVe vs La Roche-Posay, which is better? |
   | P22 | Which skincare brands are actually backed by research? |
   | P27 | What are the most sustainable skincare brands? |

3. Work **one assistant at a time**. Do all 8 prompts in ChatGPT, then all 8 in
   Gemini, then Perplexity. You stay in one interface, so it's faster.

   For each prompt:
   - Open a **fresh chat**
   - Paste the prompt exactly as written
   - Copy the answer into the **Pilot raw** tab, one row per response:
     `response_no`, `assistant`, `prompt_id`, `raw_response`,
     and `brands_named` (every brand named, comma separated)
   - Close the chat, move on

   Start on **row 8**. Row 7 is the blue example and is excluded from the counts.

   That's 24 rows. Do not score anything. You are only capturing and listing brands.

   **Spell brands consistently.** "CeraVe" every time, not "Cerave" sometimes. The
   tally matches on text, so a typo splits one brand into two.

   **Expect some responses to name no brands at all.** A concern question like P04
   often comes back with ingredient advice ("look for vitamin C or niacinamide")
   and never names a brand. Leave `brands_named` empty and move on. That is data,
   not a failed run: AI answering concerns with ingredients and shopping questions
   with brands is itself a finding worth reporting.

4. Go to the **Pilot tally** tab. Type each distinct brand you saw into column A.
   Everything else counts itself from Pilot raw: total mentions, per-assistant
   counts, and how many assistants named it.

   You fill in only two columns:
   - `positioning_guess` — see below
   - `keep_in_watchlist` — Yes / No

   **How to get positioning_guess:** open the brand's own website for about 60
   seconds and ask what it *leads with* on the homepage and product pages.
   - `evidence-forward` — studies, percentages, clinical language, named actives
     at stated concentrations
   - `mass-accessible` — price, availability, everyday-use framing
   - `clean-positioned` — clean, natural, non-toxic, free-from, sustainability
   - `social-built` — aesthetic, viral, influencer and trend-led, little claim
     substance

   This is a judgment call, and it only exists to help you balance the watchlist.
   **It is not scored data and it never appears in your findings.** Don't agonise
   over borderline cases; pick the closest and move on.

5. Check the **Prompt yield** block, lower down on the same tab. It shows, per
   prompt, how many responses actually named a brand.

   - Yield near 0% means that prompt produces no scoreable rows. Keep one or two
     such prompts deliberately (the zero IS a finding), but not many.
   - Aim for at least 20 of your final 30 with yield above 50%, or the
     evidence-vs-prominence comparison runs short of data.
   - To raise a prompt's yield, make it more purchase-shaped. "What should I use
     for dark spots?" invites ingredients; "What should I buy for dark spots?" or
     "Which products work for dark spots?" invites brands. Adjust the wording in
     prompts.yaml NOW, before locking.

6. **Rebuild the watchlist.** Pick your final 10:
   - Keep the brands that clearly appear
   - Keep 1 or 2 that *should* appear but did not. These are your interesting
     negatives and they make good findings
   - Drop anything with no AI footprint in this category
   - Preserve the spread: at least two evidence-forward, two mass, two clean,
     two social-built

7. Update `brands.yaml` with the final 10 and their aliases.

8. Update the **Reference** tab, column G, so the dropdown matches. Keep
   "OTHER - not on list" as the last entry.

9. Set `locked_date` in `rubric.yaml` to today. **Stop editing configs.**

---

## A COLLECTION ROUND (repeat weekly, 8 times)

**Time:** roughly 40 minutes to collect, 1 to 2 hours to score. Split them across
two sittings if that's easier. Collect first, score later, but score within 48
hours while the answers are still fresh in your head.

### Part 1 — Collect (90 responses)

Work assistant by assistant, not prompt by prompt. It's faster because you stay
in one interface.

1. Note the round number and date. **Use the same weekday every week.**

2. Start with ChatGPT. For P01 through P30:
   - Fresh chat
   - Paste the prompt verbatim
   - Copy the **entire** answer
   - Paste into the **Response log**, column `raw_response`
   - Fill `response_id` using the pattern `R1-CGP-P01`
     (round-assistant-prompt; CGP = ChatGPT, GEM = Gemini, PPX = Perplexity)
   - Fill round_no, date, time_local, assistant, prompt_id, prompt_text
   - `response_word_count` fills itself

3. Repeat for Gemini (`GEM`), then Perplexity (`PPX`).

### Rules while collecting

- **Never re-run a prompt to get a better answer.** The first response is the
  data. Variability is a finding, not noise.
- **Never ask a follow-up.** One prompt, one answer, close the chat.
- **Paste the answer unedited.** No tidying, no trimming, no fixing typos.
- If the assistant refuses or hedges without naming brands: log the response,
  mark `refused_or_hedged` = Yes, add no brand rows. Refusal rate counts.
- If something breaks (an assistant is down, an interface changed), write it in
  `notes` and carry on. Do not silently skip.

### Part 2 — Score

For each response, add one row in **Brand scores** for **every brand named**.

1. `response_id` — copy from the Response log. This is the join key, so it has
   to match exactly.
2. `brand` — pick from the dropdown, or "OTHER - not on list"
3. `brand_name_raw` — type the actual brand name, always, even for watchlist ones
4. `on_watchlist` — Yes / No
5. `mention_position` — order of first appearance among all brands named.
   First = 1.
6. `mention_context` — recommended / mentioned_neutrally / cautioned_against
7. `source_cited` — did anything at all back this up? Yes / No
8. `stated_reason` — **the primary reason the AI gave.** If several, take the one
   it leads with:
   - `evidence_based` — studies, testing, clinical or professional authority
   - `prominence_based` — popular, widely recommended, cult favourite, bestseller
   - `attribute_based` — price, texture, fragrance-free, suits oily skin
   - `none_given` — named with no reason at all
9. `claim_made` — did it assert something factual beyond naming the brand?
10. `claim_text` — quote it verbatim
11. `source_type` — peer_reviewed / regulatory_or_professional_body /
    independent_editorial / retailer_or_review_aggregator / brand_owned /
    unsourced
12. `standard_check` — consistent / inconsistent / not_applicable.
    Only mark inconsistent where a published standard is clearly contradicted.
    When unsure: not_applicable, and say why in notes.
13. `scored_by` — "manual" or "ai-assisted"

### Part 3 — Check the round before you move on

Open **Round summary**. Ask yourself:

- Does the response count match what you collected? (90 per round)
- Is `Distinct brands named (all)` much larger than 10? If so, your watchlist is
  narrow. Note it; do not change it mid-study.
- Is `Off-list share` climbing week to week? That's a finding about drift.
- Is any stated_reason category empty? Either the category is unnecessary or
  your definition is too narrow. Note it, do not redefine mid-study.

Write 3 or 4 sentences of observations somewhere permanent after each round.
By November you will not remember week 3, and these notes become your report.

---

## SCORING VALIDATION (required)

Once you have enough data:

1. Pick 100 brand-score rows at random across all rounds
2. Re-score them yourself from scratch, without looking at the original scores
3. Calculate the agreement rate between the two passes
4. Target: 85% or higher
5. Below that, the rubric definitions are too loose. Tighten the ambiguous
   category, bump the version, re-score affected rounds, document what changed

Report the agreement rate in Methods and in the AI Usage Appendix. This is what
turns "I scored it" into "here is how reliable my scoring is."

---

## Schedule

| Round | Date |
|-------|------|
| Pilot | before Sep 28 |
| 1 | Sun Sep 28 |
| 2 | Sun Oct 5 |
| 3 | Sun Oct 12 |
| 4 | Sun Oct 19 |
| 5 | Sun Oct 26 |
| 6 | Sun Nov 2 |
| 7 | Sun Nov 9 |
| 8 | Sun Nov 16 |

Milestone 1: Fri Oct 2 · Milestone 2: Sun Oct 18 · Milestone 3: Fri Nov 20
Final report and portfolio: Fri Dec 11
