#!/usr/bin/env python3
"""GPN Assistant — ask questions about the Mixue vs Starbucks global
production network dataset, answered by Grok (xAI API).

The dataset is real coursework data: country-level store counts for
Mixue Bingcheng (from its Feb 2025 HKEX prospectus, Sep 2024 snapshot)
and Starbucks (from its FY2025 10-K, SEC filing), collected and
cross-checked for a university geography/GIS experiment on the global
production networks of multinational companies.

Usage:
    export XAI_API_KEY="xai-..."
    python gpn_assistant.py "Which overseas market is Mixue most concentrated in?"
    python gpn_assistant.py --summary          # print key facts, no API call
    python gpn_assistant.py --model grok-4.7 "Compare the two companies' China strategies"

The assistant only answers from the CSV data in ./data. Anything not in
the data is flagged as unknown instead of guessed.
"""

import argparse
import csv
import json
import os
import sys
import urllib.request

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
API_URL = "https://api.x.ai/v1/chat/completions"
DEFAULT_MODEL = "grok-4.7"

SYSTEM_PROMPT = """You are a geography teaching assistant helping a student analyse
the global production networks of two beverage multinationals, Mixue
Bingcheng and Starbucks. Answer ONLY from the store-count tables
provided below. Every number you cite must come from those tables;
if a figure is not in the tables, say it is not in the dataset
instead of estimating it. Always state the data time point with any
figure (Mixue: Sep 2024 snapshot unless marked 2025 year-end;
Starbucks: FY2025 ended 2025-09-28). Keep answers short and in the
same language as the question (Chinese or English)."""


def load_tables():
    tables = {}
    for name in ("mixue_stores.csv", "starbucks_stores.csv"):
        path = os.path.join(DATA_DIR, name)
        with open(path, encoding="utf-8") as f:
            tables[name] = list(csv.DictReader(f))
    return tables


def tables_as_text(tables):
    out = []
    for name, rows in tables.items():
        out.append(f"## {name}")
        out.append(" | ".join(rows[0].keys()))
        for r in rows:
            out.append(" | ".join(str(v) for v in r.values()))
    return "\n".join(out)


def summary(tables):
    mixue = tables["mixue_stores.csv"]
    sbux = tables["starbucks_stores.csv"]
    mixue_overseas = [r for r in mixue if r["Country_EN"] not in
                      ("Overseas_subtotal_map", "Overseas_total",
                       "China_mainland", "Overseas_2025YE", "Global_total_2025YE")]
    sbux_countries = [r for r in sbux if r["Country_EN"] not in
                      ("Latin America (region)", "All Other (residual)",
                       "Siren Retail", "Global_total")]
    lines = [
        "Mixue Bingcheng (Sep 2024 snapshot, HKEX prospectus):",
        f"  overseas stores: 4,792 in 11 countries; "
        f"Indonesia {mixue[0]['Stores_Sep2024']} + Vietnam {mixue[1]['Stores_Sep2024']} "
        f"= 83% of overseas.",
        "  2025 year-end: 59,823 stores worldwide (55,356 mainland China + "
        "4,467 overseas, 7.5%).",
        "Starbucks (FY2025, ended 2025-09-28, 10-K):",
        f"  40,990 stores in 89 markets; US {sbux[0]['Total']} (41.1%), "
        f"China ~{sbux[1]['Total']} (19.5%).",
        "  52% company-operated / 48% licensed.",
        "",
        "Headline contrast: Mixue has more stores, but Starbucks revenue is "
        "~7-8x larger; Mixue is China 92.5% + Southeast Asia beachhead, "
        "Starbucks is US+China dual-core (61%) + global dispersion.",
    ]
    return "\n".join(lines)


def ask_grok(question, tables, model):
    api_key = os.environ.get("XAI_API_KEY")
    if not api_key:
        sys.exit("No XAI_API_KEY set. Get one at https://console.x.ai "
                 "(top up a small amount first — there is no free API credit), "
                 "then: export XAI_API_KEY='xai-...'")
    body = json.dumps({
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": tables_as_text(tables) + "\n\nQuestion: " + question},
        ],
        "temperature": 0.2,
    }).encode("utf-8")
    req = urllib.request.Request(
        API_URL, data=body,
        headers={"Authorization": f"Bearer {api_key}",
                 "Content-Type": "application/json"},
        method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        sys.exit(f"API error {e.code}: {e.read().decode('utf-8', 'replace')[:300]}")
    print(data["choices"][0]["message"]["content"])


def main():
    p = argparse.ArgumentParser(description="Ask Grok about the Mixue vs Starbucks GPN dataset.")
    p.add_argument("question", nargs="?", help="question to ask")
    p.add_argument("--summary", action="store_true", help="print key facts, no API call")
    p.add_argument("--model", default=DEFAULT_MODEL, help=f"Grok model (default {DEFAULT_MODEL})")
    args = p.parse_args()
    tables = load_tables()
    if args.summary or not args.question:
        print(summary(tables))
        return
    ask_grok(args.question, tables, args.model)


if __name__ == "__main__":
    main()
