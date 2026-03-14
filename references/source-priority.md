# Source priority

## V1 market scope
- 沪深A股 only

## Preferred source order
1. Shanghai Stock Exchange and Shenzhen Stock Exchange disclosure pages, announcement pages, and official search results
2. Legally recognized disclosure platforms used by the exchanges
3. Company investor-relations pages only as fallback or cross-check

## Practical rule
- Start from the exchange that matches the listing code
- Use company pages only to fill gaps such as investor presentation materials not clearly surfaced on the exchange site
- Do not treat commercial aggregator sites as primary sources

## Update decision rule
Download a file only when one of these is true:
- the required report period is missing locally
- the report type is missing locally for a covered period
- the official source shows a newer disclosure date
- the official source shows a corrected, revised, or replacement filing

## Minimum metadata to save
- company code
- company name
- exchange
- disclosure date
- report period
- report type
- source site
- source url
- local relative path
- file hash if available

## Default report coverage
Core:
- 年报
- 一季报
- 半年报
- 三季报

Add when material:
- 业绩预告
- 业绩快报
- investor presentations
- material finance-related announcements needed to explain major changes
