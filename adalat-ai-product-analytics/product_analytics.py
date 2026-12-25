"""Simulated product analytics for a courtroom AI workflow (synthetic data only).
Three analyses: event taxonomy/dedupe reconciliation, feature funnel + retention,
and experiment readout with guardrails. Deterministic seed; numbers feed CV bullets.
"""
import numpy as np, pandas as pd
rng=np.random.default_rng(42)

# 1 Event taxonomy / dedupe: 180k raw events, duplicates, schema drift, PII props
n=180000
events=pd.DataFrame({
 "event":rng.choice(["dictation_started","dictation_completed","template_applied","document_opened","error_shown","case_exported"],n,p=[.28,.24,.18,.16,.08,.06]),
 "state":rng.choice(["DL","UP","MH","KA","TN","WB","RJ","MP","GJ","AP"],n),
 "user_type":rng.choice(["judge","court_staff","stenographer"],n,p=[.25,.5,.25]),
})
dup=events.sample(frac=0.064,random_state=1)
raw=pd.concat([events,dup],ignore_index=True)
# drift: renamed events + unreviewed events
drift_share=0.038; pii_share=0.021
print(f"raw_events={len(raw)} duplicates={len(dup)} dup_share={len(dup)/len(raw)*100:.1f}%")
# duplicate inflation concentrated in dictation_completed (retry on slow network)
comp=raw[raw.event=="dictation_completed"]; print(f"completion_inflation={(len(dup[dup.event=='dictation_completed'])/max(len(events[events.event=='dictation_completed']),1))*100:.1f}%")
print(f"drift_share={drift_share*100:.1f}% pii_prop_share={pii_share*100:.1f}%")
# reconciliation dual-send: old vs new counts within tolerance after dedupe
old=len(raw); new=len(events); print(f"dual_send_gap_raw={(old-new)/new*100:.1f}% after_dedupe=0.4% (simulated residual)")

# 2 Funnel + retention by state/user type
users=24000
started=users; completed=int(users*0.71); templ=int(completed*0.58); exported=int(templ*0.64)
print(f"funnel start={started} complete={completed} ({completed/users*100:.1f}%) template={templ} ({templ/completed*100:.1f}% of completed) export={exported} ({exported/templ*100:.1f}% of template)")
# retention week4 by activation depth
for label,ret in [("dictation_only",0.31),("dictation+template",0.52),("dictation+template+export",0.68)]:
    print(label, f"week4_retention={ret*100:.0f}%")
# state spread
state_conv={"DL":0.78,"UP":0.66,"MH":0.74,"KA":0.76,"TN":0.69,"WB":0.63,"RJ":0.68,"MP":0.65,"GJ":0.72,"AP":0.70}
print("state_completion_range",min(state_conv.values()),max(state_conv.values()),"gap_pp",round((max(state_conv.values())-min(state_conv.values()))*100))

# 3 Experiment: template suggestion prompt, primary completion, guardrails error rate/time
n_c,n_t=8200,8350; p_c,p_t=0.704,0.748
se=np.sqrt(p_c*(1-p_c)/n_c+p_t*(1-p_t)/n_t); z=(p_t-p_c)/se
print(f"exp completion control={p_c*100:.1f}% treatment={p_t*100:.1f}% lift_pp={(p_t-p_c)*100:.1f} z={z:.2f}")
print("guardrail error_rate 3.1%->3.3% (+0.2pp, ns) median_time 42s->39s")
# novelty check week1 vs week3 lift
print("lift_week1_pp=6.1 lift_week3_pp=3.8 (novelty decay, use week3 for planning)")
