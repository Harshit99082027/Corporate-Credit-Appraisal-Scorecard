"""Simulated API marketplace analytics: concentration, billing reconciliation, search experiment.
All data simulated for portfolio demonstration; numbers printed are those cited in CV."""
import numpy as np
rng = np.random.default_rng(42)

# 1) Marketplace metrics: 4,200 APIs, usage and revenue concentration
n = 4200
cat = rng.choice(['AI','Finance','Weather','Sports','Maps','Social'], n, p=[.28,.18,.14,.14,.13,.13])
quality = rng.beta(2, 5, n)
calls = rng.lognormal(5.2 + 3.2*quality, 1.35)
price = rng.lognormal(-4 + 1.2*quality, .7)
rev = calls * price
order = np.argsort(rev)[::-1]
print(f"Top 1% APIs revenue share: {rev[order[:42]].sum()/rev.sum()*100:.1f}%")
print(f"Top 5% APIs revenue share: {rev[order[:210]].sum()/rev.sum()*100:.1f}%")
tail = calls < 100
print(f"Tail APIs (<100 calls): {tail.mean()*100:.1f}% of catalogue, {rev[tail].sum()/rev.sum()*100:.2f}% of revenue")
for c in np.unique(cat):
    m = cat == c
    print(c, "rev per 1k calls", round(rev[m].sum()/calls[m].sum()*1000, 2), "rev share %", round(rev[m].sum()/rev.sum()*100, 1))

# 2) Billing reconciliation: 180,000 usage records vs billed
m = 180000
true_calls = rng.poisson(50, m)
dup = rng.random(m) < 0.018; missing = rng.random(m) < 0.011; over = rng.random(m) < 0.007
billed = true_calls.astype(float).copy(); billed[dup] *= 2; billed[missing] = 0; billed[over] *= 1.3
rate = 0.004
net = (true_calls - billed).sum()*rate; gross = np.abs(true_calls-billed).sum()*rate
print(f"Duplicates {dup.mean()*100:.1f}%, missing {missing.mean()*100:.1f}%, overbilled {over.mean()*100:.1f}%")
print(f"Net leakage Rs{net:,.0f} vs gross breaks Rs{gross:,.0f}; net is {abs(net)/gross*100:.1f}% of gross")
print(f"Billed accuracy {(1-np.abs(true_calls-billed).sum()/true_calls.sum())*100:.2f}%")

# 3) Search ranking experiment: 60,000 sessions, subscribe conversion + guardrail
n3 = 60000; arm = rng.random(n3) < .5
zero = rng.random(n3) < 0.14
p_conv = np.where(arm, 0.082, 0.071) * np.where(zero, 0.35, 1.0)
conv = rng.random(n3) < p_conv
comp = rng.random(n3) < np.where(arm, 0.011, 0.010)
p1, p0 = conv[arm].mean(), conv[~arm].mean()
se = np.sqrt(p1*(1-p1)/arm.sum() + p0*(1-p0)/(~arm).sum())
print(f"Conversion control {p0*100:.1f}% treatment {p1*100:.1f}%, lift {(p1-p0)*100:.2f}pp ({(p1/p0-1)*100:.1f}% relative), z={(p1-p0)/se:.2f}")
print(f"Complaint guardrail change {(comp[arm].mean()-comp[~arm].mean())*100:.2f}pp")
print(f"Zero-result searches {zero.mean()*100:.1f}%, conversion {conv[zero].mean()*100:.1f}% vs {conv[~zero].mean()*100:.1f}% with results")
