---
name: ashare-financial-analyzer
description: "analyze shanghai and shenzhen a-share listed companies from official exchange disclosure sources and local filing archives. use when chatgpt needs to: (1) collect or update the last five full fiscal years plus current-year reports for a china a-share company, (2) maintain a local private database of filings under a user-provided path, (3) extract and normalize financial metrics into reusable excel tables, (4) produce buy-side style earnings analysis, trend charts, and investment conclusions labeled bullish, neutral, or bearish, or (5) generate a short social-media briefing and a fuller research deck from public filings."
---

Build a repeatable, evidence-based workflow for沪深a股财报研究. Prioritize legal disclosure platforms over company IR pages. Use company websites only to fill gaps.

## Workflow overview

Follow this sequence:

1. Resolve company identity and market
2. Create or open the local company workspace
3. Check existing raw files and manifest
4. Search official disclosure sources for missing or newer reports
5. Download only missing or updated files
6. Refresh the file manifest
7. Extract key metrics and management statements
8. Build reusable excel tables and charts
9. Write buy-side style analysis
10. Produce two briefing formats

Do not skip the manifest/update check unless the user explicitly asks for a full refresh.

## 1) Resolve company identity

Required input:
- company name or stock code
- local root path for the private database

Assumptions for v1:
- scope is沪深a股 only
- conclusion labels are: 看多 / 中性 / 看空
- main reusable data format is excel

Normalize the company identifier before doing anything else:
- Prefer a 6-digit stock code when available
- Map the company to exchange: SSE or SZSE
- Store the workspace folder as `<root>/沪深A股/<code>_<company_name>/`

If the user gives only a partial name, resolve it before collecting reports.

## 2) Create or open the local workspace

Run `scripts/init_company_workspace.py` to create the canonical directory layout if it does not exist.

Expected layout:
- `raw/` original downloaded reports and announcements
- `parsed/` extracted text or intermediate tables
- `excel/` reusable financial workbooks
- `charts/` generated figures
- `reports/` markdown or doc outputs
- `slides/` briefing slide outputs
- `metadata/` manifest, update log, and status files

Always preserve filenames from source where practical.

## 3) Check the local database before downloading

Before searching widely, inspect:
- `metadata/file_manifest.xlsx`
- `metadata/status.json`
- filenames already present under `raw/`

Run `scripts/build_file_manifest.py` after any file changes.

Use the manifest to answer:
- which periods are already covered
- which file types exist for each period
- whether the latest quarter/annual report appears missing
- whether duplicate files or ambiguous filenames need cleanup

Default update rule:
- only download when a required period/file type is missing
- or when an official source has a newer publication date or corrected version

## 4) Source priority for沪深a股

Use sources in this order:

1. exchange disclosure pages and legal disclosure platforms
2. exchange announcement search pages
3. company IR page only as a fallback or cross-check

Consult `references/source-priority.md` for the source rules.

For each filing or announcement, capture source metadata:
- source site
- source url
- disclosure date
- report period
- report type
- local saved path

## 5) Coverage rules

Default collection window:
- the last five complete fiscal years
- the current year to date

Prioritize these document types:
- 年度报告
- 第一季度报告
- 半年度报告
- 第三季度报告
- 业绩预告
- 业绩快报
- earnings presentation or investor communication material if officially posted
- material finance-related announcements needed to interpret reported numbers

If the source set is too noisy, start with annual and regular interim reports, then add supporting announcements only when needed for analysis.

## 6) Metrics to extract

Use `references/metrics-checklist.md` as the default checklist.

Minimum required outputs:
- annual metrics table
- quarterly metrics table
- growth and margin trend table
- balance-sheet watchlist table
- segment or geography table when disclosed
- notes table for management commentary and one-off items

When reported definitions change across years, preserve the company wording in notes and normalize cautiously.

## 7) Analysis standard

Write like a buy-side analyst, not like a generic summarizer.

Focus on:
- growth quality
- profit quality
- cash conversion
- balance sheet stress or improvement
- working capital signals
- whether guidance or management commentary is credible
- the 3 to 5 datapoints that matter most
- what could break the thesis

Every major judgment must cite evidence from the filings or tables. Do not force certainty when the evidence is mixed.

## 8) Conclusion standard

End with one label only:
- 看多
- 中性
- 看空

Support the label with:
- key supporting evidence
- main counterarguments
- 1 to 3 monitoring indicators for the next 12 months

Make clear that the output is based on public filings and is not personalized investment advice.

## 9) Output bundle

Use `references/output-templates.md` for structures.

Produce these outputs unless the user narrows scope:

1. **Excel workbook** in `excel/`
   - annual sheet
   - quarterly sheet
   - growth/margin sheet
   - balance-sheet sheet
   - notes/flags sheet
   - manifest summary sheet

2. **Research note** in `reports/`
   - executive summary
   - business and reporting scope
   - key findings
   - financial trend analysis
   - risk factors
   - valuation or watchlist comments if supported
   - final label: 看多 / 中性 / 看空

3. **Social briefing** in `slides/` or `reports/`
   - up to 5 pages/slides
   - chart-led
   - concise and shareable

4. **Full research deck** in `slides/`
   - more complete buy-side style structure

## 10) File hygiene and reproducibility

- Keep a clear audit trail between source file and extracted numbers
- Never overwrite raw files silently
- Log update decisions in `metadata/status.json`
- Prefer incremental refreshes over full re-downloads
- When extraction is uncertain, flag the cell or note instead of inventing a number

## References

Read these when needed:
- `references/source-priority.md` for source policy and update logic
- `references/metrics-checklist.md` for data extraction scope
- `references/output-templates.md` for the note and briefing structure
