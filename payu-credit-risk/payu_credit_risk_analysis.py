"""PayU-style consumer credit risk analytics on simulated data.

Three decision problems from a digital-lending credit policy desk:
1. Does alternative/behavioural data add incremental value over bureau alone?
2. Targeted vs blanket credit-line increases: customer-level profitability.
3. Policy execution QC: how much loss leaks when executed decisions drift
   from intended policy rules?

All data are simulated with a fixed seed; no real customer data is used.
Run: python3 payu_credit_risk_analysis.py
"""
import numpy as np

rng = np.random.default_rng(20261226)


def auc(scores, labels):
    """Rank-based AUC; higher score should mean higher bad probability."""
    order = np.argsort(scores)
    ranks = np.empty(len(scores), dtype=float)
    ranks[order] = np.arange(1, len(scores) + 1)
    # average ranks for ties
    s = scores[order]
    i = 0
    r = ranks[order]
    while i < len(s):
        j = i
        while j + 1 < len(s) and s[j + 1] == s[i]:
            j += 1
        if j > i:
            r[i:j + 1] = r[i:j + 1].mean()
        i = j + 1
    ranks[order] = r
    pos = labels == 1
    n_pos, n_neg = pos.sum(), (~pos).sum()
    return (ranks[pos].sum() - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg)


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


# ---------------------------------------------------------------------------
# 1. Bureau-only vs bureau + alternative data (vendor incremental value)
# ---------------------------------------------------------------------------
n = 60_000
thin_file = rng.random(n) < 0.34                      # no / thin bureau history
bureau_quality = rng.normal(0, 1, n)                  # higher = safer
# bureau signal is noisy for thin-file applicants
bureau_obs = bureau_quality + rng.normal(0, 1, n) * np.where(thin_file, 1.15, 0.38)
alt_signal = 0.80 * bureau_quality + rng.normal(0, 0.62, n)   # behavioural / alt data
income_stability = rng.normal(0, 1, n)
logit = -2.75 - 1.25 * bureau_quality - 0.45 * income_stability + 0.35 * thin_file
pd_true = sigmoid(logit)
bad = (rng.random(n) < pd_true).astype(int)

score_bureau = -bureau_obs                            # higher = riskier
score_combined = -np.where(thin_file,
                           0.35 * bureau_obs + 1.10 * alt_signal + 0.3 * income_stability,
                           0.90 * bureau_obs + 0.55 * alt_signal + 0.3 * income_stability)
auc_b = auc(score_bureau, bad)
auc_c = auc(score_combined, bad)


def approve_at_bad_cap(score, cap=0.045):
    """Approve lowest-risk applicants until approved bad rate hits cap."""
    order = np.argsort(score)
    cum_bad = np.cumsum(bad[order])
    k = np.arange(1, n + 1)
    ok = cum_bad / k <= cap
    m = k[ok].max()
    approved = np.zeros(n, dtype=bool)
    approved[order[:m]] = True
    return approved


appr_b = approve_at_bad_cap(score_bureau)
appr_c = approve_at_bad_cap(score_combined)
thin_appr_b = appr_b[thin_file].mean()
thin_appr_c = appr_c[thin_file].mean()
incremental_goods = int((appr_c & ~bad.astype(bool)).sum() - (appr_b & ~bad.astype(bool)).sum())
vendor_cost_per_pull = 35.0                            # rupees per applicant scored
vendor_spend = vendor_cost_per_pull * n
cost_per_incremental_good = vendor_spend / max(incremental_goods, 1)

print("=== 1. Bureau vs bureau + alternative data (60,000 simulated applicants) ===")
print(f"AUC bureau-only {auc_b:.3f} -> bureau+alt {auc_c:.3f} (+{auc_c-auc_b:.3f})")
print(f"Approval at 4.5% approved bad-rate cap: {appr_b.mean()*100:.1f}% -> {appr_c.mean()*100:.1f}%")
print(f"Thin-file approval: {thin_appr_b*100:.1f}% -> {thin_appr_c*100:.1f}%")
print(f"Incremental good accounts {incremental_goods:,}; vendor spend Rs{vendor_spend/1e5:.1f} lakh "
      f"at Rs{vendor_cost_per_pull:.0f}/pull = Rs{cost_per_incremental_good:,.0f} per incremental good")

# ---------------------------------------------------------------------------
# 2. Credit-line management: targeted vs blanket line increases
# ---------------------------------------------------------------------------
m = 40_000
utilisation = np.clip(rng.beta(2.2, 3.0, m), 0.02, 0.99)
behaviour = rng.normal(0, 1, m)                       # repayment behaviour, higher safer
limit = rng.lognormal(mean=np.log(60_000), sigma=0.55, size=m)   # rupees
pd_acct = sigmoid(-3.1 - 0.95 * behaviour + 1.15 * (utilisation - 0.45))
lgd = 0.72


def line_strategy(increase_mask, increase_pct=0.25):
    """Annual profit: interest/fees on drawn balance minus credit loss and funding."""
    new_limit = limit * np.where(increase_mask, 1 + increase_pct, 1.0)
    # drawn balance grows with limit, more for high-utilisation accounts
    drawn = new_limit * np.clip(utilisation * (1 + 0.35 * (new_limit / limit - 1)), 0, 0.99)
    revenue = drawn * 0.30                            # interest + fees yield
    funding = drawn * 0.085
    # extra limit slightly raises PD for weak behaviour accounts
    pd_adj = np.clip(pd_acct * np.where(increase_mask & (behaviour < 0), 1.35, 1.0), 0, 0.95)
    loss = pd_adj * lgd * drawn
    profit = revenue - funding - loss
    return profit.mean(), (pd_adj * drawn).sum() / drawn.sum()


none_mask = np.zeros(m, dtype=bool)
blanket_mask = np.ones(m, dtype=bool)
targeted_mask = (behaviour > 0.2) & (utilisation > 0.55)
p_none, l_none = line_strategy(none_mask)
p_blanket, l_blanket = line_strategy(blanket_mask)
p_targeted, l_targeted = line_strategy(targeted_mask)

print("\n=== 2. Credit-line increases (40,000 simulated accounts) ===")
print(f"Targeted segment share {targeted_mask.mean()*100:.1f}% of accounts")
print(f"Profit/account/yr: no increase Rs{p_none:,.0f} | blanket +25% Rs{p_blanket:,.0f} | "
      f"targeted +25% Rs{p_targeted:,.0f}")
print(f"Balance-weighted PD: {l_none*100:.2f}% -> blanket {l_blanket*100:.2f}% vs targeted {l_targeted*100:.2f}%")
print(f"Targeted captures {(p_targeted-p_none)/(p_blanket-p_none)*100:.0f}% of blanket profit uplift "
      f"using {targeted_mask.mean()*100:.1f}% of accounts, and holds PD below the no-increase book")

# ---------------------------------------------------------------------------
# 3. Policy execution QC: intended vs executed accept/decline decisions
# ---------------------------------------------------------------------------
k = 50_000
bureau_score = np.clip(rng.normal(680, 65, k), 300, 900)
dti = np.clip(rng.normal(0.42, 0.16, k), 0.05, 0.95)
enquiries = rng.poisson(2.2, k)
intended_approve = (bureau_score >= 640) & (dti <= 0.60) & (enquiries <= 5)
pd_app = sigmoid(-3.4 - 0.011 * (bureau_score - 640) + 2.1 * (dti - 0.42) + 0.16 * enquiries)
bad_app = (rng.random(k) < pd_app).astype(int)
ticket = rng.lognormal(mean=np.log(45_000), sigma=0.5, size=k)

# execution leakage: stale bureau pulls, manual overrides, one rule bug
stale = rng.random(k) < 0.028
override = rng.random(k) < 0.016
rule_bug = (enquiries > 5) & (rng.random(k) < 0.40)
executed_approve = intended_approve.copy()
leaked = (~intended_approve) & (stale | override | rule_bug)
executed_approve[leaked] = True
wrongly_declined = intended_approve & (rng.random(k) < 0.011)
executed_approve[wrongly_declined] = False

mismatch = (executed_approve != intended_approve).mean()
leaked_bad_rate = bad_app[leaked].mean()
clean_bad_rate = bad_app[intended_approve & executed_approve].mean()
leaked_loss = (pd_app[leaked] * lgd * ticket[leaked]).sum()
total_expected_loss = (pd_app[executed_approve] * lgd * ticket[executed_approve]).sum()
# QC sample needed to catch a 1% leakage rate with 95% confidence
qc_n = int(np.ceil(np.log(0.05) / np.log(1 - 0.01)))

print("\n=== 3. Policy execution QC (50,000 simulated decisions) ===")
print(f"Decision mismatch vs intended policy: {mismatch*100:.2f}% "
      f"({int(leaked.sum()):,} leaked approvals, {int(wrongly_declined.sum()):,} wrong declines)")
print(f"Bad rate leaked approvals {leaked_bad_rate*100:.1f}% vs clean approvals {clean_bad_rate*100:.1f}%")
print(f"Expected loss from leakage Rs{leaked_loss/1e7:.2f} crore = "
      f"{leaked_loss/total_expected_loss*100:.1f}% of total expected loss")
print(f"QC sample to detect 1% leakage at 95% confidence: {qc_n} decisions")
