"""Blender (pip bpy) ile kahve sahnesi, Cycles.
python kahve.py <cikti> <genislik> <ornek> [ilk son]   -> kare aralığı verilmezse tek kare (45)
KAPAK=1 ortam degiskeni: kapak on katmani (masa + fincan + cekirdek, arkasi seffaf; Esra bu katmanin arkasina konur).
SAHNE=2: yakin cekim, kahve fincana dokulur (60 kare).
SAHNE=4/5: mutfakta ev tipi kahve makinesi, genel/yakin cekim (mutfak.py). KARE: cekim uzunlugu, KOY: tek karede hangi kare.
SAHNE=3: bos stüdyo, solda dev fincan; Esra'nin gercek goruntusu one konur."""
import bpy,math,os,random,sys
from mathutils import Vector,noise
OUT,GEN,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);ARA=[int(x) for x in sys.argv[4:6]]
KAPAK=os.environ.get('KAPAK');SAH=os.environ.get('SAHNE','');DN=int(os.environ.get('KARE',60));DOK=SAH in('2','4','5','6','7');D0,D1=[float(q) for q in os.environ.get('DOLUM','0,1').split(',')];STU=os.environ.get('SAHNE')=='3';random.seed(7);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;N=100
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(1,3,5)];return [x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c]+[1]
def mat(ad,renk,r,**k):
    m=bpy.data.materials.new(ad);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=lin(renk);p.inputs['Roughness'].default_value=r
    for a,v in k.items():p.inputs[a.replace('_',' ')].default_value=v
    return m,m.node_tree,p
def nd(t,tip,**k):
    n=t.nodes.new(tip)
    for a,v in k.items():
        if a[0]=='i' and a[1:].isdigit():n.inputs[int(a[1:])].default_value=v
        elif a in n.inputs:n.inputs[a].default_value=v
        else:setattr(n,a,v)
    return n
def rampa(t,*d):
    n=t.nodes.new('ShaderNodeValToRGB');e=n.color_ramp.elements
    while len(e)<len(d):e.new(.5)
    for x,(p,c) in zip(e,d):x.position=p;x.color=lin(c)
    return n
def nesne(ad,v,f,m,sub=0):
    me=bpy.data.meshes.new(ad);me.from_pydata(v,[],f);me.materials.append(m)
    for p in me.polygons:p.use_smooth=True
    me.update();o=bpy.data.objects.new(ad,me);S.collection.objects.link(o)
    if sub:x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=sub
    return o
def torna(ad,pr,m,sub=2,n=64):
    v=[(r*math.cos(a),r*math.sin(a),z) for r,z in pr for a in[2*math.pi*i/n for i in range(n)]]
    f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)];return nesne(ad,v,f,m,sub)
# --- malzemeler (procedural texture + normal/bump + PBR)
ser,t,p=mat('seramik','#f3ebdf',.22,Coat_Weight=.5,Coat_Roughness=.06)
g=nd(t,'ShaderNodeTexNoise',Scale=26.,Detail=2.);r=rampa(t,(.0,'#6b4a35'),(.27,'#8a6448'),(.30,'#f3ebdf'));t.links.new(g.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color'])
g2=nd(t,'ShaderNodeTexNoise',Scale=5.);b=nd(t,'ShaderNodeBump',Strength=.05,Distance=.05);t.links.new(g2.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal'])
kah,t,p=mat('kahve','#2a1006',.12,Specular_IOR_Level=.5)
ge=nd(t,'ShaderNodeTexCoord');uz=nd(t,'ShaderNodeVectorMath',operation='LENGTH');nz=nd(t,'ShaderNodeTexNoise',Scale=3.2,Detail=6.,Distortion=1.6)
t.links.new(ge.outputs['Object'],uz.inputs[0]);t.links.new(ge.outputs['Object'],nz.inputs['Vector'])
to=nd(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i1=.55);t.links.new(nz.outputs[0],to.inputs[0]);t.links.new(uz.outputs['Value'],to.inputs[2])
r=rampa(t,(.30,'#1c0904'),(.50,'#3a1708'),(.74,'#7d3d14'),(.93,'#c07f3c'));dv=nd(t,'ShaderNodeMath',operation='DIVIDE',i1=1.45);t.links.new(to.outputs[0],dv.inputs[0]);t.links.new(dv.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color'])
vo=nd(t,'ShaderNodeTexVoronoi',Scale=34.);t.links.new(ge.outputs['Object'],vo.inputs['Vector']);b=nd(t,'ShaderNodeBump',Strength=.18,Distance=.02);t.links.new(vo.outputs['Distance'],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal']);p.inputs['Roughness'].default_value=.25
cek,t,p=mat('cekirdek','#3a1a0c',.36,Coat_Weight=.35,Coat_Roughness=.2)
oi=nd(t,'ShaderNodeObjectInfo');r=rampa(t,(.0,'#2b1208'),(.5,'#43200f'),(1.,'#5c2f17'));t.links.new(oi.outputs['Random'],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color'])
g=nd(t,'ShaderNodeTexNoise',Scale=18.,Detail=5.);b=nd(t,'ShaderNodeBump',Strength=.25,Distance=.03);tc=nd(t,'ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],g.inputs['Vector']);t.links.new(g.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal'])
zem,t,p=mat('zemin','#ee4304',.16,Coat_Weight=.6,Coat_Roughness=.05)
g=nd(t,'ShaderNodeTexNoise',Scale=1.3,Detail=4.);r=rampa(t,(.35,'#1a1a1a'),(.7,'#707070'));t.links.new(g.outputs[0],r.inputs[0]);# yalniz fincanin cevresi parlak; fon mat (yoksa isik kutulari fonda leke yapar)
po=nd(t,'ShaderNodeNewGeometry');sp=nd(t,'ShaderNodeSeparateXYZ');t.links.new(po.outputs['Position'],sp.inputs[0])
def gec(a,b,c,e):
    m=nd(t,'ShaderNodeMapRange',interpolation_type='SMOOTHSTEP');t.links.new(sp.outputs['Y'],m.inputs['Value'])
    for k,v in zip(('From Min','From Max','To Min','To Max'),(a,b,c,e)):m.inputs[k].default_value=v
    return m
mx=nd(t,'ShaderNodeMath',operation='MAXIMUM');t.links.new(r.outputs[0],mx.inputs[0]);t.links.new(gec(1.5,4.6,0,.95).outputs[0],mx.inputs[1]);t.links.new(mx.outputs[0],p.inputs['Roughness'])
t.links.new(gec(1,3.6,.6,0).outputs[0],p.inputs['Coat Weight']);t.links.new(gec(1.5,4.6,.5,.0).outputs[0],p.inputs['Specular IOR Level'])
# --- zemin + kavisli fon
pr=[(-9,0),(1.7,0),(1.78,-.03),(1.8,-.1),(1.8,-2)] if KAPAK else [(-9,0),(5,0)]+[(5+3*math.sin(a),3-3*math.cos(a)) for a in[math.pi/2*i/12 for i in range(1,13)]]+[(8,24)]
nesne('fon',[(x,y,z) for y,z in pr for x in(-22,22)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pr)-1)],zem)
# --- fincan + tabak + kulp + kahve
Zc=.17
torna('fincan',[(.0,0),(.5,0),(.56,.0),(.58,.05),(.66,.12),(.86,.42),(.98,.9),(1.03,1.38),(1.045,1.44),(1.01,1.465),(.975,1.44),(.955,1.36),(.91,.9),(.79,.46),(.58,.2),(.0,.16)],ser).location.z=Zc
torna('tabak',[(.0,.05),(.6,.05),(.62,.0),(.74,.0),(.78,.05),(1.2,.13),(1.62,.27),(1.665,.30),(1.65,.335),(1.6,.325),(1.18,.2),(.8,.13),(.66,.115),(.62,.14),(.0,.14)],ser)
def boru(yol,ry,rz,m,n=20):
    v=[];P=[Vector(q) for q in yol]
    for i,q in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();u=Vector((0,1,0));w=d.cross(u)
        for k in range(n):a=2*math.pi*k/n;v.append(tuple(q+u*ry*math.cos(a)+w*rz*math.sin(a)))
    return nesne('kulp',v,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(P)-1) for k in range(n)],m,1)
def bez(a,b,c,d,n=30):return [tuple((1-s)**3*a[i]+3*(1-s)**2*s*b[i]+3*(1-s)*s*s*c[i]+s**3*d[i] for i in range(3)) for s in[k/n for k in range(n+1)]]
k=boru(bez((.95,0,1.16),(1.75,0,1.5),(1.75,0,.3),(.8,0,.42)),.12,.075,ser);k.location.z=Zc;k.rotation_euler.z=math.radians(-28)
yuzey=torna('kahve',[(.0001,0),(.3,0),(.6,0),(.93,0),(.945,.012)],kah,1);yuzey.location.z=Zc+1.27
# --- cekirdek agi, sonra ayni ag cok kez (instancing)
def cekirdek():
    v=[];f=[];U,V=56,36
    for j in range(V+1):
        for i in range(U):
            a=2*math.pi*i/U;h=math.pi*j/V;x,y,z=math.sin(h)*math.cos(a),math.sin(h)*math.sin(a),math.cos(h)
            if z>0:
                z*=.32;c=abs(x-.10*math.sin(y*3.1));z-=.24*math.exp(-(c/.085)**2)*max(0,1-abs(y)**4)
            v.append((x*.72,y*1.02,z*.62))
    for j in range(V):
        for i in range(U):f.append((j*U+i,(j+1)*U+i,(j+1)*U+(i+1)%U,j*U+(i+1)%U))
    return nesne('cek0',v,f,cek,1)
c0=cekirdek();c0.hide_render=True;c0.location=(0,0,-50)
def kopya(loc,rot,s):
    o=bpy.data.objects.new('c',c0.data);x=o.modifiers.new('s','SUBSURF');x.levels=x.render_levels=1;o.location=loc;o.rotation_euler=rot;o.scale=(s,)*3;S.collection.objects.link(o);return o
yer=[]
while len(yer)<(16 if KAPAK else 46):
    a=random.uniform(0,2*math.pi);R=random.uniform(1.95,5.2);q=(R*math.cos(a),R*math.sin(a)*.95)
    if all(math.dist(q,z)>.37 for z in yer) and -3.6<q[1]<(1.5 if KAPAK else 9) and (not KAPAK or abs(q[0])<3.2 and not(abs(q[0])<1.95 and q[1]<-1.3)):
        yer.append(q);ust=random.random()<.5;kopya((q[0],q[1],.055 if not ust else .125),(math.pi*(not ust)+random.uniform(-.12,.12),random.uniform(-.12,.12),random.uniform(0,6.3)),.19)
bos=[]
# kapakta cekirdekler nesnelere, yuze ve yaziya degmeyen sabit yerlerde
SB=[(-2.3,0,2.92),(-1.55,.3,2.5),(-2.62,-.3,4.9),(-1.3,.5,4.72),(1.35,.4,4.8),(2.62,0,3.42),(1.72,.3,2.45),(2.66,-.3,2.2)]
while len(bos)<(0 if DOK or STU else len(SB) if KAPAK else 34):
    q=(random.uniform(-2.7,2.7),random.uniform(-2.2,3.2),random.uniform(1.4,6.6))
    if KAPAK:q=SB[len(bos)]
    if not KAPAK and ((math.hypot(q[0],q[1])<2.3 and q[2]<3.3) or any(math.dist(q,z)<.6 for z in bos)):continue
    bos.append(q);o=kopya(q,[random.uniform(0,6.3) for _ in'xyz'],random.uniform(.18,.23));hz=random.uniform(.5,.95)
    for fr,s in((1,.5),(N,-.5)):
        o.location=(q[0],q[1],q[2]+s*hz);o.keyframe_insert('location',frame=fr)
        o.rotation_euler=[e+ (s+.5)*1.7*w for e,w in zip(o.rotation_euler,(1,.6,.8))];o.keyframe_insert('rotation_euler',frame=fr)
# --- isik: buyuk softbox + kenar isigi + dolgu
def alan(loc,hed,w,h,guc,renk):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=w;l.size_y=h;l.energy=guc;l.color=renk;o=bpy.data.objects.new('a',l);o.location=loc;o.rotation_euler=(Vector(hed)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);o.visible_camera=False
alan((-5,-3,6.5),(0,0,1),3.2,4.5,640,(1,.93,.84));alan((5.2,2.6,4.6),(0,0,1.1),1.2,5,560,(1,.80,.6));alan((0,1.5,9.5),(0,2.5,0),6,4,200,(1,.9,.8));alan((3,-7,2.5),(0,0,1.5),4,4,45,(1,.95,.9))
w=bpy.data.worlds.new('d');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.45,.2,1);w.node_tree.nodes['Background'].inputs[1].default_value=.12
# --- kamera: yavasca yaklasir
c=bpy.data.cameras.new('k');cam=bpy.data.objects.new('k',c);S.collection.objects.link(cam);S.camera=cam;c.lens=50;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.dof.aperture_fstop=.5
od=bpy.data.objects.new('odak',None);od.location=(0,-.75,1.45);S.collection.objects.link(od);c.dof.focus_object=od
for fr,loc in((1,(-1.0,-12.2,6.6)),(N,(.25,-10.0,5.9))):
    cam.location=loc;cam.rotation_euler=(Vector((0,0,1.9))-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=fr);cam.keyframe_insert('rotation_euler',frame=fr)
S.frame_start,S.frame_end=1,N
if KAPAK:
    cam.animation_data_clear();cam.location=(0,-12,4.5);cam.rotation_euler=(math.pi/2,0,0);c.lens=42.7;c.shift_y=-.115;c.dof.aperture_fstop=1.1;S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
if DOK:
    S.frame_end=DN;metal,_,_=mat('metal','#d8d4ce',.16,Metallic=1.);H=Zc+4.2
    akm,_,_=mat('akan','#4a1f0a',.1,Coat_Weight=.6)
    # iki agizli metal musluk; govdesi kadrajin ustune uzanir
    torna('govde',[(.0,-.12),(.2,-.12),(.27,-.05),(.27,.25),(.62,.42),(.66,.5),(.66,1.1),(.6,1.16),(.6,6)],metal,1).location.z=H
    for sx in(-1,1):
        a=boru(bez((0,0,H),(sx*.05,0,H-.35),(sx*.3,0,H-.45),(sx*.3,0,H-1.15)),.15,.15,metal,28)
        so=a.modifiers.new('k','SOLIDIFY');so.thickness=.035
        # akan kahve: asagi incelen, hafif dalgali serit; dalga her karede asagi iner
        n,pt=22,90;akan=nesne('akis',[(0,0,0)]*(n*(pt+1)),[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(pt) for k in range(n)],akm)
        akan.shape_key_add(name='Temel')
        for fr in range(1,DN+2):
            kk=akan.shape_key_add(name=f'k{fr}');dip=Zc+.93+.34*(D0+(D1-D0)*fr/DN)-.02
            for i in range(pt+1):
                u=i/pt;z=H-1.12+(dip-(H-1.12))*u;R=(.075-.04*u**.6)*(1+.14*noise.noise(Vector((sx*7,z*2.3+fr*.42,0))))+(.05*max(0,(u-.96)/.04)**2)
                ox=.018*u*noise.noise(Vector((sx*3,z*1.1+fr*.3,5)));oy=.018*u*noise.noise(Vector((sx*9,z*1.1+fr*.3,8)))
                for q in range(n):an=2*math.pi*q/n;kk.data[i*n+q].co=(sx*.3+ox+R*math.cos(an),oy+R*math.sin(an),z)
            for f_,v_ in((fr-1,0),(fr,1),(fr+1,0)):kk.value=v_;kk.keyframe_insert('value',frame=f_)
    # yuzey yukselir, halka dalgalar yayilir
    for fr,z,b_ in((1,.93+.34*D0,.968+.032*D0),(DN,.93+.34*D1,.968+.032*D1)):yuzey.location.z=Zc+z;yuzey.scale=(b_,b_,1);yuzey.keyframe_insert('location',frame=fr);yuzey.keyframe_insert('scale',frame=fr)
    t=kah.node_tree;bp=[x for x in t.nodes if x.type=='BUMP'][0]
    ayr=nd(t,'ShaderNodeSeparateXYZ');co=[x for x in t.nodes if x.type=='TEX_COORD'][0];mt=nd(t,'ShaderNodeMath',operation='ABSOLUTE');t.links.new(co.outputs['Object'],ayr.inputs[0]);t.links.new(ayr.outputs['X'],mt.inputs[0])
    ck=nd(t,'ShaderNodeMath',operation='SUBTRACT',i1=.3);t.links.new(mt.outputs[0],ck.inputs[0]);bi=nd(t,'ShaderNodeCombineXYZ');t.links.new(ck.outputs[0],bi.inputs[0]);t.links.new(ayr.outputs['Y'],bi.inputs[1])
    bo=nd(t,'ShaderNodeVectorMath',operation='LENGTH');t.links.new(bi.outputs[0],bo.inputs[0]);ca=nd(t,'ShaderNodeMath',operation='MULTIPLY_ADD',i1=52.);t.links.new(bo.outputs['Value'],ca.inputs[0])
    for fr,v_ in((1,0),(DN,-38*DN/60)):ca.inputs[2].default_value=v_;ca.inputs[2].keyframe_insert('default_value',frame=fr)
    si=nd(t,'ShaderNodeMath',operation='SINE');t.links.new(ca.outputs[0],si.inputs[0]);so_=nd(t,'ShaderNodeMapRange');t.links.new(bo.outputs['Value'],so_.inputs[0]);so_.inputs['From Max'].default_value=.65;so_.inputs['To Min'].default_value=1;so_.inputs['To Max'].default_value=.0
    ca2=nd(t,'ShaderNodeMath',operation='MULTIPLY');t.links.new(si.outputs[0],ca2.inputs[0]);t.links.new(so_.outputs[0],ca2.inputs[1]);b2=nd(t,'ShaderNodeBump',Strength=.2,Distance=.03);t.links.new(ca2.outputs[0],b2.inputs['Height']);t.links.new(bp.outputs[0],b2.inputs['Normal']);t.links.new(b2.outputs[0],[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0].inputs['Normal'])
    cam.animation_data_clear();od.location=(0,-.2,1.45)
    for fr,loc in((1,(.9,-8.2,5.3)),(DN,(.2,-7.3,4.7))):
        cam.location=loc;cam.rotation_euler=(Vector((0,0,1.9))-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=fr);cam.keyframe_insert('rotation_euler',frame=fr)
_d=os.path.dirname(os.path.abspath(__file__))
if SAH in('4','5','6','7') and not KAPAK:exec(open(_d+'/mutfak.py').read())
if SAH=='7':S.render.resolution_x,S.render.resolution_y=GEN,GEN*16//9
if SAH=='7' and KAPAK:
    for o in list(S.objects):   # fincan, tabak, cekirdek kalkar; masa ve isik kalir
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    def sil(*a):pass
if SAH=='9' and KAPAK:   # kapak masasinda camasir sepeti (model: balkon.py)
    for o in list(S.objects):
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    _y=open(_d+'/yatak.py').read();_b=open(_d+'/balkon.py').read();exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_b[_b.index("RK=dict("):_b.index("sab=lambda")])
    _s=sepet((1.52,-.5,0),4.1);_s.rotation_euler=(0,0,math.radians(-14));od.location=(1.5,-1.4,1.4);c.dof.aperture_fstop=2.
if SAH=='10' and KAPAK:   # kapak masasinda cizgi film cocugu + balon (model: salon.py)
    for o in list(S.objects):
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    _y=open(_d+'/yatak.py').read();_s=open(_d+'/salon.py').read();import bmesh;from mathutils import Matrix,Quaternion;import numpy as np;exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_s[_s.index('RK=dict('):_s.index('# --- salon')]);cer=mat('cerceve','#fbf8f0',.4)[0];exec(_s[_s.index("def kure("):_s.index("kure('top'")]);exec(_s[_s.index('def kapsul('):_s.index('yum=lambda')])
    _c,_p=cocuk((1.62,-.5,0),math.radians(-10),3.0);_p(0,0,(150,30),(-4,-7),0);od.location=(1.6,-1.0,1.8);c.dof.aperture_fstop=2.8
if SAH=='11' and KAPAK:   # kapak masasinda dev '3' + spor ayakkabi + dambil (model: hata.py)
    for o in list(S.objects):
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    _y=open(_d+'/yatak.py').read();_s=open(_d+'/salon.py').read();_h=open(_d+'/hata.py').read();import numpy as np;exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_s[_s.index('RK=dict('):_s.index('# --- salon')]);exec(_s[_s.index('yum=lambda'):_s.index("if SAH!='saklan'")]);exec(_h[_h.index('def bos('):_h.index('def saksi(')])
    f_=bpy.data.curves.new('3','FONT');f_.body='3';f_.size=3.7;f_.align_x='CENTER';f_.extrude=.26;f_.bevel_depth=.09;f_.bevel_resolution=6;f_.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf');f_.materials.append(PL['krem']);_o=bpy.data.objects.new('3',f_);S.collection.objects.link(_o);_o.location=(1.60,-.25,.12);_o.rotation_euler=(math.pi/2,0,math.radians(-14))
    _a=ayakkabi('#6fb28b',ol=4.4);_a.location=(1.12,-.95,0);_a.rotation_euler=(0,0,math.radians(-62));od.location=(1.5,-1.1,1.);c.dof.aperture_fstop=3.
if SAH=='12' and KAPAK:   # kapak masasinda kucuk merdiven + tirmanan ayakkabi (9. gun)
    for o in list(S.objects):
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    _y=open(_d+'/yatak.py').read();_s=open(_d+'/salon.py').read();_h=open(_d+'/hata.py').read();import numpy as np;exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_s[_s.index('RK=dict('):_s.index('# --- salon')]);exec(_s[_s.index('yum=lambda'):_s.index("if SAH!='saklan'")]);exec(_h[_h.index('def bos('):_h.index('def saksi(')])
    for i in range(4):kutu('bs',(.62+.42*i,2.55),(-1.05,.35),(.0 if i==0 else .36*i,.36*(i+1)-.05),PL['yesil'],.02);kutu('bt',(.58+.42*i,2.55),(-1.10,.40),(.36*(i+1)-.07,.36*(i+1)),PL['krem'],.03);kutu('sr',(.60+.42*i,.66+.42*i),(-1.04,.34),(.36*(i+1)-.002,.36*(i+1)+.006),PL['turuncu'],.003)
    _a=ayakkabi('#f7f2e6',ol=3.0);_a.location=(.42,-1.02,.0);_a.rotation_euler=(0,0,math.radians(78));_a=ayakkabi('#f7f2e6',ol=3.0);_a.location=(1.20,-.62,.74);_a.rotation_euler=(0,0,math.radians(84));od.location=(1.3,-.8,.7);c.dof.aperture_fstop=3.2
if SAH=='13' and KAPAK:   # kapak masasinda masa saati: 10 dakikalik yesil dilim + ayakkabi (10. gun)
    for o in list(S.objects):
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    _y=open(_d+'/yatak.py').read();_s=open(_d+'/salon.py').read();_h=open(_d+'/hata.py').read();import numpy as np;exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_s[_s.index('RK=dict('):_s.index('# --- salon')]);exec(_s[_s.index('yum=lambda'):_s.index("if SAH!='saklan'")]);exec(_h[_h.index('def bos('):_h.index('def saksi(')])
    k_=bos('saat',(1.50,-.10,1.22));k_.rotation_euler=(math.radians(-6),0,math.radians(-16));R_=.95
    def sk(o,y=0.,r=0.):o.parent=k_;o.location=(0,y,0);o.rotation_euler=(math.pi/2,0,0);return o
    sk(torna('kas',[(.0001,-.22),(R_+.10,-.22),(R_+.17,-.14),(R_+.17,.14),(R_+.10,.22),(R_,.20),(R_-.02,.10),(.0001,.10)],PL['krem'],1,128));sk(torna('yz',[(.0001,.115),(R_,.115)],mat('yz','#fffaf0',.6)[0],0,96))
    v=[(0,-.125,0)]+[(R_*.93*math.sin(a),-.125,R_*.93*math.cos(a)) for a in np.linspace(0,math.pi/3,24)];o=nesne('dlm',v,[(0,q+1,q) for q in range(1,24)],PL['yesil']);o.parent=k_
    for i in range(12):a=i*math.pi/6;L=.17 if i%3==0 else .10;o=kutu('cz',(-.024,.024),(-.012,.0),(-L,0),mat('cz','#2c3340',.5)[0],.004);o.parent=k_;o.location=(R_*.92*math.sin(a),-.128,R_*.92*math.cos(a));o.rotation_euler=(0,a,0)
    for a,L,w_ in((0,.52,.045),(math.pi/3,.80,.034)):o=kutu('ib',(-w_,w_),(-.03,0),(-.10,L),mat('ibr','#2c3340',.4)[0],.02);o.parent=k_;o.location=(0,-.145-.02*(L>.6),0);o.rotation_euler=(0,a,0)
    sk(torna('gb',[(.0001,.21),(.06,.21),(.075,.19),(.075,.10)],PL['sari'],1,40))
    for e in(-1,1):o=torna('ay',[(.0001,-.02),(.07,.0),(.10,.30),(.0001,.34)],PL['krem'],1,32);o.location=(1.50+e*.58,-.10-e*.17,-.0)
    _a=ayakkabi('#6fb28b',ol=3.3);_a.location=(.95,-.98,0);_a.rotation_euler=(0,0,math.radians(-66));od.location=(1.5,-.8,.9);c.dof.aperture_fstop=3.4
if SAH=='14' and KAPAK:   # kapak masasinda minik otobus + durak tabelasi + ayakkabi (model: durak.py; 11. gun)
    for o in list(S.objects):
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    _y=open(_d+'/yatak.py').read();_s=open(_d+'/salon.py').read();_h=open(_d+'/hata.py').read();import numpy as np;exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_s[_s.index('RK=dict('):_s.index('# --- salon')]);exec(_s[_s.index('yum=lambda'):_s.index("if SAH!='saklan'")]);exec(_h[_h.index('def bos('):_h.index('def saksi(')])
    import bmesh;exec(_s[_s.index('def kure('):_s.index("kure('top'")]);_u=open(_d+'/durak.py').read();CAMM=None;exec(_u[_u.index('def tekerlek('):_u.index('def disari(')]);k_,_=otobus('krem','yesil');k_.scale=(.55,)*3;k_.location=(1.62,.25,0);k_.rotation_euler=(0,0,math.radians(141))
    t_=bos('tbl',(2.28,-.62,0));t_.rotation_euler=(0,0,math.radians(-14));o=torna('dr',[(.0001,0),(.20,0),(.20,.05),(.03,.07),(.03,1.45),(.0001,1.45)],PL['krem'],1,40);o.parent=t_
    for q in(kutu('t',(-.25,.25),(-.05,.03),(1.28,1.78),PL['yesil'],.05,5),kutu('i',(-.15,.15),(-.075,-.05),(1.42,1.66),PL['krem'],.03,4),kutu('i',(-.11,.11),(-.085,-.07),(1.53,1.62),PL['yesil'],.01,3),kure('i',.034,PL['krem'],(-.09,-.06,1.40)),kure('i',.034,PL['krem'],(.09,-.06,1.40))):q.parent=t_
    _a=ayakkabi('#6fb28b',ol=3.3);_a.location=(1.30,-1.25,0);_a.rotation_euler=(0,0,math.radians(-66));od.location=(1.3,-.8,.6);c.dof.aperture_fstop=3.4
if SAH=='15' and KAPAK:   # kapak masasinda mor zemin, isirilmis kurabiye (model: zihin.py; Zihin bolumu 1)
    for o in list(S.objects):
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    _y=open(_d+'/yatak.py').read();_s=open(_d+'/salon.py').read();_h=open(_d+'/hata.py').read();import numpy as np;exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_s[_s.index('RK=dict('):_s.index('# --- salon')]);exec(_s[_s.index('yum=lambda'):_s.index("if SAH!='saklan'")]);exec(_h[_h.index('def bos('):_h.index('def saksi(')])
    import bmesh,random;exec(_s[_s.index('def kure('):_s.index("kure('top'")]);_u=open(_d+'/zihin.py').read();exec(_u[_u.index('def tabak('):_u.index('def el(')])
    zem.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#5b32c4')
    t_=bos('tb',(1.50,-.35,0));t_.scale=(1.75,)*3;tabak(t_,.60);k_=kurabiye(None,.78,3,1);k_.location=(1.50,-.30,.93);k_.rotation_euler=(math.radians(76),0,math.radians(-10))
    rn=random.Random(8);[kure('kr',rn.uniform(.018,.040),KUR,(1.5+rn.uniform(-.75,.75),-.35+rn.uniform(-.85,-.45),.09),(1,1,.7),1) for _ in range(12)]
    bpy.data.textures['kt'].noise_scale=.16;[setattr(q.modifiers['d'],'strength',.045) for q in k_.children if 'd' in q.modifiers]
    od.location=(1.4,-.8,.7);c.dof.aperture_fstop=3.4
if SAH=='8' and KAPAK:   # kapak masasinda zilli saat (model: yatak.py)
    for o in list(S.objects):
        if o.type=='MESH' and not(o.data.materials and o.data.materials[0].name=='zemin'):bpy.data.objects.remove(o,do_unlink=True)
    import textwrap
    _y=open(_d+'/yatak.py').read();exec(_y[_y.index('def kutu('):_y.index('def alan(')]);exec(textwrap.dedent(_y[_y.index("    grn=mat("):_y.index("    SY=Vector((KX")]))
    kok.scale=(15.2,)*3;kok.location=(1.5,-.7,-.045-.0125*15.2);kok.rotation_euler=(0,math.radians(1),math.radians(-9));kdr.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=lin('#fff6e8');kdr.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.35;tok.rotation_euler=(0,math.radians(9),0);od.location=(1.5,-1.1,1.6);c.dof.aperture_fstop=1.6
if SAH=='7':exec('from mathutils import Matrix');exec(open(_d+'/telefon.py').read())
if SAH=='6':exec(open(_d+'/esneme.py').read())
if STU:
    for q in S.objects:
        if q.type=='LIGHT':q.visible_glossy=q.location.y>-5   # on isigin zemindeki beyaz yansimasi gorunmesin
    cam.animation_data_clear();cam.location=(1.55,-13.2,2.5);cam.rotation_euler=(math.radians(87.5),0,0);c.lens=43;c.shift_y=.03;c.dof.aperture_fstop=.9;od.location=(1.9,-1.8,1);S.frame_end=1
HZ=os.environ.get('HIZLI');S.render.engine='CYCLES';y=S.cycles;y.device='CPU';y.samples=ORN;y.use_adaptive_sampling=True;y.adaptive_threshold=.03;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.denoising_prefilter='FAST' if HZ else 'ACCURATE';y.max_bounces=4 if HZ else 6;y.diffuse_bounces=2 if HZ else 3;y.glossy_bounces=3 if HZ else 4;y.caustics_reflective=y.caustics_refractive=False;y.sample_clamp_indirect=6
S.render.resolution_x=GEN;S.render.resolution_y=GEN*16//9;S.render.resolution_percentage=100;S.render.use_persistent_data=True;S.render.use_motion_blur=False
S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
if SAH=='6':
    for f in(range(ARA[0],ARA[1]+1,int(os.environ.get('ADIM',1))) if ARA else [int(q) for q in os.environ['KOY'].split(',')]):
        karele(f);S.render.filepath=f'{OUT}/k_{f:04d}.png';bpy.ops.render.render(write_still=True)
elif ARA:
    S.frame_start,S.frame_end=ARA;S.frame_step=int(os.environ.get('ADIM',1));S.render.filepath=OUT+'/k_####.png';bpy.ops.render.render(animation=True)
else:S.frame_set(int(os.environ.get('KOY',35 if DOK else 45)));S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
