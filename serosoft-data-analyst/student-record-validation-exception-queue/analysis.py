"""Student Record Validation Rules and Exception Queue.
Simulated education-ERP records only. Applies 8 validation rules of the kind a
MySQL data-quality check would run before a Power BI refresh, then splits
exceptions into auto-fixable formatting issues and an owner-routed queue.
"""
import random, json
from collections import Counter
random.seed(7)
N=48000
rules=["missing_contact","duplicate_student_id","invalid_programme_code","fee_mismatch",
       "admission_before_dob_plus_15y","orphan_institution_id","invalid_email_format","term_status_conflict"]
# error probabilities per rule (simulated source-system messiness)
probs=[0.021,0.008,0.011,0.017,0.004,0.006,0.026,0.009]
auto_fixable={"invalid_email_format","missing_contact"}  # normalisation / enrichment, not judgement
counts=Counter(); records_with_error=0; total_errors=0; auto=0
for _ in range(N):
    errs=[r for r,p in zip(rules,probs) if random.random()<p]
    if errs: records_with_error+=1
    total_errors+=len(errs)
    for e in errs:
        counts[e]+=1
        if e in auto_fixable: auto+=1
top3=sum(c for _,c in counts.most_common(3))
summary={
 "data":"simulated student records","records":N,"validation_rules":len(rules),
 "records_with_at_least_one_error_pct":round(100*records_with_error/N,1),
 "total_exceptions":total_errors,
 "top_3_rules_share_of_exceptions_pct":round(100*top3/total_errors,1),
 "top_3_rules":[r for r,_ in counts.most_common(3)],
 "auto_fixable_share_pct":round(100*auto/total_errors,1),
 "residual_exception_queue":total_errors-auto,
 "residual_queue_pct_of_records":round(100*(total_errors-auto)/N,1),
 "exceptions_by_rule":dict(counts.most_common()),
}
print(json.dumps(summary,indent=2))
with open("summary.json","w") as f: json.dump(summary,f,indent=2)
