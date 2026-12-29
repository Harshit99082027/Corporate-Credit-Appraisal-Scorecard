"""Simulated control design and operating effectiveness testing. Stdlib only."""
import random, statistics
random.seed(497174)
controls=[]
for i in range(120):
    automated=random.random()<0.55
    design_ok=random.random()<(0.94 if automated else 0.86)
    p_fail=0.02 if (automated and design_ok) else 0.06 if design_ok else 0.18
    samples=random.randint(25,60)
    fails=sum(1 for _ in range(samples) if random.random()<p_fail)
    repeat=random.random()<(0.35 if not design_ok else 0.10)
    controls.append(dict(automated=automated,design_ok=design_ok,samples=samples,fails=fails,repeat=repeat))
tot_s=sum(c["samples"] for c in controls); tot_f=sum(c["fails"] for c in controls)
print(f"Controls=120 test items={tot_s} exceptions={tot_f} ({tot_f/tot_s*100:.2f}%)")
for label,sub in [("automated",[c for c in controls if c["automated"]]),("manual",[c for c in controls if not c["automated"]]),
                  ("design deficient",[c for c in controls if not c["design_ok"]]),("design ok",[c for c in controls if c["design_ok"]])]:
    s=sum(c["samples"] for c in sub); f=sum(c["fails"] for c in sub)
    print(f"  {label}: controls={len(sub)} exception rate={f/s*100:.2f}% share of exceptions={f/tot_f*100:.1f}%")
deficient=[c for c in controls if not c["design_ok"] or c["fails"]/c["samples"]>0.05]
print(f"Controls flagged deficient (design or >5% exceptions)={len(deficient)}/120 ({len(deficient)/120*100:.1f}%)")
print(f"Repeat findings among design-deficient={statistics.mean(c['repeat'] for c in controls if not c['design_ok'])*100:.1f}% vs design-ok={statistics.mean(c['repeat'] for c in controls if c['design_ok'])*100:.1f}%")
# Risk-based sampling: reallocate half of automated design-ok samples to manual/design-deficient
hi=[c for c in controls if not c["automated"] or not c["design_ok"]]
print(f"High-risk controls (manual or design-deficient)={len(hi)} hold {sum(c['fails'] for c in hi)/tot_f*100:.1f}% of exceptions on {sum(c['samples'] for c in hi)/tot_s*100:.1f}% of samples")
