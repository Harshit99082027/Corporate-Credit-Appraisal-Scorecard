import numpy as np, pandas as pd, json, os
rng=np.random.default_rng(42)
root=os.path.expanduser('~/workspace/goals/finance-analytics-job-hunt-20l-in-hand-target/hidden_files/standard-chartered-risk-data-2026-12-24')
out={}
#1 alerts reconciliation: two systems
n=24000
alerts=pd.DataFrame({'alert_id':range(n),'source':rng.choice(['screening','monitoring'],n,p=[.55,.45]),
 'entity_id':rng.integers(1,9000,n),'risk_score':rng.beta(2,5,n).round(3)})
alerts['confirmed']=(rng.random(n)<(0.02+0.35*alerts.risk_score**2)).astype(int)
# inject duplicates and missing entity
dup=alerts.sample(1850,random_state=1).copy(); dup['source']='monitoring'
a=pd.concat([alerts,dup],ignore_index=True)
a.loc[rng.choice(a.index,1240,replace=False),'entity_id']=np.nan
a.to_csv(f'{root}/01-financial-crime-alert-reconciliation/alerts_simulated.csv',index=False)
dedup=a.drop_duplicates('alert_id')
top_raw=a.sort_values('risk_score',ascending=False).head(1000)
top_clean=dedup.sort_values('risk_score',ascending=False).head(1000)
out['p1']={'rows_raw':len(a),'unique_alerts':len(dedup),'dup_rows':len(a)-len(dedup),'missing_entity':int(a.entity_id.isna().sum()),
 'missing_pct':round(a.entity_id.isna().mean()*100,1),'confirmed_total':int(dedup.confirmed.sum()),
 'top1000_raw_precision':round(top_raw.confirmed.mean()*100,1),'top1000_clean_precision':round(top_clean.confirmed.mean()*100,1),
 'dup_in_top1000_raw':int(top_raw.duplicated('alert_id').sum()),
 'capture_clean_top1000':round(top_clean.confirmed.sum()/dedup.confirmed.sum()*100,1)}
#2 KPI exceptions 180 days x 12 KPIs
days=pd.date_range('2026-01-01',periods=180); kpis=[f'KPI_{i:02d}' for i in range(1,13)]
rows=[]
for k in kpis:
 base=rng.normal(100,5); stale_days=set(rng.choice(180,size=int(rng.integers(2,14)),replace=False))
 for d in range(180):
  val=base+rng.normal(0,4)+(rng.normal(18,4) if rng.random()<(0.22 if d in stale_days else 0.03) else 0)
  rows.append((days[d],k,round(val,1),d in stale_days))
df=pd.DataFrame(rows,columns=['date','kpi','value','stale_feed'])
df['exception']=df.value>115
df.to_csv(f'{root}/02-risk-dashboard-kpi-exception-monitor/kpi_daily_simulated.csv',index=False)
exc=df[df.exception]
out['p2']={'obs':len(df),'exceptions':len(exc),'exception_pct':round(len(exc)/len(df)*100,1),
 'stale_share_of_exceptions':round(exc.stale_feed.mean()*100,1),
 'top3_kpi_share':round(exc.kpi.value_counts().head(3).sum()/len(exc)*100,1),
 'kpis_with_exceptions':int(exc.kpi.nunique()),'true_exceptions':int((exc&~exc.stale_feed).shape[0]) if False else int((~exc.stale_feed).sum())}
#3 entity completeness
m=8500
ent=pd.DataFrame({'entity_id':range(m),'exposure_cr':rng.lognormal(2.2,1.1,m).round(1),
 'segment':rng.choice(['corporate','retail','institutional'],m,p=[.5,.3,.2])})
for col,p in [('lei',.18),('country',.06),('risk_rating',.14),('industry_code',.11),('ownership',.22)]:
 ent[col]=rng.random(m)>p
ent['missing_fields']=(~ent[['lei','country','risk_rating','industry_code','ownership']]).sum(axis=1)
ent['report_ready']=ent.missing_fields==0
ent.to_csv(f'{root}/03-entity-reference-data-completeness/entities_simulated.csv',index=False)
notready=ent[~ent.report_ready]
out['p3']={'entities':m,'ready_pct':round(ent.report_ready.mean()*100,1),'not_ready':len(notready),
 'exposure_not_ready_share':round(notready.exposure_cr.sum()/ent.exposure_cr.sum()*100,1),
 'top_decile_exposure_share_of_notready':round(notready.nlargest(int(len(notready)*.1),'exposure_cr').exposure_cr.sum()/notready.exposure_cr.sum()*100,1),
 'ownership_missing_pct':round((~ent.ownership).mean()*100,1),'lei_missing_pct':round((~ent.lei).mean()*100,1),
 'one_field_only_share':round((notready.missing_fields==1).mean()*100,1)}
print(json.dumps(out,indent=1))
json.dump(out,open(f'{root}/results.json','w'),indent=1)
