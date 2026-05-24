"""
Product-Led Growth Funnel Analyzer
Tracks signup → activation → power user → expansion → paid conversion.
Relevant to: Instally, PostHog, Lindy — PLG funnels are central to self-serve growth.
"""
import pandas as pd, argparse
from datetime import timedelta
STAGES=['signup','onboarding_complete','power_user','team_expansion','paid_conversion']
LABELS={'signup':'Signup','onboarding_complete':'Activation','power_user':'Power User','team_expansion':'Team Expansion','paid_conversion':'Paid'}
ACTIVATION_EVENTS=['onboarding_complete','first_project','account_created']

def build_funnel(events_df, power_sessions=5, power_days=14):
    events_df=events_df.copy(); events_df['timestamp']=pd.to_datetime(events_df['timestamp'])
    users={}
    for uid, ue in events_df.groupby('user_id'):
        ue=ue.sort_values('timestamp')
        signup=ue[ue.event_type=='signup']['timestamp'].min()
        if pd.isna(signup): continue
        stage='signup'; types=set(ue.event_type)
        if any(e in types for e in ACTIVATION_EVENTS):
            stage='onboarding_complete'
            early=ue[(ue.event_type=='session_start')&(ue.timestamp<=signup+timedelta(days=power_days))]
            if len(early)>=power_sessions:
                stage='power_user'
                if 'invite_sent' in types: stage='team_expansion'
                if 'paid_conversion' in types: stage='paid_conversion'
        users[uid]={'user_id':uid,'signup_date':signup.date(),'stage':stage,'stage_idx':STAGES.index(stage)}
    return pd.DataFrame(users.values())

def funnel_metrics(df):
    total=len(df); rows=[]; prev=total
    for i,s in enumerate(STAGES):
        n=(df.stage_idx>=i).sum()
        rows.append({'stage':LABELS[s],'users':n,'conv_from_prev':round(n/prev*100,1) if prev else 0,'drop_off':prev-n})
        prev=n
    return pd.DataFrame(rows)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--output')
    a=p.parse_args()
    ev=pd.read_csv(a.input); uf=build_funnel(ev); metrics=funnel_metrics(uf)
    print("\nPLG FUNNEL\n"+"="*50); print(metrics.to_string(index=False))
    if a.output: metrics.to_csv(a.output,index=False)
