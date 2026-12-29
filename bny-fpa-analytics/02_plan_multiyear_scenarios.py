"""
Annual Plan and Multi-Year Forecast Scenario Model
Simulated data only; fixed seed; standard library only.
"""
# Driver-based simulated plan: revenue growth, expense growth, efficiency saves
rev, exp = 5200.0, 3400.0
scenarios={"base":(0.055,0.032,45),"upside":(0.075,0.036,60),"downside":(0.028,0.041,25)}
for name,(g,e,save) in scenarios.items():
    r,x=rev,exp; nis=[]
    for yr in range(3):
        r*=1+g; x=x*(1+e)-save; nis.append(r-x)
    print(name, " ".join(f"Y{i+1}_NI={v:.0f}" for i,v in enumerate(nis)), f"Y3_margin={nis[-1]/r*100:.1f}%")
# sensitivity: 1pp revenue growth in Y1 compounded, 1pp expense growth
base_r,base_x=rev*1.055,exp*1.032-45
print(f"base_Y1_NI={base_r-base_x:.0f} plus1pp_rev_growth_NI_delta={rev*0.01:.0f} plus1pp_exp_growth_NI_delta={-exp*0.01:.0f}")
print(f"expense_ratio_base_Y1={base_x/base_r*100:.1f}%")
