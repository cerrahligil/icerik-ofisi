import json,os
D=os.path.dirname(os.path.abspath(__file__)); o=json.load(open(D+'/words_v1.json')); n=json.load(open('wc2.json')); E=json.load(open('edl.json'))
n=[list(w.values()) if isinstance(w,dict) else w for w in n]; assert (len(o),len(n))==(165,166)
def snap(s):   # sessizliğe düşen başlangıcı sonraki parçaya kaydır
    for i,e in enumerate(E[:-1]):
        if e['t0']+(e['konus']-e['a'])<=s+.06 and s<E[i+1]['t0']: return E[i+1]['t0']
    return s
R=[]
for i,(a,b,w) in enumerate(o):
    if i<27: q=n[i][:2]
    elif i==27: q=[n[27][0],n[28][1]]
    elif i<66: q=n[i+1][:2]
    elif i in(66,67): s,e=n[67][:2]; m=(s+e)/2; q=[s,m] if i==66 else [m,e]
    elif i<147: q=n[i][:2]
    elif i==147: q=[n[147][0],n[148][1]]
    else: q=n[i+1][:2]
    s=max(snap(q[0]), R[-1][0]+.08 if R else 0); R.append([round(s,3),round(max(q[1],s+.12),3),w])
json.dump(R,open(D+'/words.json','w'),ensure_ascii=False)
import sys; sys.path.insert(0,D); from harita import M,MI
S=[[round(M(a),3),round(M(b),3),m,k] for a,b,m,k in json.load(open(D+'/scenes_v1.json'))]; S[-1][1]=72.3
json.dump(S,open(D+'/scenes.json','w')); print(S)
T=[[i,k,MI(i/30),m=='full'] for i in range(round(72.13*30)+1) for a,b,m,k in S if a<=i/30<b and m!='face']
json.dump(T,open('tasks.json','w')); print(len(T))
