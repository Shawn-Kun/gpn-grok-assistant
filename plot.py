#!/usr/bin/env python3
"""Plot top-10 store counts per company from ./data (no API key needed).

Usage: python plot.py  -> writes mixue_vs_starbucks_top10.png
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name, key, skip):
    path = os.path.join(HERE, "data", name)
    with open(path, encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f)
                if r["Country_EN"] not in skip and r[key]]
    rows.sort(key=lambda r: int(r[key]), reverse=True)
    return rows[:10]


def main():
    mixue = load("mixue_stores.csv", "Stores_Sep2024",
                 {"Overseas_subtotal_map", "Overseas_total", "China_mainland",
                  "Overseas_2025YE", "Global_total_2025YE"})
    sbux = load("starbucks_stores.csv", "Total",
                {"Latin America (region)", "All Other (residual)",
                 "Siren Retail", "Global_total"})
    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharex=False)
    for ax, rows, key, title, color in [
            (axes[0], mixue, "Stores_Sep2024",
             "Mixue overseas stores (Sep 2024)", "#e8590c"),
            (axes[1], sbux, "Total",
             "Starbucks stores by country (FY2025)", "#00704a")]:
        labels = [r["Country_EN"] for r in rows][::-1]
        vals = [int(r[key]) for r in rows][::-1]
        ax.barh(labels, vals, color=color)
        ax.set_title(title)
        for i, v in enumerate(vals):
            ax.text(v, i, f" {v:,}", va="center", fontsize=9)
    fig.tight_layout()
    out = os.path.join(HERE, "mixue_vs_starbucks_top10.png")
    fig.savefig(out, dpi=150)
    print("wrote", out)


if __name__ == "__main__":
    main()
