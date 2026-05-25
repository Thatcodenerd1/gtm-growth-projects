"""
AI GTM Workflow Simulator (Lindy-style)
Event-driven trigger → condition → action chains with branching logic.
Relevant to: Lindy — demonstrates understanding of their core workflow automation architecture.
"""
import json, argparse

class ConditionEvaluator:
    OPS={'eq':lambda a,b:a==b,'neq':lambda a,b:a!=b,'gt':lambda a,b:float(a)>float(b),
         'gte':lambda a,b:float(a)>=float(b),'lt':lambda a,b:float(a)<float(b),
         'contains':lambda a,b:str(b).lower() in str(a).lower(),'in':lambda a,b:a in b}
    def eval(self,cond,ctx):
        op=cond.get('operator','AND'); results=[self._rule(r,ctx) for r in cond.get('rules',[])]
        return all(results) if op=='AND' else any(results)
    def _rule(self,r,ctx):
        fn=self.OPS.get(r['comparator']); v=ctx.get(r['field'])
        return fn(v,r['value']) if fn and v is not None else False

ACTIONS={
    'enrich_company': lambda p,ctx: {'enriched':True,'employee_count':250,'industry':'SaaS','funding_stage':'Series B'},
    'score_icp': lambda p,ctx: {'icp_score':85 if ctx.get('industry') in p.get('targets',['SaaS']) else 45,'icp_tier':'T1' if ctx.get('industry') in p.get('targets',['SaaS']) else 'T2'},
    'enroll_in_sequence': lambda p,ctx: {'enrolled':True,'sequence':p.get('name','default'),'company':ctx.get('company')},
    'notify_slack': lambda p,ctx: {'sent':True,'channel':p.get('channel','#signals'),'message':p.get('template','Signal: {company}').format(**ctx)},
    'add_to_nurture': lambda p,ctx: {'added':True,'campaign':p.get('campaign','nurture')},
}

class WorkflowEngine:
    def __init__(self): self.ev=ConditionEvaluator()
    def run(self,workflow,event):
        t=workflow['trigger']
        if event.get('type')!=t['event_type']: return {'triggered':False}
        if any(event.get(k)!=v for k,v in t.get('filters',{}).items()): return {'triggered':False}
        print(f"  ✓ Trigger: {t['event_type']}")
        ctx={**event}; log=[]
        self._steps(workflow.get('steps',[]),ctx,log)
        return {'triggered':True,'steps':len(log),'log':log}
    def _steps(self,steps,ctx,log,d=0):
        for step in steps:
            if step['type']=='condition':
                passed=self.ev.eval(step['condition'],ctx)
                print(f"  {'  '*d}↳ Condition: {'PASS' if passed else 'FAIL'}")
                self._steps(step.get('then' if passed else 'else',[]),ctx,log,d+1)
            elif step['type']=='action':
                fn=ACTIONS.get(step['action'])
                if fn: r=fn(step.get('params',{}),ctx); ctx.update(r); log.append({'action':step['action'],'result':r}); print(f"  {'  '*d}✓ {step['action']} → {r}")

EXAMPLE={'name':'Funding Signal Router','trigger':{'event_type':'signal_detected','filters':{'signal':'funding'}},
'steps':[{'type':'action','action':'enrich_company','params':{}},
         {'type':'action','action':'score_icp','params':{'targets':['SaaS','FinTech','Data & AI']}},
         {'type':'condition','condition':{'operator':'AND','rules':[{'field':'icp_score','comparator':'gte','value':75}]},
          'then':[{'type':'action','action':'enroll_in_sequence','params':{'name':'T1_funding_7day'}},
                  {'type':'action','action':'notify_slack','params':{'channel':'#ae-signals','template':'🚨 {company} — ICP {icp_score} — funding signal'}}],
          'else':[{'type':'action','action':'add_to_nurture','params':{'campaign':'funding_nurture_30day'}}]}]}

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--event',default='{}')
    a=p.parse_args()
    event=json.loads(a.event) if a.event!='{}' else {'type':'signal_detected','signal':'funding','company':'AcmeCo','signal_score':88}
    print(f"\nWorkflow: {EXAMPLE['name']}\nEvent: {event}\n")
    result=WorkflowEngine().run(EXAMPLE,event)
    print(f"\n✓ Complete — {result.get('steps',0)} actions executed")
