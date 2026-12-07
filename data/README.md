# Data notes

Two CSVs, both collected and cross-checked 2026-12-02 for a
university experiment on multinational global production networks.

## mixue_stores.csv — Mixue Bingcheng 蜜雪冰城

- Per-country rows: Sep 2024 snapshot from the Feb 2025 HKEX
  prospectus (stock 2097). Indonesia 2,667 + Vietnam 1,304 = 82.9%
  of overseas.
- `Stores_2025YE_est`: secondary estimates only (Xueqiu Nov 2026
  analysis), not company disclosures.
- Totals: 59,823 global / 55,356 mainland China / 4,467 overseas
  at 2025 year-end (Mixue 2025 annual report). Overseas fell by a
  net 428 during 2025.
- Known gap: the 11 per-country rows sum to 4,786 vs the
  prospectus overseas total of 4,792 — a 6-store gap the prospectus
  does not explain. Do not force the sum.

## starbucks_stores.csv — Starbucks 星巴克

- All figures FY2025 (ended 2025-09-28), Starbucks FY2025 10-K,
  Item 1 (SEC filing).
- US total is 16,860 (10,047 company-operated + 6,813 licensed),
  **not** 16,864 as some secondary sources state.
- China (~8,011) and Japan (~2,077) totals are secondary figures:
  the 10-K hides their licensed stores inside "All Other". Use
  with "~".
- Latin America (1,813) is a region and "All Other" (4,447) a
  residual across ~70 markets — neither is a country; do not plot
  them as points.
- Global total 40,990 in 89 markets; 52% company-operated /
  48% licensed.
