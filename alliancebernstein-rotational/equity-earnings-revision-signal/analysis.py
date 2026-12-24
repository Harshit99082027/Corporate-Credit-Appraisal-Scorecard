"""Simulated equity earnings-revision signal study (labelled simulated data, seed 42)."""
import numpy as np
rng = np.random.default_rng(42)
n = 240
rev, quality = rng.normal(0, 1, n), rng.normal(0, 1, n)
ret1 = 0.012*rev + 0.004*quality + rng.normal(0, 0.05, n)
ret3 = 0.018*rev + 0.010*quality + rng.normal(0, 0.09, n)
ret6 = 0.010*rev + 0.022*quality + rng.normal(0, 0.13, n)
q = np.argsort(rev); quint = [q[i*48:(i+1)*48] for i in range(5)]
for label, r in [("1m", ret1), ("3m", ret3), ("6m", ret6)]:
    print(label, "top-bottom spread %:", round((r[quint[4]].mean()-r[quint[0]].mean())*100, 2))
print("top-quintile 3m hit rate %:", round((ret3[quint[4]] > 0).mean()*100, 1))
