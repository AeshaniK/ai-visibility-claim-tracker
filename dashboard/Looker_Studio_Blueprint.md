# Looker Studio Dashboard Blueprint
## AI Visibility & Claim-Verifiability Tracker
### MKT 7970-02 MS Marketing Capstone | Aeshani Kumar

---

## DATA SOURCE

**Sheet:** Brand Scores (from `collection-log-looker-ready.xlsx`, uploaded to Google Sheets)

| Column | Type | Use |
|--------|------|-----|
| response_id | Text | Row key |
| brand | Text | Dimension: brand name |
| on_watchlist | Text | Filter: Yes/No |
| mention_position | Number | Metric: rank position |
| mention_context | Text | Dimension: recommended / mentioned_neutrally / cautioned_against |
| source_cited | Text | Dimension: Yes / No |
| stated_reason | Text | Dimension: evidence_based / attribute_based / prominence_based |
| claim_made | Text | Filter: Yes / No |
| source_type | Text | Dimension: brand_owned / unsourced / independent_editorial / peer_reviewed / regulatory_or_professional_body / retailer_or_review_aggregator |
| standard_check | Text | Dimension: consistent / inconsistent / not_applicable |
| round | Text | Dimension: R1-R8 (helper column) |
| assistant | Text | Dimension: CGP / COP / GEM / PPX (helper column) |
| prompt_id | Text | Dimension: P01-P30 (helper column) |

---

## THEME / STYLING

Apply these in **Theme and Layout** (top menu bar):

| Element | Value |
|---------|-------|
| Canvas background | #FAF8F6 (warm off-white) |
| Font family | Montserrat or Inter (Google Fonts available in Looker) |
| Header accent color | #2D1B4E (deep purple) |
| Primary chart color | #00B4B8 (teal) |
| Secondary colors | #E8A530 (amber), #D4357A (pink), #E86A50 (coral) |
| Body text | #2D2832 |
| Muted text / labels | #7A7580 |

---

## PAGE 1: AI VISIBILITY OVERVIEW

**Purpose:** How visible is each brand across AI assistants?

### Header Bar
- Text box: "AI Visibility Overview" (Montserrat Bold, 20pt, #2D1B4E)
- Subtitle: "Brand mention patterns across 4 AI assistants, 30 prompts, 8 weekly rounds"

### Row 1: Scorecards (4 across the top)

| Scorecard | Metric | How to build |
|-----------|--------|--------------|
| Total Scored Rows | Record Count | Metric: Record Count. No dimension. |
| Brands Tracked | COUNT_DISTINCT(brand) | Metric: brand, Aggregation: Count Distinct |
| Collection Rounds | 8 | Static text box (or COUNT_DISTINCT(round)) |
| AI Assistants | 4 | Static text box (or COUNT_DISTINCT(assistant)) |

Style: Large number (28pt, #00B4B8), small label below (10pt, #7A7580).

### Row 2: Share of Voice Bar Chart

| Setting | Value |
|---------|-------|
| Chart type | Horizontal bar |
| Dimension | brand |
| Metric | Record Count |
| Sort | Record Count, Descending |
| Filter | on_watchlist = "Yes" (to exclude OTHER) |
| Bar color | #00B4B8 (teal) |
| Data labels | ON (show count + percentage) |

### Row 3 Left: Mentions by Assistant (Stacked Bar)

| Setting | Value |
|---------|-------|
| Chart type | Stacked bar (horizontal) |
| Dimension | assistant |
| Breakdown dimension | brand |
| Metric | Record Count |
| Filter | on_watchlist = "Yes" |
| Colors | Assign one per brand from palette |

### Row 3 Right: Mention Context Breakdown (Donut)

| Setting | Value |
|---------|-------|
| Chart type | Donut chart |
| Dimension | mention_context |
| Metric | Record Count |
| Colors | recommended: #00B4B8, mentioned_neutrally: #E8A530, cautioned_against: #D4357A |

### Filter Controls (top right)

| Control | Field | Type |
|---------|-------|------|
| Brand filter | brand | Drop-down, multi-select |
| Assistant filter | assistant | Drop-down, multi-select |
| Round filter | round | Drop-down, multi-select |

---

## PAGE 2: CLAIM VERIFIABILITY

**Purpose:** How transparent and traceable are AI-generated brand claims?

### Header Bar
- Text: "Claim Verifiability Analysis"
- Subtitle: "Source transparency and credibility of AI skincare recommendations"

### Row 1: Scorecards (3 across)

| Scorecard | How to build |
|-----------|--------------|
| % Source Cited | Create calculated field: `SUM(CASE WHEN source_cited = "Yes" THEN 1 ELSE 0 END) / COUNT(*)`. Format as percent. |
| % Brand-Owned Sources | Create calculated field: `SUM(CASE WHEN source_type = "brand_owned" THEN 1 ELSE 0 END) / COUNT(*)`. Format as percent. |
| % Peer-Reviewed | Create calculated field: `SUM(CASE WHEN source_type = "peer_reviewed" THEN 1 ELSE 0 END) / COUNT(*)`. Format as percent. |

### Row 2: Source Type Distribution (Horizontal Bar)

| Setting | Value |
|---------|-------|
| Chart type | Horizontal bar |
| Dimension | source_type |
| Metric | Record Count |
| Sort | Record Count, Descending |
| Filter | Exclude rows where source_type is null |
| Colors | brand_owned: #D4357A, independent_editorial: #00B4B8, peer_reviewed: #2D1B4E, unsourced: #7A7580, regulatory: #E8A530, retailer: #E86A50 |
| Data labels | ON |

### Row 3 Left: Source Type by Assistant (Stacked Bar)

| Setting | Value |
|---------|-------|
| Chart type | 100% stacked bar (horizontal) |
| Dimension | assistant |
| Breakdown dimension | source_type |
| Metric | Record Count |
| Colors | Same as above |

This shows each assistant's credibility profile side by side. Copilot will be overwhelmingly brand_owned. Perplexity will show more independent_editorial.

### Row 3 Right: Source Cited Rate by Assistant (Bar)

| Setting | Value |
|---------|-------|
| Chart type | Bar chart (vertical) |
| Dimension | assistant |
| Metric | Calculated field: % Source Cited (see scorecards) |
| Colors | #00B4B8 |
| Data labels | ON (percentage) |
| Reference line | Add average line across all assistants |

### Filter Controls
Same as Page 1 (brand, assistant, round).

---

## PAGE 3: ASSISTANT BEHAVIOR

**Purpose:** How does each AI assistant differ in recommendation style?

### Header Bar
- Text: "Assistant Behavioral Fingerprints"
- Subtitle: "Distinct recommendation patterns across ChatGPT, Gemini, Copilot, and Perplexity"

### Row 1: Stated Reason by Assistant (100% Stacked Bar)

| Setting | Value |
|---------|-------|
| Chart type | 100% stacked bar (horizontal) |
| Dimension | assistant |
| Breakdown dimension | stated_reason |
| Metric | Record Count |
| Colors | evidence_based: #2D1B4E, attribute_based: #00B4B8, prominence_based: #E8A530 |

### Row 2 Left: Average Rank Position by Brand (Bar)

| Setting | Value |
|---------|-------|
| Chart type | Bar chart (vertical) |
| Dimension | brand |
| Metric | mention_position, Aggregation: Average |
| Sort | Average mention_position, Ascending (lower = better) |
| Filter | on_watchlist = "Yes" |
| Color | #00B4B8 |

### Row 2 Right: Cautioned-Against Brands (Table)

| Setting | Value |
|---------|-------|
| Chart type | Table with bars |
| Dimension | brand |
| Metric | Record Count |
| Filter | mention_context = "cautioned_against" |
| Sort | Record Count, Descending |
| Conditional formatting | Red heatmap on count |

### Row 3: Brand Mentions Over Time (Line Chart)

| Setting | Value |
|---------|-------|
| Chart type | Time series (line) |
| Dimension | round |
| Breakdown dimension | brand |
| Metric | Record Count |
| Filter | on_watchlist = "Yes", exclude "OTHER" |
| Style | Smooth lines, data points ON |

This shows the ranking instability finding: brand positions shifting week over week.

### Filter Controls
Same as other pages.

---

## OPTIONAL PAGE 4: DEEP DIVE TABLE

**Purpose:** Let evaluators and recruiters explore the raw data.

### Interactive Data Table

| Setting | Value |
|---------|-------|
| Chart type | Table with pagination |
| Dimensions | response_id, round, assistant, prompt_id, brand, mention_position, mention_context, source_cited, source_type, stated_reason |
| Rows per page | 25 |
| Sortable | Yes |
| Search bar | ON |

### Filters
All filters from other pages, plus:
- on_watchlist drop-down
- source_type drop-down
- mention_context drop-down

---

## CALCULATED FIELDS TO CREATE

Create these in **Resource > Manage added data sources > Edit > Add a field**:

| Field Name | Formula |
|------------|---------|
| is_source_cited | `CASE WHEN source_cited = "Yes" THEN 1 ELSE 0 END` |
| is_brand_owned | `CASE WHEN source_type = "brand_owned" THEN 1 ELSE 0 END` |
| is_peer_reviewed | `CASE WHEN source_type = "peer_reviewed" THEN 1 ELSE 0 END` |
| pct_source_cited | `SUM(is_source_cited) / RECORD_COUNT()` |
| pct_brand_owned | `SUM(is_brand_owned) / RECORD_COUNT()` |
| assistant_full | `CASE WHEN assistant = "CGP" THEN "ChatGPT" WHEN assistant = "GEM" THEN "Gemini" WHEN assistant = "COP" THEN "Copilot" WHEN assistant = "PPX" THEN "Perplexity" ELSE assistant END` |
| round_number | `CAST(REPLACE(round, "R", "") AS NUMBER)` |

Use `assistant_full` as your dimension instead of `assistant` so charts display readable names.
Use `round_number` for proper numeric sorting of rounds (R1 before R10, etc.).

---

## SETUP CHECKLIST

1. Upload `collection-log-looker-ready.xlsx` to Google Sheets (Brand Scores tab)
2. In Looker: Create > Report > Google Sheets connector > select the sheet
3. Confirm column types (dates as Date, numbers as Number)
4. Create the 7 calculated fields listed above
5. Set Theme and Layout colors
6. Build Page 1, then 2, then 3
7. Add Page 4 if time permits
8. Share the dashboard link (set to "Anyone with the link can view")
