import json, bisect
O=json.load(open('edl_v1.json')); N=json.load(open('edl.json'))
for P in (O,N):
    for e in P: e['L']=e['b']-e['a']
TOT_N=N[-1]['t0']+N[-1]['L']
def t2s(P,t):
    for e in P:
        if e['t0']<=t<e['t0']+e['L']+1e-6: return e['seg'],e['a']+(t-e['t0'])
    e=P[-1]; return e['seg'],e['b']
def s2t(P,seg,s,side='start'):
    c=[e for e in P if e['seg']==seg]
    for e in c:
        if e['a']-1e-6<=s<=e['b']+1e-6: return e['t0']+(s-e['a'])
    # in removed region
    if side=='start':
        nx=[e for e in c if e['a']>s]
        if nx: return nx[0]['t0']
        nx=[e for e in P if e['seg']>seg]; return nx[0]['t0'] if nx else TOT_N
    pv=[e for e in c if e['b']<s]
    if pv: return pv[-1]['t0']+pv[-1]['L']
    pv=[e for e in P if e['seg']<seg]; return pv[-1]['t0']+pv[-1]['L'] if pv else 0
def M(t,side='start'):  # old cut time -> new cut time
    seg,s=t2s(O,t); return round(s2t(N,seg,s,side),3)
def INV(t):            # new cut time -> old cut time
    seg,s=t2s(N,t); return s2t(O,seg,s,'start')
