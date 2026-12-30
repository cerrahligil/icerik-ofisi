"""6. gun: camasir asarken hareket (kendi 3D modelimiz, logo yok). yatak.py yardimcilarini kullanir. CEK:
 makine (donen kazan, dongu 24 kare) | ip (camasirli ip, tek kare) | topuk (parmak ucuna yukselme 0-30) | as (arkadan: yuksel, uzan, as 0-47; 60+ yana esneme) | egil (dizleri bukerek sepete 0-36) | yanlis (belden egilme, 0-36)
KISI=<bl/kis> CEK=as python balkon.py <cikti> <genislik> <ornek> <kareler>; MASKE=1: yalniz hareket edenler beyaz"""
import bpy,math,os,random,sys,bmesh,numpy as np
from mathutils import Vector,Matrix,Quaternion,noise
OUT,GEN,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);KL=[int(q) for q in sys.argv[4].split(',')];CEK=os.environ['CEK'];KI=os.environ['KISI']
random.seed(5);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;_d=os.path.dirname(os.path.abspath(__file__))
_k=open(_d+'/kahve.py').read();exec(_k[_k.index('def lin(h)'):_k.index('# --- malzemeler')]);os.makedirs(OUT,exist_ok=True)
_y=open(_d+'/yatak.py').read();exec(_y[_y.index('def kutu('):_y.index('# --- oda')])
RK=dict(krem='#f9f3e6',yesil='#6fb28b',turuncu='#f58a55',sari='#f7d26a',mavi='#93bcd8',pembe='#f0b4bd',lac='#4a5c86');KM={k:kumas('k_'+k,v,.85,300.,.15) for k,v in RK.items()}
for k in KM.values():   # gunesi gecirsin
    t=k.node_tree;p=t.nodes['Principled BSDF'];tr=nd(t,'ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=p.inputs['Base Color'].default_value;mx=nd(t,'ShaderNodeMixShader');mx.inputs[0].default_value=.35;ou=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];t.links.new(p.outputs[0],mx.inputs[1]);t.links.new(tr.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],ou.inputs[0])
HAR=[]   # hareket eden nesneler (maske)
def izgara(P,n,m_):   # P(u,v)->(x,y,z)
    return [P(i/n,j/m_) for i in range(n+1) for j in range(m_+1)],[(i*(m_+1)+j,(i+1)*(m_+1)+j,(i+1)*(m_+1)+j+1,i*(m_+1)+j+1) for i in range(n) for j in range(m_)]
def ort_(ad,parca,m):
    v=[];f=[]
    for a,b in parca:q=len(v);v+=a;f+=[tuple(i+q for i in c) for c in b]
    o=nesne(ad,v,f,m,1);s=o.modifiers.new('k','SOLIDIFY');s.thickness=.004;return o
def dalga(x,z,s):d=max(0,-z);return .028*d*math.sin(x*17+s*3)+.05*d*d*math.sin(x*5+s)+.012*noise.noise(Vector((x*9,z*6,s)))
def tisort(m,s,W=.46,H=.58):   # ust kenar z=0
    yk=lambda x:-.055*max(0,1-(x/.085)**2)**.5 if abs(x)<.085 else 0
    def gv(u,v):x=(u-.5)*W;z0=yk(x)-.02*abs(x)/(W/2);z=z0+(-H-z0)*v;return (x*(1+.05*v),dalga(x,z,s),z)
    L=[izgara(gv,26,22)]
    for e in(-1,1):
        def kl(u,v,e=e):x=e*(W/2+.15*u);z=-.02-.10*u*.9-(.17-.03*u)*v;return (x-e*.045*v*u,dalga(x,z,s)+.004,z)
        L.append(izgara(kl,8,8))
    return ort_('tisort',L,m)
def havlu(m,s,W=.42,H=.72):return ort_('havlu',[izgara(lambda u,v:((u-.5)*W,dalga((u-.5)*W,-H*v,s),-H*v-.012*math.sin(math.pi*u)),22,26)],m)
def corap(m,s):
    def P(u,v):
        w=.085;z=-.24*v;x=(u-.5)*w
        if v>.62:q=(v-.62)/.38;a=q*math.pi/2;x=(u-.5)*w*math.cos(a)+.11*q;z=-.24*.62-.06*math.sin(a)+(.5-u)*w*-math.sin(a)*.9
        return (x,.006*math.sin(z*30+s),z)
    return ort_('corap',[izgara(P,8,20)],m)
def pant(m,s):
    L=[izgara(lambda u,v:((u-.5)*.36,dalga((u-.5)*.36,-.2*v,s),-.2*v),18,8)]
    for e in(-1,1):L.append(izgara(lambda u,v,e=e:(e*(.005+.178*u-.02*v*u+.02*v),dalga(e*.18*u,-.2-.6*v,s+e),-.2-.6*v),10,22))
    return ort_('pant',L,m)
man,_,_=mat('mandal','#d9a85e',.5)
def mandal(x,y,z):o=kutu('mandal',(-.006,.006),(-.011,.011),(-.035,.028),man,.003,2);o.location=(x,y,z);o.rotation_euler=(0,random.uniform(-.1,.1),0);return o
def sepet(yer,ol=1.):
    hs=ahsap('hasir',(30,30,60));v=[];f=[];n=72;kt=13;P=[]
    for j in range(kt):   # orgu halkalar
        z=.02+j*.024;r=.19+.055*j/kt;cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=.0125;cu.bevel_resolution=2;sp=cu.splines.new('POLY');sp.points.add(n-1);sp.use_cyclic_u=True
        for i,p in enumerate(sp.points):a=2*math.pi*i/n;q=r+.0075*math.sin(a*18+math.pi*j);p.co=(q*1.25*math.cos(a),q*math.sin(a),z,1)
        cu.materials.append(hs);o=bpy.data.objects.new('hasir',cu);S.collection.objects.link(o);P.append(o)
    P.append(kutu('dip',(-.2,.2),(-.15,.15),(.0,.02),hs,.01))
    for i,(k,x,y) in enumerate((('krem',-.12,.02),('yesil',.1,.05),('sari',.02,-.08),('turuncu',.14,-.07),('mavi',-.05,.1),('pembe',-.15,-.08))):   # buruk camasirlar
        def tp(u,v,i=i,x=x,y=y):
            a=2*math.pi*u;b=math.pi*(v*.62);r_=.125*(1+.55*noise.noise(Vector((math.cos(a)*1.6+i*7,math.sin(a)*1.6,b*2)))+.25*(1-abs(noise.noise(Vector((math.cos(a)*3+i,math.sin(a)*3,b*4)))*2)));return (x+r_*math.sin(b)*math.cos(a),y+r_*math.sin(b)*math.sin(a),.25+r_*math.cos(b)*.95)
        a,b=izgara(tp,48,26);P.append(nesne('buruk',a,b,KM[k],1))
    k_=bpy.data.objects.new('sepet',None);S.collection.objects.link(k_);k_.location=yer;k_.scale=(ol,)*3
    for o in P:o.parent=k_
    return k_
sab=lambda ad,r,b0,b1,m,yer,rot=(0,0,0):(lambda o:(setattr(o,'location',yer),setattr(o,'rotation_euler',rot),o)[2])(torna(ad,[(.0001,b0),(r-.002,b0),(r,b0+.002),(r,b1-.002),(r-.002,b1),(.0001,b1)],m,1,40))
bey=mat('beyaz','#f7f5ef',.35,Coat_Weight=.4)[0];w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];IPZ=1.93
if CEK=='makine':
    duv=mat('duvar','#dfe9dc',.7)[0];nesne('d',[(-3,.42,-.1),(3,.42,-.1),(3,.42,3),(-3,.42,3)],[(0,1,2,3)],duv);kutu('zemin',(-3,3),(-4,1),(-.05,0),ahsap('par',(14,1.2,1)),.002)
    krm=mat('krom','#e4e4e2',.12,Metallic=1.)[0];syh=mat('syh','#17191c',.3)[0];led=mat('led','#3fd07f',.4,Emission_Color=lin('#3fd07f'),Emission_Strength=3.)[0]
    CZ=.45;gv=kutu('govde',(-.30,.30),(-.28,.34),(.02,.86),bey,.03,6)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=.178,depth=.42,location=(0,-.10,CZ),rotation=(math.pi/2,0,0));kes=bpy.context.object;kes.hide_render=True
    b=gv.modifiers.new('d','BOOLEAN');b.object=kes;b.operation='DIFFERENCE';b.solver='EXACT'
    kaz=torna('kazan',[(.172,.0),(.172,.30),(.165,.31),(.0001,.31)],krm,0,96);kaz.rotation_euler=(-math.pi/2,0,0);kaz.location=(0,-.27,CZ)
    for r0,r1,y0,m in((.168,.215,-.31,krm),(.150,.172,-.325,syh)):o=torna('halka',[(r0,0),(r0+.004,-.018),((r0+r1)/2,-.026),(r1-.004,-.018),(r1,0),(r1,.03),(r0,.03)],m,2,96);o.rotation_euler=(-math.pi/2,0,0);o.location=(0,y0+.02,CZ)
    cm,t,p=mat('cam','#ffffff',.03);gl=nd(t,'ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.03;tr=nd(t,'ShaderNodeBsdfTransparent');fr=nd(t,'ShaderNodeFresnel');fr.inputs[0].default_value=1.35;mx=nd(t,'ShaderNodeMixShader');ou=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];t.links.new(fr.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(gl.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],ou.inputs[0])
    o=torna('cam',[(.0001,-.045),(.07,-.040),(.12,-.025),(.152,.0)],cm,2,64);o.rotation_euler=(-math.pi/2,0,0);o.location=(0,-.31,CZ)
    kutu('panel',(-.285,.285),(-.288,-.27),(.735,.84),mat('pnl','#e9ece6',.3)[0],.006);sab('dg',.034,0,.03,krm,(.02,-.285,.787),(math.pi/2,0,0));kutu('ekr',(.11,.24),(-.292,-.285),(.762,.812),syh,.004);kutu('cekm',(-.265,-.09),(-.294,-.285),(.752,.822),bey,.006)
    for i in range(3):kutu('led',(.125+i*.035,.145+i*.035),(-.2945,-.291),(.782,.79),led,.001,1)
    kok=bpy.data.objects.new('don',None);S.collection.objects.link(kok);kok.location=(0,-.12,CZ)
    for i in range(3):
        a=2*math.pi*i/3;o=kutu('kanat',(-.012,.012),(-.02,.16),(.130,.170),krm,.01);o.rotation_euler=(0,a,0);o.parent=kok
    CM=[]
    for i,k in enumerate(('krem','yesil','sari','turuncu','mavi','pembe','lac')):
        def tp(u,v,i=i):
            a=2*math.pi*u;b=math.pi*v;q=Vector((math.sin(b)*math.cos(a),math.sin(b)*math.sin(a),math.cos(b)));r_=.066*(1+.6*noise.noise(q*1.7+Vector((i*7,0,0)))+.35*(1-abs(noise.noise(q*3.2+Vector((0,i*5,0))))*2.2));return tuple(q*r_)
        a,b=izgara(tp,44,26);o=nesne('buruk',a,b,KM[k],1);CM.append(o);HAR.append(o)
    def karele(f):   # camasirlar kazanla yukselip duser (24 karede dongu)
        kok.rotation_euler=(0,2*math.pi/3*(f%24)/24,0)
        for i,o in enumerate(CM):
            u=((f/24)+i/7)%1;R=.098
            if u<.62:a=math.radians(-60+215*(u/.62));x,z=-R*math.sin(a+math.radians(0)),-R*math.cos(a)
            else:
                q=(u-.62)/.38;a0=math.radians(155);x0,z0=-R*math.sin(a0),-R*math.cos(a0);a1=math.radians(-60);x1,z1=-R*math.sin(a1),-R*math.cos(a1);x=x0+(x1-x0)*q;z=z0+(z1-z0)*q*q
            o.location=(x,-.17+.05*(i%3)/2,CZ+z);o.rotation_euler=(i,2*math.pi*u,i*2)
    sepet((.50,-.30,0),.95);bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.55
    alan((-1.6,-1.8,2.0),(0,0,.4),1.5,1.5,60,(1,.96,.9));alan((1.6,-2.2,1.4),(0,0,.4),1.2,1.2,22,(1,.9,.8));alan((0,-.9,.75),(0,0,.42),.3,.3,2.2,(1,1,1)).visible_glossy=False
    yer,hed,lens,od,fs=(-.34,-1.55,.80),(.05,0,.47),50,1.35,3.5
else:
    # --- balkon: ahsap zemin, korkuluk, gok, uzak yesillik
    dk=ahsap('deck',(1.4,16,1))
    for i in range(-14,15):kutu('tahta',(i*.145-.069,i*.145+.069),(-3.5,1.15),(-.03,0),dk,.006,2)
    kork=mat('korkuluk','#fbfaf5',.4)[0];kutu('kust',(-2.4,2.4),(1.02,1.10),(.98,1.03),dk,.012);kutu('kalt',(-2.4,2.4),(1.04,1.08),(.10,.13),kork,.006)
    for i in range(-16,17):kutu('kcub',(i*.14-.010,i*.14+.010),(1.05,1.07),(.12,.99),kork,.004,2)
    gk,t,p=mat('gok','#ffffff',1.);p.inputs['Base Color'].default_value=(0,0,0,1);p.inputs['Specular IOR Level'].default_value=0;p.inputs['Emission Strength'].default_value=1.5;tc=nd(t,'ShaderNodeTexCoord');sx=nd(t,'ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],sx.inputs[0]);mr=nd(t,'ShaderNodeMapRange');mr.inputs['From Min'].default_value=-6;mr.inputs['From Max'].default_value=14;t.links.new(sx.outputs['Z'],mr.inputs[0]);r=rampa(t,(.0,'#dbeaf0'),(.45,'#b9dcf0'),(1.,'#6fb2e2'));t.links.new(mr.outputs[0],r.inputs[0])
    nz=nd(t,'ShaderNodeTexNoise',Scale=.16,Detail=6.,Roughness=.55);mp=nd(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,2.6);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],nz.inputs['Vector']);bl=rampa(t,(.50,'#000000'),(.66,'#ffffff'));t.links.new(nz.outputs[0],bl.inputs[0]);mc=nd(t,'ShaderNodeMix',data_type='RGBA');t.links.new(bl.outputs[0],mc.inputs[0]);t.links.new(r.outputs[0],mc.inputs[6]);mc.inputs[7].default_value=(1,1,1,1);t.links.new(mc.outputs[2],p.inputs['Emission Color']);nesne('gok',[(-60,24,-12),(60,24,-12),(60,24,26),(-60,24,26)],[(0,1,2,3)],gk).visible_shadow=False
    if CEK=='yanlis':
        _g=nesne('gok2',[(-60,0,-12),(60,0,-12),(60,0,26),(-60,0,26)],[(0,1,2,3)],gk);_g.visible_shadow=False;_g.location=(24,0,0);_g.rotation_euler=(0,0,math.radians(-80))
        for i in range(-22,8):kutu('kcub',(2.39,2.41),(i*.14-.01,i*.14+.01),(.12,.99),kork,.004,2)
        kutu('kust',(2.36,2.44),(-3.2,1.1),(.98,1.03),dk,.012);kutu('kalt',(2.38,2.42),(-3.2,1.1),(.10,.13),kork,.006)
    yp=mat('yap','#5f9150',.7,Subsurface_Weight=.0)[0]
    for i in range(30):   # uzak agaclar (bulanik)
        x=-11+i*1.35;a,b=izgara(lambda u,v:tuple(Vector((x,13+random.Random(i).uniform(-2,2),-1.6))+Vector((math.sin(math.pi*v)*math.cos(2*math.pi*u),math.sin(math.pi*v)*math.sin(2*math.pi*u),math.cos(math.pi*v)))*(1.6+.6*noise.noise(Vector((u*9 if 0<u<1 else 0,v*9,i))))),24,14);nesne('agac',a,b,yp,0)
    if CEK=='yanlis':
        for i in range(16):
            y=-14+i*1.6;a,b=izgara(lambda u,v:tuple(Vector((14+random.Random(i).uniform(-2,2),y,-1.6))+Vector((math.sin(math.pi*v)*math.cos(2*math.pi*u),math.sin(math.pi*v)*math.sin(2*math.pi*u),math.cos(math.pi*v)))*(1.7+.6*noise.noise(Vector((u*9 if 0<u<1 else 0,v*9,i))))),24,14);nesne('agac',a,b,yp,0)
    # saksi
    sk=mat('saksi','#c96a3c',.7)[0];yp2=mat('yp2','#3f7d3d',.5)[0]
    for sx_,sy_ in((-1.02,.78),(1.18,.72)):
        torna('saksi',[(.0001,0),(.10,0),(.135,.22),(.145,.22),(.145,.25),(.125,.25),(.12,.2),(.0001,.2)],sk,1,40).location=(sx_,sy_,0)
        for i in range(40):
            a=i*2.4;L_=random.uniform(.25,.5);e_=random.uniform(.2,1.);v=[];g_=[]
            for j in range(8):
                s_=j/7;R=e_*L_*s_**1.3*.8;zz=.2+L_*s_*(1.15-.5*e_*s_);gw=.032*math.sin(math.pi*min(1,s_*.93+.05))
                for e in(-1,0,1):v.append((sx_+R*math.cos(a)-e*gw*math.sin(a),sy_+R*math.sin(a)+e*gw*math.cos(a),zz+abs(e)*gw*.3))
            for j in range(7):g_+=[(j*3,j*3+1,j*3+4,j*3+3),(j*3+1,j*3+2,j*3+5,j*3+4)]
            nesne('yaprak',v,g_,yp2,1)
    # ip + asili camasirlar
    ipm=mat('ip','#ffffff',.6)[0]
    def ip(y,z):sab('ip',.0032,-2.6,2.6,ipm,(0,y,z),(0,math.pi/2,0))
    def as_(o,x,y,z,g):o.location=(x,y,z);mandal(x-g,y,z);mandal(x+g,y,z)
    IY=.30
    if CEK=='ip':
        ip(.30,1.93);ip(.62,1.86);L=[('t','krem'),('c','turuncu'),('c','turuncu'),('h','sari'),('t','yesil'),('p','lac'),('t','pembe')];x=-1.28
        for i,(k,r_) in enumerate(L):
            g={'t':.42,'c':.12,'h':.40,'p':.38}[k];o={'t':tisort,'h':havlu,'c':corap,'p':pant}[k](KM[r_],i*1.7);as_(o,x+g/2,.30,1.93,.02 if k=='c' else g*.36);x+=g+(.02 if k=='c' else .13 if k=='t' else .08)
        x=-1.5
        for i,(k,r_) in enumerate([('h','mavi'),('t','turuncu'),('h','krem'),('t','mavi'),('p','yesil'),('h','pembe')]):
            g={'t':.42,'h':.40,'p':.38}[k];as_({'t':tisort,'h':havlu,'p':pant}[k](KM[r_],i*2.3+9),x+g/2,.62,1.86,g*.36);x+=g+.16
        sepet((.0,-.35,0),1.);yer,hed,lens,od,fs=(-.45,-3.0,1.05),(-.02,.3,1.22),42,3.0,4.
        def karele(f):pass
    else:
        ip(IY,IPZ)
        if CEK!='topuk':
            for i,(k,r_,x) in enumerate([('h','sari',-1.02),('t','yesil',-.56-.05),('t','krem',.72),('h','mavi',1.24)]):as_((tisort if k=='t' else havlu)(KM[r_],i*2.1),x,IY,IPZ,.15)
        giy='giysi'
        i0=_y.index("    with bpy.data.libraries.load(KI+f'/{giy}.blend')");_b="    bas=rig.pose.bones['head']\n";i1=_y.index(_b)+len(_b);import textwrap
        SWM=None;_kod=textwrap.dedent(_y[i0:i1]).replace("CEK=='otur'","False")
        if CEK in('egil','yanlis'):_kod=_kod.replace("sw.modifiers.clear();","[sw.modifiers.remove(q) for q in list(sw.modifiers) if q.type!='ARMATURE'];")
        exec(_kod);HAR+=[vu,sw,ho]
        for q in vu.data.polygons:
            if q.material_index==1 and q.center.z<.2:q.material_index=0   # tayt yerine bol pantolon
        tayt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin('#33415f')
        paj=kumas('esofman','#33415f',.85);pj=vu.copy();pj.data=vu.data.copy();S.collection.objects.link(pj);bm=bmesh.new();bm.from_mesh(pj.data);HAR.append(pj)
        bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,.115),plane_no=(0,0,1),clear_inner=True);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,{'as':.90,'yanlis':1.02}.get(CEK,.94)),plane_no=(0,0,1),clear_outer=True);bmesh.ops.delete(bm,geom=[v for v in bm.verts if abs(v.co.x)>.27],context='VERTS')
        for _ in range(3):   # bol kesim: vucut hatti belli olmasin
            bm.normal_update()
            for v in bm.verts:v.co+=v.normal*(.0085+.0045*max(0,1-abs(v.co.z-.35)/.35))*(max(.12,min(1,1-(v.co.z-.79)/.07)) if CEK in('as','yanlis') else 1)
            for _q in range(5):bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
        if CEK=='yanlis':   # bel boslugu: ust kenari kubbe gibi kapat
            ke=[e for e in bm.edges if e.is_boundary and min(v.co.z for v in e.verts)>.7]
            for q in range(4):
                y_=bmesh.ops.extrude_edge_only(bm,edges=ke)['geom'];vv=[v for v in y_ if isinstance(v,bmesh.types.BMVert)];o_=sum((v.co for v in vv),Vector())/len(vv)
                for v in vv:v.co=o_+(v.co-o_)*(.9,.75,.5,.05)[q];v.co.z+=(.03,.02,.01,.0)[q]
                dl=bm.verts.layers.deform.active;ke=[e for e in y_ if isinstance(e,bmesh.types.BMEdge)]
        bm.to_mesh(pj.data);bm.free();pj.data.materials.clear();pj.data.materials.append(paj)
        for q in pj.data.polygons:q.material_index=0
        pj.modifiers.new('k','SOLIDIFY').thickness=.004
        ac=rig.animation_data.action if rig.animation_data else None;yum=lambda x:(lambda q:q*q*(3-2*q))(max(0.,min(1.,x)));RZ=Matrix.Rotation(math.pi,4,'Z')
        def yon(pb,R):
            b0=pb.matrix.to_translation();pb.matrix=Matrix.Translation(b0)@(R@pb.bone.matrix_local.to_quaternion()).to_matrix().to_4x4();bpy.context.view_layer.update()
        ayk0={L:rig.data.bones['toe1-1'+L].head_local.copy() for L in('.L','.R')}
        parm=[b.name for b in rig.data.bones if b.name.startswith('toe') and '-1.' in b.name]
        def ayaklar(kalk):   # kalk 0-1: topuk yukselir, parmaklar yerde kalir
            for L in('.L','.R'):yon(rig.pose.bones['foot'+L],Quaternion((1,0,0),math.radians(38*kalk)))
            for n_ in parm:yon(rig.pose.bones[n_],Quaternion((1,0,0),math.radians(4*kalk)))
            return sum((ayk0[L].z-rig.pose.bones['toe1-1'+L].matrix.to_translation().z) for L in('.L','.R'))/2,sum((ayk0[L].y-rig.pose.bones['toe1-1'+L].matrix.to_translation().y) for L in('.L','.R'))/2
        if CEK in('as','topuk'):
            tut=None
            if CEK=='as':
                tut=tisort(KM['turuncu'],4.,.44,.52);tz=np.array([v.co[:] for v in tut.data.vertices]);HAR.append(tut);sepet((-.62,-.12,0),.9)
            asili=[None];POZ={}
            for f in sorted({*KL,47}):   # hareketi oku, sonra animasyonu kaldir (yoksa cizimde ayak pozunu ezer)
                S.frame_set(min(f,107)+35);bpy.context.view_layer.update();POZ[f]=[q.matrix_basis.copy() for q in rig.pose.bones]
            rig.animation_data_clear()
            def karele(f):   # as: 0-47 yuksel+uzan+as, 60-107 yana esneme (parmak ucunda degil)
                for q,m_ in zip(rig.pose.bones,POZ[f]):q.rotation_mode='QUATERNION';q.matrix_basis=m_
                bpy.context.view_layer.update()
                me.vertices.foreach_set('co',KUM[min(f,len(KUM)-1)]);me.update()
                k=yum(f/30) if CEK=='topuk' else yum((f-6)/30)*(1 if f<=47 else 1-yum((f-47)/13))
                dz,dy=ayaklar(k);kok.matrix_world=Matrix.Translation((0,0,0))@RZ@Matrix.Translation((0,dy,dz));bpy.context.view_layer.update();ho.matrix_world=kok.matrix_world@bas.matrix@bas.bone.matrix_local.inverted()
                if tut and f>47:   # asildiktan sonra ipte kalir
                    if asili[0] is None:g=f;asili[0]=1;karele(47);karele(g)
                elif tut:
                    a,b=[kok.matrix_world@rig.pose.bones['finger3-1'+L].matrix.to_translation() for L in('.R','.L')]
                    if a.x>b.x:a,b=b,a
                    o_=(a+b)/2;dx=b-a;gen=max(.2,dx.length);u=tz[:,0:1]/.36   # ust kenar iki elin arasinda
                    cek_=min(1,.36/gen) ;P=np.array(o_[:])[None]+u*np.array(dx[:])[None]*cek_;P[:,2]+=tz[:,2]-.035*(1-np.clip(np.abs(u[:,0])*2,0,1)**2)*(gen<.36);P[:,1]+=tz[:,1]+.05
                    tut.data.vertices.foreach_set('co',P.reshape(-1).astype('f'));tut.data.update()
            if CEK=='as':yer,hed,lens,od,fs=(.95,-3.15,1.28),(.02,.1,1.17),46,3.2,3.2
            else:yer,hed,lens,od,fs=(-1.02,-.62,.17),(.02,.06,.135),50,1.12,3.0;sepet((.95,.50,0),.85)
        else:
            rig.animation_data_clear();sep=sepet((.0,.52,0),1.);ay0={L:rig.data.bones['foot'+L].head_local.copy() for L in('.L','.R')}
            for q in rig.pose.bones:q.rotation_mode='QUATERNION'
            def kol_(s,L,k):
                r0=(rig.pose.bones['upperarm02'+L].bone.tail_local-rig.pose.bones['upperarm01'+L].bone.head_local).normalized();h=Vector((s*.30,-.10-(.62 if CEK=='egil' else .10)*k,-1)).normalized();R=r0.rotation_difference(h)
                for n_ in('upperarm01','upperarm02'):yon(rig.pose.bones[n_+L],R)
                q0=(rig.pose.bones['lowerarm02'+L].bone.tail_local-rig.pose.bones['lowerarm01'+L].bone.head_local).normalized();h2=Vector((s*(.18-.22*k),-.25-(.85 if CEK=='egil' else -.05)*k,-1)).normalized();R2=q0.rotation_difference(h2)
                for n_ in('lowerarm01','lowerarm02'):yon(rig.pose.bones[n_+L],R2)
            def karele(f):   # dizler bukulur, sirt duz, kollar sepete
                k=yum(f/36)
                for q in rig.pose.bones:q.matrix_basis=Matrix()
                bpy.context.view_layer.update();eg=Quaternion((1,0,0),math.radians((38 if CEK=='egil' else 66)*k))   # govde one
                yon(rig.pose.bones['root'],eg) if 'root' in rig.pose.bones else None
                for s,L in((1,'.L'),(-1,'.R')):
                    dis=Quaternion((0,0,1),math.radians(s*(10 if CEK=='egil' else 0)*k))
                    for n_ in('upperleg01','upperleg02'):yon(rig.pose.bones[n_+L],dis@Quaternion((1,0,0),math.radians((-84 if CEK=='egil' else 4)*k)))
                    for n_ in('lowerleg01','lowerleg02'):yon(rig.pose.bones[n_+L],dis@Quaternion((1,0,0),math.radians((33 if CEK=='egil' else 5)*k)))
                    yon(rig.pose.bones['foot'+L],dis)
                    kol_(s,L,k)
                if CEK=='yanlis':yon(rig.pose.bones['spine03'],Quaternion((1,0,0),math.radians(82*k)));yon(rig.pose.bones['spine01'],Quaternion((1,0,0),math.radians(96*k)));[kol_(s,L,k) for s,L in((1,'.L'),(-1,'.R'))]
                d_=sum(((ay0[L]-rig.pose.bones['foot'+L].matrix.to_translation()) for L in('.L','.R')),Vector())/2;kok.matrix_world=RZ@Matrix.Translation((0,d_.y,d_.z));bpy.context.view_layer.update();ho.matrix_world=kok.matrix_world@bas.matrix@bas.bone.matrix_local.inverted()
            yer,hed,lens,od,fs=((-2.55,-2.0,1.05),(.02,.22,.86),46,3.3,3.5) if CEK=='egil' else ((-3.1,-.80,1.0),(.02,.24,.86),46,3.2,3.5)
    gn=bpy.data.lights.new('gunes','SUN');gn.energy=4.2;gn.angle=.03;gn.color=(1,.93,.80);go=bpy.data.objects.new('gunes',gn);S.collection.objects.link(go);go.rotation_euler=Vector((.62,.55,-.80)).to_track_quat('-Z','Y').to_euler()
    bg.inputs[0].default_value=(.78,.89,1,1);bg.inputs[1].default_value=.75
c=bpy.data.cameras.new('k');cam=bpy.data.objects.new('k',c);S.collection.objects.link(cam);S.camera=cam;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.clip_start=.01;c.lens=lens;c.dof.focus_distance=od;c.dof.aperture_fstop=fs
cam.location=yer;cam.rotation_euler=(Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
_s=_y[_y.index("S.render.engine='CYCLES'"):].replace("o.name in('vucut','sweat','sac')","o in HAR").replace("t=m.node_tree;t.nodes.clear()","t=m.node_tree;t.nodes.clear()");exec(_s)
