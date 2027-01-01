"""Simulated accept/decline cut-off and risk-based pricing frontier for digital lending.

Question: where should the score cut-off sit, and can risk-based pricing rescue
the marginal band instead of a hard decline, without breaching the bad-rate bound?
All data are simulated with a fixed seed; no real applicant data are used.
Run: python3 analysis.py  -> writes summary.json beside this file.
"""
import json
import math
import os

import numpy as np

SEED = 20270101
N = 60000
BAD_RATE_BOUND = 0.045  # approved-book 90+ DPD bound set by risk appetite


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def main():
    rng = np.random.default_rng(SEED)
    # Applicant attributes
    bureau_score = np.clip(rng.normal(705, 62, N), 500, 900)
    thin_file = rng.random(N) < 0.28
    bureau_score = np.where(thin_file, bureau_score - rng.normal(38, 14, N), bureau_score)
    behavioural = np.clip(rng.normal(0, 1, N) + (bureau_score - 705) / 180.0, -3, 3)
    monthly_income = np.exp(rng.normal(math.log(42000), 0.55, N))
    ticket = np.clip(np.exp(rng.normal(math.log(28000), 0.6, N)), 3000, 200000)
    channel = rng.choice(["app_direct", "merchant_emi", "affiliate"], N, p=[0.45, 0.35, 0.20])

    # True default probability (90+ DPD within 12 months)
    logit = (
        -3.05
        - 0.011 * (bureau_score - 680)
        - 0.42 * behavioural
        + 0.55 * thin_file
        + 0.30 * np.log(ticket / monthly_income)
        + np.where(channel == "affiliate", 0.34, 0.0)
        + np.where(channel == "merchant_emi", 0.10, 0.0)
    )
    pd_true = sigmoid(logit)
    default = rng.random(N) < pd_true

    # Scorecard the policy team actually sees (noisy bureau + behavioural blend)
    score = np.clip(
        0.72 * bureau_score + 28 * behavioural + rng.normal(0, 16, N) + 0.28 * 680,
        500, 900,
    )

    # Economics per approved account: interest/fee margin if good, LGD loss if bad
    lgd = 0.72
    margin_rate = 0.10  # annualised margin net of funding/opex, before credit loss
    acq_cost = 650.0

    def evaluate(cutoff, pricing_bands=None):
        approved = score >= cutoff
        if pricing_bands:
            # marginal band (cutoff-30 .. cutoff) approved at higher price, lower ticket
            marginal = (score >= cutoff - 30) & (score < cutoff)
            approved = approved | marginal
        else:
            marginal = np.zeros(N, dtype=bool)
        price = np.full(N, margin_rate)
        ticket_eff = ticket.copy()
        if pricing_bands:
            price = np.where(marginal, margin_rate + 0.09, price)
            ticket_eff = np.where(marginal, ticket * 0.55, ticket_eff)
        profit = np.where(
            default,
            -lgd * ticket_eff - acq_cost,
            price * ticket_eff - acq_cost,
        )
        n_app = int(approved.sum())
        return {
            "cutoff": int(cutoff),
            "approval_rate": round(float(approved.mean()), 4),
            "approved_bad_rate": round(float(default[approved].mean()), 4),
            "expected_profit_per_applicant_inr": round(float((profit * approved).sum() / N), 1),
            "profit_per_approved_inr": round(float(profit[approved].mean()), 1),
            "approved_accounts": n_app,
        }

    frontier = [evaluate(c) for c in (600, 620, 640, 660, 680, 700, 720)]
    feasible = [f for f in frontier if f["approved_bad_rate"] <= BAD_RATE_BOUND]
    best_flat = max(feasible, key=lambda f: f["expected_profit_per_applicant_inr"])

    priced_frontier = [evaluate(c, pricing_bands=True) for c in (620, 640, 660, 680, 700)]
    # Same cut-off as the best feasible flat policy, to isolate what pricing
    # the marginal band does to profit and to the bad-rate bound.
    priced = evaluate(best_flat["cutoff"], pricing_bands=True)
    # Marginal band standalone economics under priced, reduced-ticket terms
    marginal = (score >= priced["cutoff"] - 30) & (score < priced["cutoff"])
    marg_profit = np.where(
        default[marginal],
        -lgd * ticket[marginal] * 0.55 - acq_cost,
        (margin_rate + 0.09) * ticket[marginal] * 0.55 - acq_cost,
    )

    # Segment cut-offs: does one cut-off misprice thin-file applicants?
    seg = {}
    for name, mask in (("thin_file", thin_file), ("thick_file", ~thin_file)):
        rows = []
        for c in (600, 620, 640, 660, 680, 700):
            ap = mask & (score >= c)
            if ap.sum() > 200:
                rows.append((c, float(default[ap].mean()), float(ap.sum() / mask.sum())))
        ok = [r for r in rows if r[1] <= BAD_RATE_BOUND]
        seg[name] = {
            "lowest_cutoff_within_bound": ok[0][0] if ok else None,
            "bad_rate_at_that_cutoff": round(ok[0][1], 4) if ok else None,
            "approval_rate_at_that_cutoff": round(ok[0][2], 4) if ok else None,
        }

    best_priced_feasible = max(
        (f for f in priced_frontier if f["approved_bad_rate"] <= BAD_RATE_BOUND),
        key=lambda f: f["expected_profit_per_applicant_inr"])
    summary = {
        "simulated": True,
        "seed": SEED,
        "applicants": N,
        "bad_rate_bound": BAD_RATE_BOUND,
        "frontier_flat_pricing": frontier,
        "best_flat_policy": best_flat,
        "priced_marginal_band_policy": priced,
        "priced_frontier": priced_frontier,
        "best_priced_feasible_policy": best_priced_feasible,
        "marginal_band": {
            "accounts": int(marginal.sum()),
            "bad_rate": round(float(default[marginal].mean()), 4),
            "profit_per_account_priced_reduced_ticket_inr": round(float(marg_profit.mean()), 1),
        },
        "segment_cutoffs": seg,
        "approval_gain_pp_from_pricing": round(
            100 * (priced["approval_rate"] - best_flat["approval_rate"]), 2
        ),
        "profit_gain_per_applicant_inr": round(
            priced["expected_profit_per_applicant_inr"]
            - best_flat["expected_profit_per_applicant_inr"], 1
        ),
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "summary.json")
    with open(out, "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
