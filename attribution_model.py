"""
Multi-Touch Attribution Model
Implements Linear, Time-Decay, and U-Shaped attribution for GTM channel analysis.
Relevant to: Segment, Customer.io, PostHog — channel attribution drives budget allocation.
"""
import pandas as pd, numpy as np, argparse
from collections import defaultdict

def linear_attribution(df):
    result = defaultdict(float)
    for _, group in df.groupby('journey_id'):
        n = len(group); credit = group['revenue'].iloc[-1] / n if n else 0
        for _, r in group.iterrows(): result[r['channel']] += credit
    return dict(result)

def time_decay_attribution(df, half_life=7):
    result = defaultdict(float)
    for _, group in df.groupby('journey_id'):
        g = group.copy().sort_values('timestamp')
        max_ts = g['timestamp'].max()
        g['days_ago'] = (max_ts - g['timestamp']).dt.days
        g['weight'] = np.exp(-np.log(2) * g['days_ago'] / half_life)
        total_w = g['weight'].sum(); rev = g['revenue'].iloc[-1]
        for _, r in g.iterrows(): result[r['channel']] += (r['weight']/total_w)*rev
    return dict(result)

def u_shaped_attribution(df, fl_pct=0.4):
    result = defaultdict(float)
    for _, group in df.groupby('journey_id'):
        g = group.copy().sort_values('timestamp'); n = len(g); rev = g['revenue'].iloc[-1]
        if n==1: result[g.iloc[0]['channel']] += rev; continue
        if n==2: result[g.iloc[0]['channel']] += rev*0.5; result[g.iloc[1]['channel']] += rev*0.5; continue
        mid = (1-2*fl_pct)/(n-2)
        for i,(_, r) in enumerate(g.iterrows()):
            credit = fl_pct if i==0 else fl_pct if i==n-1 else mid
            result[r['channel']] += rev * credit
    return dict(result)

def compare_all(df):
    models = {'Linear':linear_attribution(df),'Time-Decay':time_decay_attribution(df),'U-Shaped':u_shaped_attribution(df)}
    channels = sorted(set(ch for m in models.values() for ch in m))
    return pd.DataFrame([{'channel':ch,**{mn:round(mv.get(ch,0),2) for mn,mv in models.items()}} for ch in channels]).sort_values('U-Shaped',ascending=False)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--output')
    a=p.parse_args()
    df=pd.read_csv(a.input,parse_dates=['timestamp'])
    result=compare_all(df); print(result.to_string(index=False))
    if a.output: result.to_csv(a.output,index=False)
