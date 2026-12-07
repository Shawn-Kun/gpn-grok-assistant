# GPN Assistant — Mixue vs Starbucks, answered by Grok

A small open-source project from a university geography/GIS course
experiment: **the global production networks of two beverage
multinationals, Mixue Bingcheng vs Starbucks.**

It ships two things:

1. **A verified dataset** (`data/`) — country-level store counts for
   both companies, traced to primary sources:
   - Mixue: Feb 2025 HKEX prospectus (Sep 2024 snapshot) + 2025
     annual report
   - Starbucks: FY2025 10-K filed with the SEC
2. **A Grok-powered Q&A tool** (`gpn_assistant.py`) — asks Grok
   (xAI API, `grok-4.7`) questions about the dataset, with a system
   prompt that forbids answering from anything but the tables. A
   `--summary` mode prints the key facts with no API call, and
   `plot.py` draws a top-10 comparison chart offline.

## Why this exists

Coursework usually ends in a slide deck. This turns the same data
into something reusable: anyone studying the globalisation of food
retail can cite the tables, re-plot them, or ask the assistant
questions like *"Which overseas market is Mixue most concentrated
in?"* and get an answer grounded in the numbers, with the data
time point attached.

## Quick start

```bash
pip install -r requirements.txt
python gpn_assistant.py --summary        # no API key needed
python plot.py                            # writes mixue_vs_starbucks_top10.png

export XAI_API_KEY="xai-..."             # get one at https://console.x.ai
python gpn_assistant.py "Compare the two companies' China strategies"
```

Notes:

- The xAI API bills per token (Grok 4.7: $2.00 / $6.00 per million
  input / output tokens). There is no free API credit; top up a
  small amount first and set a spending limit in the console.
- The assistant answers **only** from `data/`. Figures missing from
  the tables are reported as unknown, not estimated.

## Key findings (from the data)

- Mixue: 59,823 stores worldwide at end-2025, but 92.5% are in
  mainland China; overseas (4,467) is 82.9% Indonesia + Vietnam
  (Sep 2024 snapshot).
- Starbucks: 40,990 stores in 89 markets (FY2025); US 16,860
  (41.1%) + China ~8,011 (19.5%) = 61% dual-core; 52%
  company-operated / 48% licensed.
- Mixue has more stores, Starbucks revenue is ~7–8x larger:
  franchised low-price volume vs premium dual-core scale.

## Data honesty notes

- **Time points differ and are labelled everywhere.** Mixue
  per-country figures are Sep 2024; Mixue totals are 2025
  year-end; Starbucks is FY2025 (ended 2025-09-28). Never mix
  them on one map without labelling.
- Blank cells are gaps, not zeros. Secondary estimates (e.g. Mixue
  2025 year-end per-country splits, Starbucks China/Japan totals)
  are marked as such in the `Note` column.
- Starbucks' 10-K only splits out 9 markets exactly; Latin
  America and "All Other" are regions/residuals and must not be
  plotted as single points.

## License

MIT — see `LICENSE`. Data itself is factual store counts from
public filings; sources are cited per row in the CSVs.
