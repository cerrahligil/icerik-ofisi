"""11. gun: bir durak once in / uzaga park et (kendi arac modellerimiz, marka-logo yok). merdiven.py/hata.py/mola.py yardimcilari. Kurguda aynalanir. CEK:
 durak (otobus duraktan ayrilir, karakter kalir; 0-23) | araba, otobus (yandan giden arac, dongu 12) | otopark (kus bakisi: araba uzaktaki bos yere girer 0-20; yol noktalari yol.json) | gece (isikli, kalabalik yol, dongu 24)
KISI=<bl/kis> CEK=durak python durak.py <cikti> <genislik> <ornek> <kareler>"""
import os
_dm=os.path.dirname(os.path.abspath(__file__));_md=open(_dm+'/merdiven.py').read();exec(_md[:_md.index("if SAH=='asansor':")].split('"""',2)[2])
_ml=open(_dm+'/mola.py').read();exec(_ml[_ml.index("def karele(f):pass"):_ml.index("if SAH=='saat':")])
CAMM=None
def tekerlek(p,x,y,r,g=.09):
    k=bos('tk',(x,y,r),p);ls=bpy.data.materials.get('lastik') or mat('lastik','#23282e',.7)[0];jn=bpy.data.materials.get('jant') or mat('jant','#e8e6df',.35)[0]
    o=torna('ls',[(.0001,-g),(r*.86,-g),(r,-g*.6),(r,g*.6),(r*.86,g),(.0001,g)],ls,1,48);o.parent=k;o.rotation_euler=(0,math.pi/2,0);o=torna('jn',[(.0001,-g*1.08),(r*.56,-g*1.08),(r*.60,-g*.9),(r*.60,g*.9),(r*.56,g*1.08),(.0001,g*1.08)],jn,1,40);o.parent=k;o.rotation_euler=(0,math.pi/2,0)
    for i in range(5):a=i*2*math.pi/5;o=kutu('sp',(-g*1.14,g*1.14),(-.018*r/.2,.018*r/.2),(r*.12,r*.50),ls,.002,1);o.parent=k;o.rotation_euler=(a,0,0)
    return k
def camm():
    global CAMM
    if not CAMM:CAMM=mat('camm','#3f5c6b',.08,Coat_Weight=.6)[0]
    return CAMM
def otobus(renk='turuncu',serit='krem'):   # on +y; uzunluk 4.2
    k=bos('oto');P=PL[renk];c=camm();T=[]
    def s(o):o.parent=k;return o
    s(kutu('g',(-.66,.66),(-2.1,2.1),(.26,2.02),P,.16,8));s(kutu('sr',(-.668,.668),(-2.0,2.0),(.86,.98),PL[serit],.01,2));s(kutu('tv',(-.45,.45),(-1.5,.9),(2.0,2.12),PL[serit],.05,4))
    for e in(-1,1):
        for i in range(4):s(kutu('cm',(e*.655-.02,e*.655+.02),(-1.85+.78*i,-1.17+.78*i),(1.10,1.74),c,.03,4))
        s(kutu('kp',(e*.655-.022,e*.655+.022),(1.28,1.90),(.36,1.74),c,.03,4));s(kutu('kc',(e*.68-.006,e*.68+.006),(1.585,1.60),(.38,1.72),PL[serit],.002,1))
    s(kutu('on',(-.55,.55),(2.08,2.115),(1.02,1.76),c,.03,4));s(kutu('ar',(-.5,.5),(-2.115,-2.08),(1.16,1.72),c,.03,4));fr=bpy.data.materials.get('far') or mat('far','#fff1c4',.3,Emission_Color=lin('#ffe39a'),Emission_Strength=1.5)[0]
    for e in(-1,1):s(kutu('fr',(e*.46-.09,e*.46+.09),(2.08,2.12),(.55,.68),fr,.02,4));s(kutu('st',(e*.5-.07,e*.5+.07),(-2.12,-2.08),(.55,.75),mat('stp','#d8392c',.4)[0] if e<0 else bpy.data.materials['stp'],.02,4))
    s(kutu('tp',(-.64,.64),(-2.14,2.14),(.24,.36),mat('tmp','#38424c',.6)[0],.04,3))
    for x in(-.60,.60):
        for y in(-1.30,1.02):T.append(tekerlek(k,x,y,.30,.10))
    return k,T
def araba(renk='mavi'):   # on +y; uzunluk 2.3
    k=bos('ara');P=PL[renk] if renk in PL else renk;c=camm();T=[]
    def s(o):o.parent=k;return o
    s(kutu('g',(-.50,.50),(-1.15,1.15),(.18,.62),P,.13,8));s(kutu('kb',(-.43,.43),(-.86,.46),(.50,1.04),P,.17,8))
    for e in(-1,1):s(kutu('cm',(e*.425-.012,e*.425+.012),(-.66,-.23),(.66,.92),c,.035,4));s(kutu('cm',(e*.425-.012,e*.425+.012),(-.17,.28),(.66,.92),c,.035,4));s(kutu('kl',(e*.50-.012,e*.50+.012),(-.12,.0),(.50,.525),PL['krem'],.005,2))
    s(kutu('on',(-.33,.33),(.42,.47),(.68,.93),c,.03,4));s(kutu('ar',(-.31,.31),(-.875,-.82),(.70,.93),c,.03,4));fr=bpy.data.materials.get('far') or mat('far','#fff1c4',.3,Emission_Color=lin('#ffe39a'),Emission_Strength=1.5)[0];st=bpy.data.materials.get('stp') or mat('stp','#d8392c',.4)[0]
    for e in(-1,1):s(kure('fr',.075,fr,(e*.33,1.12,.46),(1.1,.5,1)));s(kutu('st',(e*.37-.06,e*.37+.06),(-1.165,-1.13),(.42,.52),st,.015,3))
    s(kutu('tp',(-.46,.46),(1.10,1.18),(.20,.30),PL['krem'],.03,3));s(kutu('tp',(-.46,.46),(-1.18,-1.10),(.20,.30),PL['krem'],.03,3))
    for x in(-.45,.45):
        for y in(-.70,.72):T.append(tekerlek(k,x,y,.20,.07))
    return k,T
def disari(a0=-12,a1=14,xs=3.6):   # yola bakan arka plan: cim, calilar, gok (yana)
    global ym,cm
    s_=BLK[BLK.index("    gk,t,p=mat('gok'"):BLK.index("    yp=mat('yap'")];on=set(S.objects);exec(textwrap.dedent(s_).replace("(-30,24,-12),(30,24,-12),(30,24,26),(-30,24,26)","(-60,38,-12),(60,38,-12),(60,38,34),(-60,38,34)").replace("(-60,24,-12),(60,24,-12),(60,24,26),(-60,24,26)","(-60,38,-12),(60,38,-12),(60,38,34),(-60,38,34)"),globals())
    bpy.context.view_layer.update()
    for o in set(S.objects)-on:o.matrix_world=Matrix.Rotation(-math.pi/2,4,'Z')@o.matrix_world
    ym=kumas('cim','#7fb562',.95,60.,1.);nesne('cim',[(-60,-60,-.06),(60,-60,-.06),(60,60,-.06),(-60,60,-.06)],[(0,1,2,3)],ym);cm=[mat('cal%d'%i,c,.7)[0] for i,c in enumerate(('#5f9e4e','#6fae58','#4f8c45'))]
def cali(x,y,r,i,z=None):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
    for v in bm.verts:v.co*=r*(1+.36*noise.noise(v.co*2.6+Vector((i*3.1,0,0)))+.13*noise.noise(v.co*7+Vector((i,3,0))))
    me_=bpy.data.meshes.new('cali');bm.to_mesh(me_);bm.free();me_.materials.append(cm[i%3]);[p.__setattr__('use_smooth',True) for p in me_.polygons];o=bpy.data.objects.new('cali',me_);S.collection.objects.link(o);o.location=(x,y,r*.55 if z is None else z);return o
def agaclar(x0,x1,n=14):
    rn=random.Random(5)
    for i in range(n):x=rn.uniform(x0,x1);y=-11+22*i/(n-1)+rn.uniform(-.5,.5);cali(x,y,rn.uniform(1.1,1.8),i+3,rn.uniform(1.7,2.5));torna('gvd',[(.0001,0),(.13,0),(.09,1.8),(.0001,1.8)],tah,0,16).location=(x,y,0)
if SAH in('araba','otobus'):
    disari();HK=bos('hk');asf=mat('asf','#6d757b',.9)[0];nesne('yl',[(-3.2,-20,0),(1.5,-20,0),(1.5,20,0),(-3.2,20,0)],[(0,1,2,3)],asf);tas=mat('tas','#e4d8c3',.85)[0]
    for i in range(-10,11):
        o=kutu('cz',(-1.32,-1.22),(i-.3,i+.3),(0,.004),PL['krem'],.001,1);o.parent=HK;o=kutu('kl',(1.5,2.6),(i-.49,i+.49),(-.05,.10),tas,.012,2);o.parent=HK
        for q,(x,r) in enumerate(((3.1,.45),(3.5,.55))):o=cali(x,0,r,q+1);o.location.y=i+.5*q;o.parent=HK
    agaclar(8,13);BUS=SAH=='otobus';k,T=otobus() if BUS else araba();k.location=(.1,0,0);r_=.30 if BUS else .20
    def karele(f):
        u=(f%12)/12;HK.location=(0,-u,0);k.location.z=.008*math.sin(4*math.pi*u);k.rotation_euler=(.004*math.sin(4*math.pi*u+1),0,0)
        for t in T:t.rotation_euler=(-math.radians(288 if not BUS else 216)*u,0,0)
    gunes((.62,.40,-.66),4.0);bg.inputs[0].default_value=(.78,.89,1,1);bg.inputs[1].default_value=.8;yer,hed,lens,od,fs=((-6.6,1.9,1.9),(.1,0,1.02),36,6.3,4.) if BUS else ((-4.4,1.7,1.35),(.1,.02,.58),42,4.3,3.6)
elif SAH=='durak':
    disari();asf=mat('asf','#6d757b',.9)[0];nesne('yl',[(.62,-30,-.02),(3.6,-30,-.02),(3.6,30,-.02),(.62,30,-.02)],[(0,1,2,3)],asf);tas=mat('tas','#e4d8c3',.85)[0]
    for i in range(-9,10):
        for j in range(4):kutu('ks',(-1.86+.62*j+.008,-1.24+.62*j-.008),(i*.6+.008,i*.6+.592),(-.05,.05),tas,.01,2)
        kutu('k2',(3.6,4.5),(i*1.2+.01,i*1.2+1.19),(-.05,.06),tas,.01,2)
    for i in range(-6,7):cali(5.2,i*.95,.55+.1*(i%2),i+9)
    agaclar(9,14);OTO,TKR=otobus();dr=PL['mavi'];cubuk('dk',(.36,-.95,.05),(.36,-.95,2.05),.024,cer);kutu('tb',(.34,.38),(-1.17,-.73),(1.62,2.06),dr,.03,4)   # durak tabelasi: yalniz otobus simgesi
    for (y0,y1,z0,z1,m_) in((-1.08,-.82,1.72,1.96,PL['krem']),(-1.05,-.85,1.84,1.93,dr)):kutu('ic',(.325,.345),(y0,y1),(z0,z1),m_,.012,3)
    [kure('it',.022,PL['krem'],(.335,y,1.71),(.5,1,1)) for y in(-1.02,-.88)]
    for x in(.05,.35):[kutu('ba',(x,x+.03),(y,y+.03),(.05,.46),cer,.004) for y in(-2.1,-1.35)]
    kutu('bo',(.02,.40),(-2.2,-1.24),(.46,.50),PL['yesil'],.012);hazirla()
    def karele(f):
        u=max(0,(f-3)/20);y=-.55+6.6*u**1.9;OTO.location=(1.62,y,-.02);OTO.rotation_euler=(.012*min(1,u*6)*(1-u),0,0)
        for t in TKR:t.rotation_euler=(-(y+.55)/.30,0,0)
        sifir();P=rig.pose.bones;q=yum((f-9)/9);yon(P['head'],Quaternion((0,0,1),math.radians(-26*(1-q)))@Quaternion((1,0,0),math.radians(-4)));bpy.context.view_layer.update()
        for s,L in((1,'.L'),(-1,'.R')):kol2(s,L,P['upperarm01'+L].matrix.to_translation()+Vector((s*.10,-.06,-.47)),Vector((s*.3,1,0)))
        sonla(Matrix.Translation((-.25,.10,.05))@RZ)
    gunes((.62,.40,-.66),4.0);bg.inputs[0].default_value=(.78,.89,1,1);bg.inputs[1].default_value=.8;yer,hed,lens,od,fs=(-4.4,.55,1.45),(.2,-.10,1.05),40,4.2,4.
elif SAH=='otopark':
    fon=mat('fon','#f3e8d4',.85)[0];nesne('f',[(-9,-9,-.12),(9,-9,-.12),(9,9,-.12),(-9,9,-.12)],[(0,1,2,3)],fon);kutu('ada',(-1.25,1.25),(-1.95,1.75),(-.12,0),mat('asf','#7d868c',.9)[0],.08,6);tas=mat('tas','#efe4ce',.85)[0];kutu('kl',(-1.18,1.18),(.92,1.70),(0,.03),tas,.01)
    kutu('bn',(-.98,.98),(1.20,1.66),(0,.86),PL['krem'],.03);kutu('ct',(-1.02,1.02),(1.16,1.70),(.86,.93),PL['yesil'],.02);cw=mat('cam','#6f97ad',.2)[0];kutu('kp',(-.27,.07),(1.18,1.21),(.03,.44),cw,.008);kutu('kc',(-.105,-.095),(1.172,1.182),(.03,.44),PL['krem'],.001,1);kutu('sv',(-.36,.16),(1.02,1.22),(.48,.53),PL['turuncu'],.015)
    for x in(-.72,.40,.74):kutu('vt',(x-.14,x+.14),(1.18,1.21),(.12,.44),cw,.008)
    for x in(-.75,-.40,-.05,.30,.65):kutu('v2',(x-.10,x+.10),(1.18,1.21),(.58,.76),cw,.006)
    bz=mat('cizgi','#f7f3e8',.8)[0];XS=(-.94,-.52,.32,.74)
    for x in(-1.15,-.73,-.31,.11,.53,.95):kutu('c1',(x-.010,x+.010),(.30,.86),(0,.004),bz,.0005,1);kutu('c2',(x-.010,x+.010),(-1.62,-1.06),(0,.004),bz,.0005,1)
    [kutu('yy',(-.26,.06),(.30+.115*i,.36+.115*i),(0,.004),bz,.0005,1) for i in range(5)]   # yaya gecidi
    def kucuk(r,x,y,a):k,_=araba(r);k.scale=(.235,)*3;k.location=(x,y,0);k.rotation_euler=(0,0,a);return k
    for r,x in zip(('pembe','sari','yesil','krem'),XS):kucuk(r,x,.57,0 if x<0 else math.pi)
    kucuk('sari',-.94,-1.34,math.pi);ys_=mat('agc','#5f9e4e',.7)[0]
    for x,y in((1.12,-.30),(-1.12,-.30)):torna('sk',[(.0001,0),(.07,0),(.085,.10),(.0001,.09)],PL['turuncu'],1,32).location=(x,y,0);[kure('yp',q,ys_,(x+a,y,z)) for q,a,z in((.11,0,.20),(.08,.05,.13),(.08,-.05,.14))]
    K=kucuk('mavi',2,-.35,math.pi/2);HX=.32
    def karele(f):
        s_=yum(f/20)*1.0;L1=1.55-.30;R_=.30;L3=.68;tot=L1+R_*math.pi/2+L3;d=s_*tot   # sagdan gelir, sola doner, yere girer
        if d<L1:p=(HX+R_+L1-d,-.36);a=math.pi/2
        elif d<L1+R_*math.pi/2:q=(d-L1)/R_;p=(HX+R_-R_*math.sin(q),-.36-R_+R_*math.cos(q));a=math.pi/2+q
        else:p=(HX,-.36-R_-(d-L1-R_*math.pi/2));a=math.pi
        K.location=(p[0],p[1],0);K.rotation_euler=(0,0,a)
    gunes((.55,.45,-.72),3.4);alan((-2.4,-2.4,3.2),(0,0,.2),2,2,80,(1,.95,.88));yer,hed,lens,od,fs=(.7,-4.9,4.9),(0,-.10,.18),50,6.6,7.
    def SON_():
        Q=[Vector(q) for q in((HX,-.98,.02),(HX,-.72,.02),(HX-.05,-.40,.02),(-.02,-.22,.02),(-.10,.05,.02),(-.10,.40,.02),(-.10,.80,.02),(-.10,1.12,.04))];n=len(Q)-1
        def P(t):x=t*n;i=min(n-1,int(x));u=x-i;a,b,c_,d=[Q[max(0,min(n,j))] for j in(i-1,i,i+1,i+2)];return .5*((2*b)+(c_-a)*u+(2*a-5*b+4*c_-d)*u*u+(3*b-a-3*c_+d)*u**3)
        json.dump({'yol':izdus([tuple(P(i/60)) for i in range(61)]),'dip':izdus([(-.10,.57,.1)]),'uzak':izdus([(HX,-1.34,.15)])},open(OUT+'/yol.json','w'))
elif SAH=='gece':
    a=_ml.index("    a=_h.index(\"    # gunesli park yolu\")");b=_ml.index("    gunes((.62,.40,-.66),4.0)",a);t=textwrap.dedent(_ml[a:b]).replace("if SAH=='iki':","if 1:")
    # ikinci arkadas da eklensin: kopya iki kez, farkli yer/evre/renk
    i=t.index("    def karele(f):");t=t[:i]+textwrap.indent('''
AR=[(12,(.62,.62,0),sr,sk,pn),(7,(1.10,-.55,0),kumas('kzk3','#4f9d86',.85),mat('sac3','#8a5a32',.6)[0],kumas('pnt3','#3a3f4d',.85))]
def karele(f):
    for o in DOST:bpy.data.objects.remove(o,do_unlink=True)
    DOST.clear();cv=list(ho.children_recursive) or [ho]
    for ev,yr,m1,m2,m3 in AR:
        _kr(f+ev);dg=bpy.context.evaluated_depsgraph_get()
        for o in [vu,sw,pj]+cv+[c for _,k,_,c_,_ in SHO for c in list(k.children)+[c_]]:
            if o.hide_render or o.type=='EMPTY':continue
            if o.type!='MESH':d_=o.data.copy();[d_.materials.__setitem__(q,m2) for q in range(len(d_.materials))]
            else:
                d_=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg);m_={sw:m1,pj:m3}.get(o,m2 if o in cv else None)
                if m_:[d_.materials.__setitem__(q,m_) for q in range(len(d_.materials))]
            q=bpy.data.objects.new('dost',d_);S.collection.objects.link(q);q.matrix_world=Matrix.Translation(yr)@o.matrix_world;DOST.append(q)
    _kr(f)
''','    ');exec(t)
    for o in list(S.objects):
        if o.name.startswith('cali') and o.location.x>8:bpy.data.objects.remove(o,do_unlink=True)
        elif o.name.startswith('gvd'):bpy.data.objects.remove(o,do_unlink=True)
        elif o.type=='MESH' and o.parent is None and len(o.data.vertices)<200 and max(abs((o.matrix_world@v.co).x) for v in o.data.vertices)>37 and min((o.matrix_world@v.co).x for v in o.data.vertices)>37:o.hide_render=True
    # aksam: lacivert gok, isikli apartmanlar, lamba dizisi
    nesne('ggk',[(30,-60,-8),(30,60,-8),(30,60,30),(30,-60,30)],[(0,1,2,3)],mat('ggk','#24345c',.9,Emission_Color=lin('#24345c'),Emission_Strength=.55)[0]);rn=random.Random(3);sic=[mat('pc%d'%i,c_,.4,Emission_Color=lin(c_),Emission_Strength=2.2)[0] for i,c_ in enumerate(('#ffcf6a','#ffb95a','#ffe2a0'))];snk=mat('snk','#33456b',.5)[0]
    for i in range(9):
        y=-9+2.25*i;h=rn.uniform(2.6,4.4);kutu('ev',(10,12),(y-1.08,y+1.08),(0,h),PL[('mavi','pembe','krem','yesil','sari')[i%5]],.04)
        for a_ in range(int(h/.75)):
            for b_ in(-.65,0,.65):kutu('pn',(9.97,10.02),(y+b_-.20,y+b_+.20),(.30+.75*a_,.78+.75*a_),sic[rn.randrange(3)] if rn.random()<.72 else snk,.01,1)
    for i in range(-8,9):   # lamba dizisi: .96 m donemli, dongu bozulmaz
        for q in range(8):
            u=q/8;z=2.18-.30*math.sin(math.pi*u);o=kure('lmb',.034,sic[q%3],(1.02,(i+u)*ADIM,z),(1,1,1.2),2);o.parent=HK
            z2=2.18-.30*math.sin(math.pi*(u+.125));o=cubuk('kbl',(1.02,(i+u)*ADIM,z+.035),(1.02,(i+u+.125)*ADIM,z2+.035),.005,snk);o.parent=HK
        o=cubuk('drk',(1.02,i*ADIM,0),(1.02,i*ADIM,2.22),.016,snk);o.parent=HK
    gn=bpy.data.lights.new('ay','SUN');gn.energy=.9;gn.angle=.05;gn.color=(.62,.74,1);go=bpy.data.objects.new('ay',gn);S.collection.objects.link(go);go.rotation_euler=Vector((.5,.5,-.7)).to_track_quat('-Z','Y').to_euler();bg.inputs[0].default_value=(.20,.28,.55,1);bg.inputs[1].default_value=.75
    alan((-1.4,-1.6,2.7),(.3,.1,.9),2.4,1.2,85,(1,.80,.52));alan((-.6,2.2,2.6),(.4,.2,.9),1.4,1.4,55,(1,.76,.46));alan((2.4,-.8,2.4),(.4,.1,.8),1.4,1.4,45,(1,.78,.5));yer,hed,lens,od,fs=(-3.45,-1.25,1.30),(.30,.20,1.10),39,4.0,3.6
exec(_h[_h.index("c=bpy.data.cameras.new('k')"):_h.index("if SAH=='takvim':\n    from bpy")]);SON_()
exec(_h[_h.index("exec(_y[_y.index(\"S.render.engine"):])
