"""
A/B Test Significance Calculator
Two-proportion z-test with CI, MDE, and required sample size.
Relevant to: Lindy, PostHog, GrowthBook — every GTM experiment needs rigorous statistics.
"""
import math, argparse
from scipy import stats

def two_prop_z_test(n1, p1, n2, p2, conf=0.95):
    p_pool = (p1*n1+p2*n2)/(n1+n2)
    se = math.sqrt(p_pool*(1-p_pool)*(1/n1+1/n2))
    if se==0: return None
    z = (p2-p1)/se; pval = 2*(1-stats.norm.cdf(abs(z)))
    z_crit = stats.norm.ppf(1-(1-conf)/2)
    se_diff = math.sqrt(p1*(1-p1)/n1+p2*(1-p2)/n2)
    ci = ((p2-p1)-z_crit*se_diff, (p2-p1)+z_crit*se_diff)
    return {'control_rate':round(p1*100,3),'variant_rate':round(p2*100,3),
            'abs_lift':round((p2-p1)*100,3),'rel_uplift_pct':round((p2-p1)/p1*100,2),
            'z':round(z,4),'p_value':round(pval,6),'significant':pval<(1-conf),
            'ci_95':(round(ci[0]*100,3),round(ci[1]*100,3))}

def required_n(baseline, mde, alpha=0.05, power=0.80):
    p1=baseline; p2=baseline+mde
    za=stats.norm.ppf(1-alpha/2); zb=stats.norm.ppf(power)
    return math.ceil((za*math.sqrt(2*p1*(1-p1))+zb*math.sqrt(p1*(1-p1)+p2*(1-p2)))**2/(p2-p1)**2)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for arg,t,h in [('--control-n',int,''),('--control-conv',float,''),('--variant-n',int,''),('--variant-conv',float,'')]:
        p.add_argument(arg,type=t,required=True)
    p.add_argument('--confidence',type=float,default=0.95)
    a=p.parse_args()
    r=two_prop_z_test(a.control_n,a.control_conv,a.variant_n,a.variant_conv,a.confidence)
    print(f"\n{'='*55}\n  A/B TEST RESULTS\n{'='*55}")
    for k,v in r.items(): print(f"  {k:<20} {v}")
    print(f"\n  Verdict: {'✅ SIGNIFICANT' if r['significant'] else '❌ NOT SIGNIFICANT'}\n{'='*55}")
