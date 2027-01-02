"""ZIHIN bolumu (Zeynep Gokcen Duzova), 1. video: karakter yok, yalniz konuyla ilgili nesneler. Yardimcilar merdiven/hata/yatak/salon'dan. CEK:
 el (kaseye uzanan el; 0-5 yaklasir+durur, 6-14 kurabiyeyi kaldirir) | kase (ustten: el girip cikar, 0-9) | bos (kase bosalir 0-6) | kurabiye (0 butun, 1-2 isirik) | buyutec (0-12) |
 filiz (fincanda filiz buyur, 0-18) | dolap (gece buzdolabi acilir, 0-14) | duygu (tabakta 4 duygu topu, dongu 16)
KISI=<bl/kis> CEK=el python zihin.py <cikti> <genislik> <ornek> <kareler>"""
import os
_dm=os.path.dirname(os.path.abspath(__file__));_md=open(_dm+'/merdiven.py').read();exec(_md[:_md.index("if SAH=='asansor':")].split('"""',2)[2])
_ml=open(_dm+'/mola.py').read();exec(_ml[_ml.index("def karele(f):pass"):_ml.index("if SAH=='saat':")])
MOR=mat('mor','#8f7ad6',.35,Coat_Weight=.4)[0];LIL='#bdaef0';RN=random.Random(4)
def tasi(o,yer,rot=(0,0,0),p=None,ol=1.):o.location=yer;o.rotation_euler=rot;o.scale=(ol,)*3;o.parent=p or o.parent;return o
def oda(duv=LIL,masa=True,arka=1.5):
    nesne('dv',[(-9,arka,-3),(9,arka,-3),(9,arka,7),(-9,arka,7)],[(0,1,2,3)],mat('duv',duv,.9)[0])
    if masa:kutu('masa',(-3,3),(-2.6,.75),(-.12,0),ahsap('ms',(1.1,13.,13.)),.03)
def tabak(p=None,r=.62,m=None):
    o=torna('tb',[(.0001,.0),(r*.55,0),(r*.60,.015),(r*.98,.085),(r,.10),(r*.97,.105),(r*.62,.040),(r*.55,.03),(.0001,.03)],m or PL['krem'],2,96);o.parent=p;return o
KUR=mat('kur','#c98b4b',.75)[0];CIK=mat('cik','#4a2a1c',.45)[0]
def kurabiye(p=None,r=.17,sd=0,isirik=0):   # yuzu +z; isirik: ust kenardan kac lokma
    rn=random.Random(sd);k=bos('kb',(0,0,0),p);h=r*.17
    o=torna('kr',[(.0001,-h),(r*.86,-h),(r*.98,-h*.4),(r,h*.1),(r*.92,h*.75),(r*.80,h*.98),(r*.66,h*1.10),(r*.52,h*1.18),(r*.38,h*1.24),(r*.25,h*1.27),(r*.12,h*1.29),(.0001,h*1.3)],KUR,2,72);o.parent=k
    t=bpy.data.textures.new('kt','CLOUDS');t.noise_scale=.06;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=r*.10;d.texture_coords='GLOBAL' if 0 else 'LOCAL'
    KES=[(r*.80,r*.62,r*.34),(r*.42,r*.90,r*.32),(r*1.02,r*.20,r*.30)][:3*min(1,isirik)]+([(-r*.02,r*.86,r*.36),(r*.45,r*.38,r*.36),(r*.86,-.12*r,r*.33)] if isirik>1 else [])
    for x,y,q in KES:
        c=torna('ks',[(.0001,-.3),(q,-.3),(q,.3),(.0001,.3)],KUR,0,28);c.parent=k;c.location=(x,y,0);c.hide_render=True;c.hide_viewport=False;c.display_type='WIRE';b=o.modifiers.new('b','BOOLEAN');b.operation='DIFFERENCE';b.object=c;b.solver='EXACT'
    for i in range(11):
        a=rn.uniform(0,6.28);u=r*.82*math.sqrt(rn.random())*(i>0);x,y=u*math.cos(a),u*math.sin(a)
        if any((x-X)**2+(y-Y)**2<(q+.012)**2 for X,Y,q in KES):continue
        e=kure('ck',r*rn.uniform(.075,.12),CIK,(x,y,h*(1.25-.5*(u/r)**2)),(1,1,.75),2);e.parent=k
    return k
def el(p=None,mans='#8f7ad6'):   # cimdik tutan karikatur el; kol +x yonunden gelir; parmak ucu arasi (-.232,-.045,-.15)
    k=bos('el',(0,0,0),p);bm=bmesh.new()
    def kap(a,b,r0,r1,n=9):
        a,b=Vector(a),Vector(b)
        for i in range(n+1):
            q=i/n;m=bmesh.ops.create_icosphere(bm,subdivisions=2,radius=r0+(r1-r0)*q)['verts'];[setattr(v,'co',v.co+a.lerp(b,q)) for v in m]
    def yol(P,R):
        for a,b,r0,r1 in zip(P,P[1:],R,R[1:]):kap(a,b,r0,r1)
    for y,u in((-.084,0),(-.030,-.018),(.026,-.012),(.076,.014)):yol([(-.02,y,.02),(-.13,y,.045),(-.225+u,y*.82,.012),(-.268+u,y*.70,-.065),(-.268+u*.8,y*.62,-.135)],[.052,.043,.037,.034,.030])
    yol([(.06,-.05,-.03),(-.03,-.10,-.075),(-.12,-.095,-.12),(-.185,-.065,-.155)],[.060,.047,.039,.032])
    yol([(.22,0,.0),(.10,0,.0),(.03,-.02,-.005),(-.04,.0,.01)],[.062,.070,.082,.072]);yol([(.08,.045,.0),(-.03,.05,.015)],[.066,.058])
    me_=bpy.data.meshes.new('el');bm.to_mesh(me_);bm.free();me_.materials.append(mat('ten','#dca585',.55,Subsurface_Weight=.12)[0]);o=bpy.data.objects.new('el',me_);S.collection.objects.link(o);o.parent=k
    q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.0075;q.use_smooth_shade=True;q=o.modifiers.new('s','SMOOTH');q.factor=.6;q.iterations=9
    kz=kumas('kzk',mans,.85);o=torna('kol',[(.0001,.17),(.085,.17),(.100,.18),(.104,.26),(.098,.285),(.108,.30),(.135,.8),(.155,2.6),(.0001,2.6)],kz,2,56);o.parent=k;o.rotation_euler=(0,math.pi/2,0)
    return k
def kase(p=None,m=None):
    o=torna('ks',[(.0001,0),(.20,0),(.22,.02),(.36,.16),(.43,.33),(.445,.345),(.43,.355),(.41,.33),(.34,.17),(.20,.045),(.0001,.04)],m or PL['mavi'],2,96);o.parent=p;return o
KY=[((-.02,-.02,.33),(76,12,6)),((.13,.06,.32),(68,-22,30)),((-.19,.09,.29),(70,20,-35)),((.10,-.17,.27),(58,-10,10)),((-.15,-.14,.27),(60,16,-14)),((.02,.20,.29),(80,4,70)),((.17,-.05,.30),(56,-24,24))]
def dolu(p,tutulan=True):
    L=[]
    for i,(y,r) in enumerate(KY):
        k=kurabiye(p,.165,i);k.location=y;k.rotation_euler=[math.radians(q) for q in r];L.append(k)
    return L
def aksam():gunes((.55,.62,-.55),2.0);alan((-1.8,-2.2,2.3),(0,0,.3),1.6,1.6,62,(1,.93,.86));alan((2.2,-.6,1.8),(0,0,.4),.9,.9,26,(.82,.74,1))
def kupa(yer,m,ol=1.):
    k=bos('kpa',yer);k.scale=(ol,)*3
    o=torna('kp',[(.0001,0),(.13,0),(.15,.02),(.158,.32),(.148,.335),(.138,.32),(.132,.05),(.0001,.045)],m,2,72);o.parent=k;o=torna('kl',[(.066,-.02),(.088,0),(.066,.02),(.046,0),(.066,-.02)],m,2,56);o.parent=k;o.location=(.185,0,.175);o.rotation_euler=(math.pi/2,0,0);return k
if SAH in('el','kase'):
    oda();kase();L=dolu(None);E=el();E.rotation_euler=(0,0,0)
    if SAH=='el':
        L[0].hide_render=True;[setattr(c,'hide_render',True) for c in L[0].children];kb_=kurabiye(E,.165,0);kb_.location=(-.228,-.045,-.235);kb_.rotation_euler=(math.radians(90),0,math.radians(82));kb_.rotation_euler=(0,math.radians(-88),0)
        kupa((-.95,.25,0),PL['pembe'],1.1);kutu('ktp',(.62,1.25),(.22,.62),(0,.07),PL['yesil'],.01);kutu('ktp',(.66,1.22),(.25,.60),(.07,.13),PL['krem'],.01)
        D0=Vector((.232,.0,.57))
        def karele(f):
            if f<=5:a=yum(f/5);E.location=D0+Vector((.30*(1-a),0,.26*(1-a)));E.rotation_euler=(0,math.radians(-22+4*(1-a)),math.radians(6))
            else:a=yum((f-5)/9);E.location=D0+Vector((-.02*a,-.12*a,.40*a));E.rotation_euler=(0,math.radians(-22-10*a),math.radians(6-10*a))
            v=f>=0
            for c in kb_.children:c.hide_render=(c.name.startswith('ks') and c.display_type=='WIRE') or f<0
        aksam();yer,hed,lens,od,fs=(-.25,-3.6,1.25),(.10,0,.58),64,3.6,5.
    else:
        tk=mat('ekr','#bfe3ff',.3,Emission_Color=lin('#a9d4ff'),Emission_Strength=1.6)[0];kutu('tl',(-1.02,-.60),(-.62,.20),(0,.035),mat('tlk','#23282e',.3)[0],.03,5);kutu('te',(-.99,-.63),(-.58,.16),(.035,.038),tk,.001,1);[kutu('tv',(-.95,-.67),(-.50+.21*i,-.35+.21*i),(.038,.040),PL[('mavi','sari','pembe')[i]],.001,1) for i in range(3)]
        def karele(f):a=yum(f/9);E.location=Vector((.27,0,.55))+Vector((.62*(1-a),-.30*(1-a),.32*(1-a)));E.rotation_euler=(0,math.radians(-24+14*(1-a)),math.radians(-24))
        aksam();yer,hed,lens,od,fs=(-.15,-2.2,3.1),(.03,-.02,.15),62,3.6,6.
elif SAH=='bos':
    oda();kase();L=dolu(None);rn=random.Random(2)
    for i in range(26):a=rn.uniform(0,6.28);u=rn.uniform(.0,.19) if i<14 else rn.uniform(.5,.85);kure('kr',rn.uniform(.007,.016),KUR,(u*math.cos(a),u*math.sin(a)*(.6 if i>=14 else 1)-(.2 if i>=14 else 0),.05 if i<14 else .008),(1,1,.7),1)
    SR=[5,0,1,2,3,6,4]
    def karele(f):
        for i,q in enumerate(SR):
            for c in L[q].children:
                if c.display_type!='WIRE':c.hide_render=i<f
    aksam();yer,hed,lens,od,fs=(0,-2.7,2.3),(0,-.02,.17),62,3.5,5.
elif SAH=='kurabiye':
    oda();TB=bos('t',(0,0,0));tabak(TB,.55);K3=[]
    for i in range(3):
        k=kurabiye(None,.36,7,i);k.location=(0,-.05,.40);k.rotation_euler=(math.radians(72),0,math.radians(8));K3.append(k)
    ds=torna('ds',[(.0001,0),(.10,0),(.08,.05),(.0001,.06)],PL['krem'],1,32);ds.location=(0,.0,.03);rn=random.Random(5);kr=[kure('kr',rn.uniform(.008,.018),KUR,(rn.uniform(-.1,.42),rn.uniform(-.36,-.12),.055),(1,1,.7),1) for _ in range(14)]
    kupa((-.85,.35,0),MOR,1.2)
    def karele(f):
        for i,k in enumerate(K3):
            for c in k.children:c.hide_render=c.display_type=='WIRE' or i!=f
        for i,o in enumerate(kr):o.hide_render=i>=7*f
    aksam();yer,hed,lens,od,fs=(0,-3.2,.95),(0,0,.36),52,3.2,5.
elif SAH=='buyutec':
    oda();tabak(None,.66);k=kurabiye(None,.34,7);k.location=(.02,.0,.10);B=bos('by',(0,0,0));cam=bpy.data.materials.new('mrc');cam.use_nodes=True;n=cam.node_tree;n.nodes.clear();o_=n.nodes.new('ShaderNodeOutputMaterial');g=n.nodes.new('ShaderNodeBsdfGlass');g.inputs['IOR'].default_value=1.38;g.inputs['Roughness'].default_value=0;g.inputs['Color'].default_value=(.97,.98,1,1);n.links.new(g.outputs[0],o_.inputs[0])
    R_=.36;m=kure('mr',R_,cam,(0,0,0),(1,1,.26),5);m.parent=B;m.visible_shadow=False
    o=torna('hlk',[(R_-.01,-.035),(R_+.045,-.035),(R_+.055,0),(R_+.045,.035),(R_-.01,.035),(R_-.01,-.035)],MOR,2,96);o.parent=B
    o=torna('sap',[(.0001,0),(.030,0),(.030,.10),(.048,.12),(.056,.52),(.045,.56),(.0001,.57)],PL['turuncu'],2,40);o.parent=B;a=math.radians(-40);o.location=((R_+.04)*math.cos(a),(R_+.04)*math.sin(a),0);o.rotation_euler=(0,math.pi/2,a)
    def karele(f):a=yum(f/12);B.location=(.95*(1-a)+.02,-.55*(1-a)-.16,.52+.10*(1-a));B.rotation_euler=(math.radians(20),0,math.radians(18*(1-a)))
    aksam();yer,hed,lens,od,fs=(0,-1.9,2.6),(.03,-.06,.16),50,3.0,8.
elif SAH=='filiz':
    oda();tabak(None,.60);k=kupa((0,0,.04),MOR,1.75);tp=mat('tpr','#5a3b28',.95)[0];o=torna('tp',[(.0001,.02),(.12,.0),(.134,-.02)],tp,1,48);o.parent=k;o.location=(0,0,.285);[setattr(kure('t',RN.uniform(.012,.022),tp,(RN.uniform(-.09,.09),RN.uniform(-.09,.09),.30),(1,1,.7),1),'parent',k) for _ in range(22)]
    ys_=mat('ypr','#69b35a',.45,Coat_Weight=.2)[0];FL=bos('fl',(0,0,.55));DAL=[]
    def ypr(p,L,W):
        n=14;v=[];
        for i in range(n+1):
            q=i/n;w=W*math.sin(math.pi*q**.8)**.9;z=.10*L*math.sin(math.pi*q)-.12*L*q*q
            v+=[(L*q,-w,z+.25*w),(L*q,0,z),(L*q,w,z+.25*w)]
        o=nesne('yp',v,[(3*i+j,3*i+j+1,3*i+j+4,3*i+j+3) for i in range(n) for j in range(2)],ys_);o.parent=p;m=o.modifiers.new('s','SOLIDIFY');m.thickness=.012;m=o.modifiers.new('u','SUBSURF');m.levels=m.render_levels=2;[setattr(q,'use_smooth',True) for q in o.data.polygons];return o
    SP=torna('sap',[(.0001,0),(.020,0),(.013,.95),(.0001,.96)],ys_,1,24);SP.parent=FL
    for z,a,L,t0 in((.40,200,.34,.25),(.52,-15,.38,.38),(.68,165,.30,.52),(.80,20,.30,.62),(.95,120,.22,.74),(.95,-60,.22,.76)):k=bos('d',(0,0,z),FL);k.rotation_euler=(0,math.radians(-28),math.radians(a));ypr(k,L,L*.40);DAL.append((k,z,t0))
    for x in(-.86,.86):   # catal ve bicak
        o=kutu('sp',(x-.022,x+.022),(-.62,-.05),(.0,.02),cer,.008,3)
        if x<0:kutu('ct',(x-.065,x+.065),(-.06,.05),(0,.02),cer,.02,4);[kutu('ds',(x-.062+.041*i,x-.040+.041*i),(.04,.30),(0,.02),cer,.006,2) for i in range(4)]
        else:kutu('bc',(x-.045,x+.045),(-.06,.34),(0,.016),cer,.03,4)
    def karele(f):
        a=yum(f/18)*.92+.08;SP.scale=(.6+.4*a,.6+.4*a,a);FL.rotation_euler=(0,math.radians(3*math.sin(a*5)),0)
        for k,z,t0 in DAL:s=yum((a-t0+.12)/.30);k.location=(0,0,z*a);k.scale=(max(.001,s),)*3
    aksam();yer,hed,lens,od,fs=(0,-3.9,1.55),(0,0,.66),50,3.9,4.5
elif SAH=='dolap':
    lc=mat('lc','#2b2f57',.9)[0];nesne('dv',[(-9,.42,-3),(9,.42,-3),(9,.42,7),(-9,.42,7)],[(0,1,2,3)],lc);nesne('yr',[(-9,-9,0),(9,-9,0),(9,.42,0),(-9,.42,0)],[(0,1,2,3)],ahsap('par',(1.,1.,10)));ic_=mat('ic','#fffaf0',.5)[0];kp=mat('kp','#b9aee6',.3,Coat_Weight=.5)[0];W,H=.46,1.86
    for q in(((-W,-W+.05),(-.34,.36),(.08,H)),((W-.05,W),(-.34,.36),(.08,H)),((-W,W),(-.34,.36),(H-.05,H)),((-W,W),(-.34,.36),(.06,.12))):kutu('gv',*q,kp,.02)
    kutu('ar',(-W+.03,W-.03),(.30,.36),(.1,H-.03),ic_,.005);isk=mat('isk','#ffffff',.5,Emission_Color=lin('#ffe9bd'),Emission_Strength=9)[0];kutu('lm',(-.25,.25),(.0,.10),(H-.075,H-.055),isk,.004);rf=mat('rf','#d8ecf5',.15)[0]
    for z in(.50,.88,1.28):kutu('rf',(-W+.05,W-.05),(-.26,.30),(z,z+.018),rf,.004)
    # raflar: pasta dilimi, sise, kavanoz, elma, kase
    ps=nesne('pst',[(0,-.20,0),(-.17,.12,0),(.17,.12,0),(0,-.20,.15),(-.17,.12,.15),(.17,.12,.15)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],mat('kek','#f2c98a',.7)[0]);ps.location=(-.12,-.04,.925);ps.rotation_euler=(0,0,.5)
    for z_ in(.045,.10):o=nesne('krm',[(0,-.205,z_),(-.174,.123,z_),(.174,.123,z_),(0,-.205,z_+.022),(-.174,.123,z_+.022),(.174,.123,z_+.022)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],PL['pembe']);o.parent=ps
    o=nesne('ust',[(0,-.21,.15),(-.178,.126,.15),(.178,.126,.15),(0,-.21,.185),(-.178,.126,.185),(.178,.126,.185)],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],mat('ck','#6b3c28',.35,Coat_Weight=.5)[0]);o.parent=ps;kure('kz',.045,mat('krz','#d8392c',.25,Coat_Weight=.6)[0],(.0,.02,.22)).parent=ps;o=torna('tb',[(.0001,0),(.20,0),(.22,.02),(.0001,.02)],PL['krem'],1,56);o.location=(-.12,-.02,.90)
    for x,m_,h in((.20,PL['yesil'],.27),(.31,PL['turuncu'],.22)):torna('ss',[(.0001,0),(.05,0),(.055,.02),(.055,h*.6),(.022,h*.8),(.022,h),(.0001,h)],m_,1,40).location=(x,.05,.90)
    for x,m_ in((-.28,PL['sari']),(-.10,PL['pembe']),(.10,MOR)):torna('kv',[(.0001,0),(.07,0),(.075,.02),(.075,.15),(.06,.17),(.065,.175),(.065,.20),(.0001,.20)],m_,1,40).location=(x,.04,1.30)
    el_=mat('elm','#d8392c',.3,Coat_Weight=.5)[0];[kure('el',.062,q,(x,y,.58)) for x,y,q in((-.28,0,el_),(-.15,.06,PL['yesil']),(-.02,-.02,el_),(.12,.05,PL['turuncu']),(.26,0,PL['turuncu']))];kutu('sbz',(-W+.07,W-.07),(-.22,.26),(.14,.40),mat('sb','#cfe8f2',.2)[0],.03)
    KP=bos('kpk',(W,-.35,0));o=kutu('kp',(-2*W,0),(-.075,-.005),(.07,H),kp,.03,5);o.parent=KP;o=kutu('ki',(-2*W+.04,-.04),(-.006,.02),(.12,H-.05),ic_,.02);o.parent=KP;o=kutu('kl',(-2*W+.06,-2*W+.10),(-.13,-.10),(.80,1.25),cer,.015);o.parent=KP;[setattr(kutu('kb',(-2*W+.06,-2*W+.10),(-.11,-.07),(z,z+.04),cer,.008),'parent',KP) for z in(.82,1.19)]
    for z in(.5,.95):o=kutu('kr',(-2*W+.10,-.10),(.02,.14),(z,z+.09),rf,.01);o.parent=KP
    kutu('dl',(-1.65,-W-.10),(-.28,.42),(0,.84),mat('dl','#4a4d86',.5)[0],.02);kutu('tz',(-1.68,-W-.08),(-.32,.42),(.84,.89),PL['krem'],.01);kutu('dl',(W+.10,1.65),(-.28,.42),(0,.84),bpy.data.materials['dl'],.02);kutu('tz',(W+.08,1.68),(-.32,.42),(.84,.89),PL['krem'],.01)
    ln=bpy.data.lights.new('dl','AREA');ln.energy=0;ln.color=(1,.86,.62);ln.size=.8;ln.shape='RECTANGLE';ln.size_y=1.6;lo=bpy.data.objects.new('dl',ln);S.collection.objects.link(lo);lo.location=(0,-.30,1.0);lo.rotation_euler=Vector((0,-1,-.25)).to_track_quat('-Z','Y').to_euler();lo.visible_camera=False
    lp=bpy.data.lights.new('ip','POINT');lp.color=(1,.90,.72);lp.shadow_soft_size=.15;li=bpy.data.objects.new('ip',lp);S.collection.objects.link(li);li.location=(0,-.12,H-.16)
    def karele(f):a=yum(f/14);KP.rotation_euler=(0,0,math.radians(118*a));ln.energy=42*a;lp.energy=16*min(1,a*3)
    gn=bpy.data.lights.new('ay','SUN');gn.energy=.55;gn.angle=.05;gn.color=(.55,.66,1);go=bpy.data.objects.new('ay',gn);S.collection.objects.link(go);go.rotation_euler=Vector((.5,.7,-.6)).to_track_quat('-Z','Y').to_euler();bg.inputs[0].default_value=(.20,.24,.55,1);bg.inputs[1].default_value=.45
    yer,hed,lens,od,fs=(-.55,-4.6,1.45),(.06,0,.98),50,4.5,4.
elif SAH=='duygu':
    oda();tabak(None,.95,PL['krem']);koy=mat('koy','#2c2440',.4)[0];BL=[]
    def egri(P,r,p):
        cu=bpy.data.curves.new('e','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;cu.use_fill_caps=True;s=cu.splines.new('POLY');s.points.add(len(P)-1);[setattr(a,'co',(*q,1)) for a,q in zip(s.points,P)];cu.materials.append(koy);o=bpy.data.objects.new('e',cu);S.collection.objects.link(o);o.parent=p;return o
    def yz(x,z,R):return (x,-math.sqrt(max(0,R*R-x*x-z*z))*1.005,z)
    R=.26
    for i,(ad,renk,x,y) in enumerate((('mutlu','#f7cf5c',-.36,.34),('uzgun','#7fb4e0',.40,.32),('kizgin','#f0745a',-.42,-.34),('yorgun','#a48ee6',.34,-.38))):
        k=bos(ad,(x,y,0));k.rotation_euler=(0,0,x*.5);kure('g',R,mat('d'+ad,renk,.35,Coat_Weight=.4)[0],(0,0,0),(1,1,1),5).parent=k;C=lambda x0,x1,f,n=14:[yz(x0+(x1-x0)*q/n,f((q/n)*2-1),R) for q in range(n+1)]
        egri(C(-.075,.075,{'mutlu':lambda u:-.075+.055*u*u-.02,'uzgun':lambda u:-.055-.045*u*u,'kizgin':lambda u:-.065-.035*u*u,'yorgun':lambda u:-.075+.010*u}[ad]),.011,k)
        for e in(-1,1):
            if ad=='yorgun':egri(C(e*.088-.035,e*.088+.035,lambda u:.030+.018*u*u-.01),.010,k)
            else:kure('gz',.027,koy,yz(e*.088,.045,R),(1,.5,1.25),3).parent=k
            if ad=='kizgin':egri(C(e*.088-.045,e*.088+.045,lambda u:.098+e*.024*u),.012,k)
            if ad=='uzgun':egri(C(e*.088-.04,e*.088+.04,lambda u:.112-e*.018*u),.010,k)
        if ad=='uzgun':kure('ds',.024,mat('gzy','#e2f4ff',.1,Coat_Weight=1)[0],yz(.105,-.02,R),(1,.6,1.5),3).parent=k
        BL.append((k,i))
    def karele(f):
        for k,i in BL:u=((f/16)+i*.25)%1;h=max(0,math.sin(2*math.pi*u));s=1-.10*max(0,-math.sin(2*math.pi*u))**2;k.location.z=.045+R*s+.17*h;k.scale=(1/math.sqrt(s),1/math.sqrt(s),s)
    for x in(-1.25,1.25):kutu('sp',(x-.03,x+.03),(-.75,.2),(0,.025),cer,.01,3)
    aksam();yer,hed,lens,od,fs=(0,-3.6,2.9),(0,-.02,.22),50,4.4,5.
exec(_h[_h.index("c=bpy.data.cameras.new('k')"):_h.index("if SAH=='takvim':\n    from bpy")])
exec(_h[_h.index("exec(_y[_y.index(\"S.render.engine"):])
