import json, numpy as np, re
W=json.load(open('words_raw.json'))
def merge(i,j,txt): W[i]=[W[i][0],W[j][1],txt]; del W[i+1:j+1]
# corrections from the end backwards so indices stay valid
W[139][2]='PLAN'; W[140][2]='yaz.'
W[126:134]=[[72.98,73.2,'Ama'],[73.2,73.35,'o'],[73.35,73.5,'bir'],[73.5,74.15,'muhasebecinin'],[74.42,74.88,'akşam'],[75.17,75.6,'işi'],[75.75,76.53,'olarak'],[76.69,78.13,'başladı.']]
W[116:119]=[[66.46,67.2,'Bugün'],[67.49,68.19,'herkes'],[68.45,69.1,"Nike'ı"]]
W[109:112]=[[61.94,62.2,'5'],[62.2,62.45,'yıl'],[62.45,63.02,'daha'],[63.02,63.40,'iki']]
W[105][2]='ayakları'
W.insert(104,[58.64,59.3,'İş'])
W[104+1][2]='kendi'
merge(49,50,'8.000')
W[43][2]='bagajında'
merge(34,35,"500'er")
W[30][2]='koşu'; merge(31,33,'antrenörüyle')
merge(22,23,'üçüncüsü')
W[3][2]="Nike'ı"
json.dump(W,open('words_fixed.json','w'),ensure_ascii=False)
# energy-snap: start to first speech frame within [s-0.15, e]; end clipped
db=np.load('cdb.npy'); sp=db>-46
out=[]
for k,(s,e,t) in enumerate(W):
    i=int((s-0.15)*100); j=int(e*100)
    on=[q for q in range(max(0,i),j) if sp[q]]
    if on: s2=max(on[0]/100, out[-1][1] if out else 0); e2=min(e,(on[-1]+1)/100)
    else: s2,e2=s,e
    if e2-s2<0.12: e2=s2+0.12
    out.append([round(s2,2),round(e2,2),t])
json.dump(out,open('words.json','w'),ensure_ascii=False)
print(' | '.join(f'{i}:{s:.2f}-{e:.2f} {t}' for i,(s,e,t) in enumerate(out)))
