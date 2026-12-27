"""v1 (77,8 sn) zamanlarını v2 kesimine çevirir. Slayt ve efekt sabitleri v1 zamanında kalır; M(t) yeni zamanı, MI(t) eskisini verir."""
import json,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__))
_o=json.load(open(D+'/words_v1.json')); _n=json.load(open(D+'/words.json'))
X=[0.]+[w[0] for w in _o[1:]]+[_o[-1][1],77.9]; Y=[0.]+[w[0] for w in _n[1:]]+[_n[-1][1],72.2]
def M(t): return float(np.interp(t,X,Y))
def MI(t): return float(np.interp(t,Y,X))
