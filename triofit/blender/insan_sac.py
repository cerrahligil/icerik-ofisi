# sac: iki topuz, tel tel. -> kis/sac.npz (telleri dinlenme pozunda, metre)
import bpy,math,random,numpy as np
from mathutils import Vector,Quaternion
from mathutils.bvhtree import BVHTree
random.seed(3);B='/tmp/claude-0/s/294400358625/scratchpad/bl/kis/';bpy.ops.wm.open_mainfile(filepath=B+'giysi.blend');o=bpy.data.objects['vucut'];me=o.data
g=[x.index for x in o.vertex_groups if x.name=='scalp'][0];sc={v.index for v in me.vertices for q in v.groups if q.group==g and q.weight>.3}
V=[v.co.copy() for v in me.vertices];F=[p.vertices[:] for p in me.polygons];bv=BVHTree.FromPolygons(V,F);sf=[f for f in F if all(i in sc for i in f)]
sp=[V[i] for i in sc];print('sac bolgesi',len(sf),[ (min(p[k] for p in sp),max(p[k] for p in sp)) for k in range(3)])
M=Vector((0,-.02,1.50));tris=[(f[0],f[i],f[i+1]) for f in sf for i in range(1,len(f)-1)];al=[(V[b]-V[a]).cross(V[c]-V[a]).length for a,b,c in tris]
def yar(d):
    best=None;p=M.copy()
    h=bv.ray_cast(M+d*.25,-d);return (h[0]-M).length if h[0] else .1
QD={s:Vector((s*.062,.028,.118)).normalized() for s in(1,-1)};K=[];T=[]
N=15
for a,b,c in random.choices(tris,al,k=17000):
    u,v=random.random(),random.random()
    if u+v>1:u,v=1-u,1-v
    p=V[a]+(V[b]-V[a])*u+(V[c]-V[a])*v;s=1 if p.x>.0025*math.sin(p.z*160)+random.gauss(0,.0008) else -1
    dp=(p-M).normalized();q=QD[s];ek=q.orthogonal();fi=random.uniform(0,6.28);tk=(q+Quaternion(q,fi)@ek*random.uniform(.05,.17)).normalized();yy=random.uniform(.001,.0065);dl=random.gauss(0,.0012) if random.random()<.12 else 0;egr=random.gauss(0,.012)
    yan=dp.cross(tk).normalized();st=[]
    for i in range(N):
        w=i/(N-1);d=dp.slerp(tk,w,dp).normalized();d=(d+yan*egr*math.sin(math.pi*w)).normalized();r=yar(d)+min(1,w*5)*yy+.007*math.sin(math.pi*w*.9)**2+dl*math.sin(math.pi*w)*4
        st.append(M+d*r)
    K.append(st);T.append(0)
for s in(1,-1):
    q=QD[s];bz=M+q*(yar(q)+.010);e1=q.orthogonal().normalized();e2=q.cross(e1)
    for _ in range(4200):
        t0=random.uniform(0,6.28);f0=random.uniform(0,6.28);rr=random.uniform(.55,1.)**.5;uz=random.uniform(1.2,3.2);dn=random.uniform(.35,.9);st=[];kac=random.gauss(0,.0015) if random.random()<.1 else 0
        for i in range(N):
            w=i/(N-1);th=t0+uz*w;ph=f0+dn*uz*w*1.5;yv=.0165*rr*(1+.1*math.sin(3*th+ph))+kac*w*3;R=.0185+yv*math.cos(ph);st.append(bz+(e1*math.cos(th)+e2*math.sin(th))*R+q*(.013+yv*math.sin(ph)*1.05))
        K.append(st);T.append(1)
np.savez_compressed(B+'sac.npz',k=np.array([[p[:] for p in s] for s in K],'f'),t=np.array(T));print(len(K))
