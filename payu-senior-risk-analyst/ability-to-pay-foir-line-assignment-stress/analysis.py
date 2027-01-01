"""Simulated ability-to-pay (FOIR) credit-line assignment under macro stress.

Question: does capping the assigned line by verified ability to pay (fixed
obligation to income ratio, FOIR) cut expected loss under an income shock,
and what approval/line cost does the cap impose in normal times?
All data are simulated with a fixed seed; no real applicant data are used.
Run: python3 analysis.py  -> writes summary.json beside this file.
"""
import json
import math
import os

import numpy as np

SEED = 20270103
N = 50000
FOIR_CAP = 0.50        # total obligations incl. new EMI <= 50% of verified income
TENOR_MONTHS = 12
MONTHLY_RATE = 0.021   # EMI factor for the simulated personal-loan/BNPL line


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def emi_factor(r=MONTHLY_RATE, n=TENOR_MONTHS):
    return r * (1 + r) ** n / ((1 + r) ** n - 1)


def main():
    rng = np.random.default_rng(SEED)
    salaried = rng.random(N) < 0.62
    true_income = np.exp(rng.normal(math.log(46000), 0.52, N)) * np.where(salaried, 1.0, 0.82)
    # Stated income is inflated, more so for gig/self-employed applicants
    stated_income = true_income * np.exp(rng.normal(
        np.where(salaried, 0.04, 0.17), 0.13, N))
    # Bank-credit proxy: unbiased but noisy verification of income
    verified_income = true_income * np.exp(rng.normal(0, np.where(salaried, 0.08, 0.16), N))
    bureau_obligation = np.clip(np.exp(rng.normal(math.log(6500), 0.75, N)), 0, 60000)
    bureau_score = np.clip(rng.normal(712, 58, N), 520, 900)
    requested_line = np.clip(np.exp(rng.normal(math.log(60000), 0.65, N)), 5000, 300000)

    ef = emi_factor()

    def assign(policy):
        if policy == "score_only":
            # Line from score band and request only; no ability-to-pay check
            score_cap = np.where(bureau_score >= 750, 250000,
                        np.where(bureau_score >= 700, 150000,
                        np.where(bureau_score >= 660, 80000, 0)))
            line = np.minimum(requested_line, score_cap)
        else:
            # FOIR cap on verified income, plus the same score cap
            headroom_emi = np.maximum(FOIR_CAP * verified_income - bureau_obligation, 0)
            foir_line = headroom_emi / ef
            score_cap = np.where(bureau_score >= 750, 250000,
                        np.where(bureau_score >= 700, 150000,
                        np.where(bureau_score >= 660, 80000, 0)))
            line = np.minimum(np.minimum(requested_line, score_cap), foir_line)
            line = np.where(line < 5000, 0, line)  # below minimum viable line: decline
        return line

    def outcomes(line, income_shock):
        approved = line > 0
        income_now = true_income * income_shock
        foir_true = (bureau_obligation + line * ef) / np.maximum(income_now, 1)
        utilisation = np.clip(rng.beta(2.2, 3.0, N) + 0.25 * np.maximum(foir_true - 0.5, 0), 0, 1)
        logit = (-3.7 - 0.009 * (bureau_score - 700)
                 + 2.6 * np.maximum(foir_true - 0.45, 0)
                 + 0.7 * utilisation
                 + np.where(salaried, 0.0, 0.22))
        pd = sigmoid(logit)
        lgd = 0.72
        exp_loss = pd * lgd * line * np.maximum(utilisation, 0.35)
        margin = 0.10 * line * np.maximum(utilisation, 0.35) * (1 - pd)  # net of funding/opex
        return {
            "approval_rate": round(float(approved.mean()), 4),
            "avg_line_approved_inr": round(float(line[approved].mean())),
            "share_approved_foir_over_60pct": round(float((foir_true[approved] > 0.60).mean()), 4),
            "expected_loss_per_applicant_inr": round(float(exp_loss.sum() / N), 1),
            "expected_profit_per_applicant_inr": round(float((margin - exp_loss).sum() / N - 650 * approved.mean()), 1),
            "modelled_bad_rate_approved": round(float(pd[approved].mean()), 4),
        }

    line_score = assign("score_only")
    line_foir = assign("foir_capped")
    # Macro shock: gig/self-employed income falls 18%, salaried falls 5%
    shock = np.where(salaried, 0.95, 0.82)

    base_score, base_foir = outcomes(line_score, np.ones(N)), outcomes(line_foir, np.ones(N))
    stress_score, stress_foir = outcomes(line_score, shock), outcomes(line_foir, shock)

    # Where does stated income mislead? FOIR on stated vs verified income
    foir_stated = (bureau_obligation + line_score * ef) / stated_income
    foir_verified = (bureau_obligation + line_score * ef) / verified_income
    hidden_overstretch = (foir_stated <= FOIR_CAP) & (foir_verified > FOIR_CAP) & (line_score > 0)

    summary = {
        "simulated": True,
        "seed": SEED,
        "applicants": N,
        "foir_cap": FOIR_CAP,
        "normal_times": {"score_only": base_score, "foir_capped": base_foir},
        "macro_stress_income_shock": {"salaried_pct": -5, "gig_self_employed_pct": -18,
                                      "score_only": stress_score, "foir_capped": stress_foir},
        "stress_expected_loss_cut_pct": round(100 * (
            1 - stress_foir["expected_loss_per_applicant_inr"]
            / stress_score["expected_loss_per_applicant_inr"]), 1),
        "approval_cost_pp": round(100 * (
            base_score["approval_rate"] - base_foir["approval_rate"]), 2),
        "hidden_overstretch_share_of_score_only_approvals": round(float(
            hidden_overstretch.sum() / max((line_score > 0).sum(), 1)), 4),
        "stated_income_inflation_median_pct": {
            "salaried": round(100 * float(np.median(stated_income[salaried] / true_income[salaried] - 1)), 1),
            "gig_self_employed": round(100 * float(np.median(stated_income[~salaried] / true_income[~salaried] - 1)), 1),
        },
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "summary.json")
    with open(out, "w") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
