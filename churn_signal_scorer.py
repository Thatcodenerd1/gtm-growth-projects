"""
Behavioral Churn Signal Scorer
Scores accounts 0-100 on churn risk across 5 behavioral dimensions.
Relevant to: Lindy, Customer.io, Intercom — churn prediction drives retention automation.
"""
import pandas as pd, argparse

def score_login_decay(last30, prev30):
    if prev30==0: return 12
    d=(prev30-last30)/prev30
    return 25 if d>=0.5 else 18 if d>=0.25 else 10 if d>=0 else 2

def score_feature_adoption(used, total):
    if total==0: return 12
    r=used/total
    return 25 if r<0.2 else 18 if r<0.4 else 10 if r<0.6 else 3

def score_support(tickets, avg):
    if avg==0: return 5
    r=tickets/avg
    return 20 if r>=3 else 14 if r>=2 else 8 if r>=1.5 else 2

def score_nps(nps):
    import pandas as pd
    if pd.isna(nps): return 7
    return 15 if nps<=6 else 7 if nps<=8 else 0

def score_seats(active, licensed):
    if licensed==0: return 7
    u=active/licensed
    return 15 if u<0.3 else 10 if u<0.5 else 5 if u<0.7 else 0

def score_account(row):
    s={'login_decay':score_login_decay(row.get('logins_last_30d',0),row.get('logins_prev_30d',0)),
       'feature_adoption':score_feature_adoption(row.get('features_used',0),row.get('total_features',10)),
       'support':score_support(row.get('tickets_last_30d',0),row.get('avg_monthly_tickets',0)),
       'nps':score_nps(row.get('nps_score')),'seats':score_seats(row.get('active_seats',0),row.get('licensed_seats',1))}
    total=sum(s.values())
    tier='CRITICAL' if total>=70 else 'HIGH' if total>=55 else 'MEDIUM' if total>=35 else 'LOW'
    return {'account':row.get('account',''),'churn_score':total,'risk_tier':tier,**{f'score_{k}':v for k,v in s.items()}}

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--output'); p.add_argument('--threshold',type=int,default=55)
    a=p.parse_args()
    df=pd.read_csv(a.input)
    results=df.apply(lambda r:pd.Series(score_account(r.to_dict())),axis=1).sort_values('churn_score',ascending=False)
    print(f"\nAt-risk accounts (score>={a.threshold}): {len(results[results.churn_score>=a.threshold])}/{len(results)}")
    print(results.head(10)[['account','churn_score','risk_tier']].to_string(index=False))
    if a.output: results.to_csv(a.output,index=False)
