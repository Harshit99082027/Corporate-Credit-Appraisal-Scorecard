"""Simulated vintage delinquency roll-rate early warning for a digital lending book.

Question: how early can a deteriorating vintage be flagged from months-on-book
(MOB) roll rates, which channel drives it, and what does a corrective tightening
trigger save versus waiting for 90+ DPD to print?
All data are simulated with a fixed seed; no real portfolio data are used.
Run: python3 analysis.py  -> writes summary.json beside this file.
"""
import json
import os

import numpy as np

SEED = 20270102
VINTAGES = 12          # monthly origination cohorts
MOB_MAX = 9
CHANNELS = ["app_direct", "merchant_emi", "affiliate"]
SHARE = np.array([0.45, 0.35, 0.20])


def main():
    rng = np.random.default_rng(SEED)
    rows = []
    for v in range(VINTAGES):
        n_total = int(rng.normal(22000, 1500))
        # Affiliate quality deteriorates from vintage 8 (index 7) as a partner
        # loosens pre-screening; other channels stay stable.
        affiliate_shock = 0.0 if v < 7 else 0.011 * (v - 6)
        for ci, ch in enumerate(CHANNELS):
            n = int(n_total * SHARE[ci])
            base_30 = {"app_direct": 0.021, "merchant_emi": 0.027, "affiliate": 0.034}[ch]
            if ch == "affiliate":
                base_30 += affiliate_shock
            # MOB curve: 30+ DPD rises to MOB 4 then cures/flattens
            curve = np.array([0.25, 0.62, 1.0, 1.18, 1.24, 1.22, 1.18, 1.15, 1.13, 1.12])
            rate30 = np.clip(base_30 * curve + rng.normal(0, 0.0012, MOB_MAX + 1), 0.001, None)
            # Roll rates: share of 30+ that rolls to 60+, then 90+
            roll_30_60 = 0.46 + (0.10 if ch == "affiliate" and v >= 7 else 0.0) + rng.normal(0, 0.015)
            roll_60_90 = 0.58 + rng.normal(0, 0.015)
            rate90_mob6 = rate30[4] * roll_30_60 * roll_60_90 * 1.55 * float(np.exp(rng.normal(0, 0.09)))
            rows.append({
                "vintage": v + 1, "channel": ch, "accounts": n,
                "dpd30_mob2": float(rate30[2]), "dpd30_mob3": float(rate30[3]),
                "dpd90_mob6": float(rate90_mob6),
                "roll_30_60": float(roll_30_60), "roll_60_90": float(roll_60_90),
                "avg_ticket_inr": float({"app_direct": 26000, "merchant_emi": 34000,
                                         "affiliate": 21000}[ch]),
            })

    # Early-warning test: MOB2 30+ rate vs MOB6 90+ rate across vintage-channels
    x = np.array([r["dpd30_mob2"] for r in rows])
    y = np.array([r["dpd90_mob6"] for r in rows])
    corr = float(np.corrcoef(x, y)[0, 1])
    slope, intercept = np.polyfit(x, y, 1)
    pred = slope * x + intercept
    mape = float(np.mean(np.abs(y - pred) / y))

    # Trigger: flag when MOB2 30+ exceeds the trailing stable mean by 25%
    stable = [r["dpd30_mob2"] for r in rows if r["vintage"] <= 6]
    trigger = float(np.mean(stable) * 1.25)
    flagged = [r for r in rows if r["vintage"] > 6 and r["dpd30_mob2"] > trigger]
    flagged_keys = sorted({(r["vintage"], r["channel"]) for r in flagged})

    # Corrective action counterfactual: on a flag, tighten that channel's
    # cut-off next vintage, cutting approvals 15% in the riskiest slice.
    # Loss avoided = expected 90+ loss on the following two vintages of the
    # flagged channel that tightening removes, net of margin forgone.
    lgd, margin = 0.72, 0.10  # margin net of funding/opex, before credit loss
    loss_avoided = 0.0
    margin_forgone = 0.0
    acted = set()
    for v, ch in flagged_keys:
        for nv in (v + 1, v + 2):
            if nv > VINTAGES or (nv, ch) in acted:
                continue
            acted.add((nv, ch))
            r = next(rr for rr in rows if rr["vintage"] == nv and rr["channel"] == ch)
            exposure = r["accounts"] * r["avg_ticket_inr"]
            # Tightening declines the riskiest 15% of approvals, who carry an
            # assumed 55% of expected 90+ loss; margin forgone is only on the
            # good accounts inside that declined slice.
            declined_bad_rate = min(0.55 * r["dpd90_mob6"] / 0.15, 0.60)
            loss_avoided += exposure * r["dpd90_mob6"] * 0.55 * lgd
            margin_forgone += exposure * 0.15 * margin * (1 - declined_bad_rate)
    net_saved = loss_avoided - margin_forgone

    worst = max(rows, key=lambda r: r["dpd90_mob6"])
    affiliate_late = [r for r in rows if r["channel"] == "affiliate" and r["vintage"] >= 10]
    affiliate_early = [r for r in rows if r["channel"] == "affiliate" and r["vintage"] <= 6]

    summary = {
        "simulated": True,
        "seed": SEED,
        "vintages": VINTAGES,
        "vintage_channel_cells": len(rows),
        "mob2_30plus_vs_mob6_90plus_correlation": round(corr, 3),
        "mob6_90plus_prediction_mape_from_mob2": round(mape, 3),
        "early_warning_lead_months": 4,
        "trigger_mob2_30plus_rate": round(trigger, 4),
        "flagged_vintage_channels": [f"V{v}-{c}" for v, c in flagged_keys],
        "affiliate_dpd30_mob2_early_mean": round(float(np.mean(
            [r["dpd30_mob2"] for r in affiliate_early])), 4),
        "affiliate_dpd30_mob2_late_mean": round(float(np.mean(
            [r["dpd30_mob2"] for r in affiliate_late])), 4),
        "worst_cell": {
            "vintage": worst["vintage"], "channel": worst["channel"],
            "dpd90_mob6": round(worst["dpd90_mob6"], 4),
            "roll_30_60": round(worst["roll_30_60"], 3),
        },
        "corrective_tightening": {
            "approval_cut_pct": 15, "declined_slice_share_of_expected_90plus_loss_pct": 55,
            "loss_avoided_inr": round(loss_avoided),
            "margin_forgone_inr": round(margin_forgone),
            "net_saved_inr": round(net_saved),
        },
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "summary.json")
    with open(out, "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
