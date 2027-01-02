"""8. gun: sporu biraktiran 3 hata (kendi 3D modelimiz, logo yok). salon.py/balkon.py/yatak.py yardimcilarini kullanir. CEK:
 takvim (tek kare; bos takvimin kose noktalari kose.json) | sayi (1-2-3 sirayla duser 0-26) | fidan (buyur 0-30) | koltuk (isteksiz, coker 0-16; v1'de kullanildi, ne yaptigi anlasilmiyordu) | halter (fazla agir halteri zorlar, dongu 36) | yuru (yuruyus, dongu 24) | tabak (dengeli tabak dolar 0-26)
KISI=<bl/kis> CEK=yuru python hata.py <cikti> <genislik> <ornek> <kareler>"""
import bpy,math,os,random,sys,bmesh,textwrap,json,numpy as np
from mathutils import Vector,Matrix,Quaternion,Euler,noise
OUT,GEN,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);KL=[int(q) for q in sys.argv[4].split(',')];SAH=os.environ['CEK'];KI=os.environ['KISI'];CEK='egil'
random.seed(8);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;_d=os.path.dirname(os.path.abspath(__file__));os.makedirs(OUT,exist_ok=True)
_k=open(_d+'/kahve.py').read();exec(_k[_k.index('def lin(h)'):_k.index('# --- malzemeler')])
_y=open(_d+'/yatak.py').read();exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_y[_y.index('def yastik('):_y.index('yastik(-.44')])
SLN=open(_d+'/salon.py').read();BLK=open(_d+'/balkon.py').read();HAR=[]
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.74
exec(SLN[SLN.index('RK=dict('):SLN.index('# --- salon')]);cer=mat('cerceve','#fbf8f0',.4)[0];tah=ahsap('mese',(1.5,1.5,14));exec(SLN[SLN.index('def kure('):SLN.index("kure('top'")]);exec(SLN[SLN.index('def kapsul('):SLN.index('def cocuk(')]);exec(SLN[SLN.index('yum=lambda'):SLN.index("if SAH!='saklan'")])
ger=lambda x:0 if x<=0 else 1 if x>=1 else 1+2.2*(x-1)**3+1.2*(x-1)**2   # yayli belirme
def bos(ad,yr=(0,0,0),p=None):e=bpy.data.objects.new(ad,None);S.collection.objects.link(e);e.location=yr;e.parent=p;return e
def ayakkabi(renk,ic='#38435c',ol=1.):   # burun -y yonunde, topuk +y; taban z=0
    k=bos('ayk');M1=kumas('ust'+renk,renk,.8,500.,.25);M2=mat('tbn','#fbf7ee',.45)[0];M3=kumas('ic',ic,.9);M4=mat('ayb','#f58a55',.5)[0]
    ys_=np.linspace(-.150,.125,19)
    def gen(y):q=(y+.150)/.275;return .047*(math.sin(math.pi*min(1,max(0,q*.93+.05)))**.42)*(1-.16*math.exp(-((q-.62)/.16)**2))
    def ust(y):q=(y+.150)/.275;return .036+.062*yum((q-.12)/.55)+.012*yum((q-.8)/.2)
    def loft(z0,z1,gn,m,ue,uc=.6):
        v=[];f=[];n=20
        for y in ys_:
            g=gn(y);a,b=z0(y),z1(y)
            for i in range(n):t=2*math.pi*i/n;c_,s_=math.cos(t),math.sin(t);v.append((g*math.copysign(abs(c_)**ue,c_),y,(a+b)/2+(b-a)/2*math.copysign(abs(s_)**uc,s_)))
        for j in range(len(ys_)-1):f+=[(j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n) for i in range(n)]
        f+=[tuple(range(n)),tuple(range((len(ys_)-1)*n,len(ys_)*n))[::-1]];o=nesne('ayk',v,f,m,1);o.parent=k;return o
    loft(lambda y:.0+.010*yum((-.09-y)/.06),lambda y:.030+.006*yum((y-.0)/.1)+.006*yum((-.09-y)/.06),lambda y:gen(y)*1.10,M2,.7,.35);loft(lambda y:.018,ust,gen,M1,.85)
    o=torna('bil',[(.024,.0),(.034,.004),(.037,.016),(.030,.024),(.024,.016)],M3,2,40);o.parent=k;o.location=(0,.068,.088);o.scale=(.98,1.50,1);o.rotation_euler=(math.radians(9),0,0);o=torna('ici',[(.0001,.004),(.030,.004)],M3,0,32);o.parent=k;o.location=(0,.068,.092);o.scale=(.98,1.5,1);o.rotation_euler=(math.radians(9),0,0)
    for i in range(5):   # baglar
        y=-.060+.021*i;o=torna('bag',[(.0001,-.022),(.0036,-.020),(.0036,.020),(.0001,.022)],M2,1,12);o.parent=k;o.location=(0,y,ust(y)+.002);o.rotation_euler=(0,math.pi/2,.25*(-1)**i)
    for e in(-1,1):o=kutu('ser',(-.002,.002),(-.036,.036),(-.008,.008),M4,.002);o.parent=k;o.location=(e*(gen(.02)+.0005),.012,.050);o.rotation_euler=(.35,0,0)
    k.scale=(ol,)*3;return k
def dambil(yer,yaw=0,ol=1.):
    k=bos('dmb',yer);k.rotation_euler=(0,0,yaw);k.scale=(ol,)*3;kr=mat('krom','#dcdcda',.18,Metallic=1.)[0];o=torna('sap',[(.0001,-.08),(.014,-.08),(.016,0),(.014,.08),(.0001,.08)],kr,1,32);o.parent=k;o.rotation_euler=(0,math.pi/2,0);o.location=(0,0,.052)
    for e in(-1,1):o=torna('ag',[(.0001,-.034),(.046,-.034),(.054,-.026),(.054,.026),(.046,.034),(.0001,.034)],PL['turuncu'],0,6);o.parent=k;o.rotation_euler=(0,math.pi/2,0);o.location=(e*.10,0,.052);b=o.modifiers.new('b','BEVEL');b.width=.006;b.segments=3;[p.__setattr__('use_smooth',False) for p in o.data.polygons]
    return k
def saksi(yer,ol=1.,renk='turuncu'):
    k=bos('sks',yer);k.scale=(ol,)*3;o=torna('saksi',[(.0001,0),(.060,0),(.066,.004),(.082,.115),(.090,.117),(.092,.140),(.084,.142),(.078,.125),(.0001,.122)],PL[renk] if renk in PL else renk,2,56);o.parent=k;tp=kumas('toprak','#4a3324',1.,90.,1.);o=torna('tpr',[(.0001,.132),(.05,.130),(.080,.124)],tp,2,40);o.parent=k;return k
def yaprak(L,W,m,kv=.35):
    v=[];n=9
    for j in range(n):
        s_=j/(n-1);g=W*math.sin(math.pi*min(.99,s_**.8*.96+.03))
        for e in(-1,-.5,0,.5,1):v.append((e*g,-L*s_,L*kv*s_*s_*-1+abs(e)*g*.35+L*.25*s_))
    return nesne('yaprak',v,[(j*5+i,(j+1)*5+i,(j+1)*5+i+1,j*5+i+1) for j in range(n-1) for i in range(4)],m,1)
def gunes(yon_=(.72,.42,-.62),guc=3.6):gn=bpy.data.lights.new('gunes','SUN');gn.energy=guc;gn.angle=.02;gn.color=(1,.90,.74);go=bpy.data.objects.new('gunes',gn);S.collection.objects.link(go);go.rotation_euler=Vector(yon_).to_track_quat('-Z','Y').to_euler()
def karele(f):pass
if SAH in('sayi',):
    fon=mat('fon','#f3e8d4',.85)[0];n=40;v=[];pr=[(-4,0),(1.2,0)]+[(1.2+1.0*math.sin(a),1.0-1.0*math.cos(a)) for a in np.linspace(.1,math.pi/2,14)]+[(2.2,6)]
    for y,z in pr:v+=[(-6,y,z),(6,y,z)]
    nesne('fon',v,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(len(pr)-1)],fon);SY=[]
    for i,(ch,k,h) in enumerate((('1','turuncu',.20),('2','sari',.34),('3','yesil',.48))):
        x=(i-1)*.58;o=torna('kaide',[(.0001,0),(.265,0),(.280,.015),(.280,h-.015),(.265,h),(.0001,h)],KM['krem'],1,72);o.location=(x,0,0);f=bpy.data.curves.new(ch,'FONT');f.body=ch;f.size=.62;f.align_x='CENTER';f.extrude=.075;f.bevel_depth=.022;f.bevel_resolution=5;f.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf');f.materials.append(PL[k]);o=bpy.data.objects.new(ch,f);S.collection.objects.link(o);SY.append((o,x,h+.022))
    def karele(f):
        for i,(o,x,h) in enumerate(SY):u=(f-1-i*7)/9;t=min(1,max(0,u));z=(1-t)**2*1.5;sq=.16*math.exp(-((f-10-i*7)/1.6)**2);o.location=(x,0,h+z);o.scale=(1+sq*.6,1-sq,1);o.rotation_euler=(math.pi/2,0,.35*(1-t));o.hide_render=u<=0
    gunes((.6,.55,-.75),2.6);alan((-1.8,-2.4,2.4),(0,0,.5),1.8,1.8,75,(1,.95,.88));alan((2.2,-1.6,1.4),(0,0,.5),1.2,1.2,30,(1,.86,.72));yer,hed,lens,od,fs=(-.45,-5.0,1.45),(0,0,.62),46,5.1,3.2
elif SAH in('takvim','koltuk'):
    r_=SLN[SLN.index('duv=mat('):SLN.index('for r0,r1,k in')]+"\nDY=1.9\n";KY=1.36;exec(r_)
    exec(SLN[SLN.index("kol=kumas('koltuk'"):SLN.index('KY=.55 if')])
    if SAH=='takvim':
        Y0=DY-.02;ra=tah;kutu('raf',(-.62,.62),(Y0-.30,Y0),(.86,.90),ra,.008)
        [kutu('des',(x-.015,x+.015),(Y0-.20,Y0),(.74,.86),ra,.005) for x in(-.45,.45)]
        TX0,TX1,TZ0,TZ1=-.40,.40,1.12,1.98;kutu('pano',(TX0-.03,TX1+.03),(Y0-.022,Y0),(TZ0-.03,TZ1+.03),ra,.008);kutu('kag',(TX0,TX1),(Y0-.028,Y0-.020),(TZ0,TZ1),mat('kagit','#fdfaf2',.8)[0],.002,1)
        for i in range(2):o=ayakkabi('#6fb28b');o.location=(-.36+.13*i,Y0-.155,.90);o.rotation_euler=(0,0,math.radians(58+6*i))
        dambil((.10,Y0-.14,.90),.35,1.0);p=saksi((.42,Y0-.14,.90),.95,'sari');yp=mat('yp','#4f8f55',.5)[0]
        for i in range(12):o=yaprak(random.uniform(.13,.2),.022,yp);o.parent=p;o.location=(0,0,.13);o.rotation_euler=(math.radians(-random.uniform(35,78)),0,i*2.4)
        gunes((.72,.62,-.55));alan((-1.6,-1.2,2.3),(0,1.9,1.3),1.6,1.6,55,(1,.95,.88));yer,hed,lens,od,fs=(-.28,-.75,1.46),(0,1.9,1.42),46,2.62,4.
    else:
        exec(SLN[SLN.index('def ys('):SLN.index('ys(-.62')]);BY=.05;kutu('ks',(-1.05,1.05),(BY-.13,BY+.13),(.14,.90),kol,.09,8)
        for e in(-1,1):kutu('kk',(e*1.05-.13,e*1.05+.13),(BY-.10,BY+.85),(.12,.64),kol,.08,8)
        [kutu('ay',(x-.025,x+.025),(BY-.03,BY+.03),(0,.16),tah,.008) for x in(-.95,.95)];ys(-.70,BY+.16,.90,70,8,'sari',.95);ys(.72,BY+.16,.88,70,-9,'pembe',.95)
        # karsida kapali televizyon + dolap: isteksiz gun
        kutu('dlp',(-.85,.85),(DY-.40,DY-.02),(.12,.48),tah,.015);kutu('tv',(-.62,.62),(DY-.24,DY-.20),(.56,1.28),mat('tv','#15181c',.12,Coat_Weight=.5)[0],.012);kutu('tva',(-.18,.18),(DY-.30,DY-.12),(.48,.50),mat('tva','#23272c',.4)[0],.006)
        o=ayakkabi('#6fb28b');o.location=(1.0,-.62,.017);o.rotation_euler=(0,0,-.6);o=ayakkabi('#6fb28b');o.location=(1.17,-.52,.017);o.rotation_euler=(0,0,-.95);hl=kumas('hali2','#f3e6cf',.95,160.,.5);kutu('hl',(-1.6,1.6),(-.9,1.35),(0,.016),hl,.006)
        aba=mat('abajur','#ffeccb',.9,Emission_Color=lin('#ffcf8a'),Emission_Strength=.9)[0];torna('ayk',[(.0001,0),(.13,0),(.13,.02),(.012,.03),(.012,1.35),(.0001,1.35)],mat('mt','#4a4038',.4)[0],1,32).location=(-1.42,.75,0);torna('abj',[(.19,1.25),(.13,1.55)],aba,0,56).location=(-1.42,.75,0)
        kisi();rig.animation_data_clear();P0=[q.matrix_basis.copy() for q in rig.pose.bones];pj.hide_render=True
        for q in rig.pose.bones:q.rotation_mode='QUATERNION'
        def karele(f):
            for q in rig.pose.bones:q.matrix_basis=Matrix()
            bpy.context.view_layer.update();u=yum(f/14)
            for s,L in((1,'.L'),(-1,'.R')):
                r0=(rig.pose.bones['upperarm02'+L].bone.tail_local-rig.pose.bones['upperarm01'+L].bone.head_local).normalized();R=r0.rotation_difference(Vector((s*.22,-.2,-1)).normalized());[yon(rig.pose.bones[n_+L],R) for n_ in('upperarm01','upperarm02','lowerarm01','lowerarm02')]
            yon(rig.pose.bones['head'],Quaternion((0,1,0),math.radians(17*u))@Quaternion((1,0,0),math.radians(10*u)));kok.matrix_world=Matrix.Translation((.04+.03*u,BY+.33,-.30-.075*u))@Matrix.Rotation(math.radians(-5*u),4,'Y')@RZ;bpy.context.view_layer.update();ho.matrix_world=kok.matrix_world@bas.matrix@bas.bone.matrix_local.inverted()
        gunes((.72,.62,-.55),2.2);alan((-1.8,-1.6,2.5),(0,.4,.8),2,2,70,(1,.95,.88));yer,hed,lens,od,fs=(-.40,-2.35,1.38),(.02,.4,.92),46,2.75,3.
elif SAH=='halter':   # isteksiz gunde kendini zorlamak: fazla agir halter, titrer, birakir (dongu 36 kare)
    exec(SLN[SLN.index('duv=mat('):SLN.index('for r0,r1,k in')]);BLK=BLK.replace('.get(CEK,.94)','.get(CEK,.80)');kisi();a=BLK.index("            rig.animation_data_clear();sep=");b=BLK.index("            yer,hed,lens,od,fs=((-2.55")
    exec(textwrap.dedent(BLK[a:b]).replace("sep=sepet((.0,.52,0),1.);","").replace("k=yum(f/36)","k=KK").replace("(38 if CEK=='egil' else 66)*k","44*k"))
    def kol_(s,L,k):
        for n1,n2,n_ in(('upperarm01','upperarm02',('upperarm01','upperarm02')),('lowerarm01','lowerarm02',('lowerarm01','lowerarm02'))):
            r0=(rig.pose.bones[n2+L].bone.tail_local-rig.pose.bones[n1+L].bone.head_local).normalized();R=r0.rotation_difference(Vector((s*.20,-.30,-1)).normalized());[yon(rig.pose.bones[q+L],R) for q in n_]
    KK=1.;_kr=karele;el=lambda:[kok.matrix_world@rig.pose.bones['finger3-1'+L].matrix.to_translation() for L in('.L','.R')]
    _kr(0);e=el();E0=(e[0]+e[1])/2;R_=max(.17,E0.z-.018);print('EL',e,R_);BR=bos('br',E0);kr=mat('krom','#d9dad8',.2,Metallic=1.)[0];si=mat('lastik','#2c3340',.5)[0]
    def dsk(x,r,g,m):o=torna('dsk',[(.0001,-g),(r*.93,-g),(r,-g*.6),(r,g*.6),(r*.93,g),(.0001,g)],m,2,72);o.parent=BR;o.rotation_euler=(0,math.pi/2,0);o.location=(x,0,0)
    o=torna('bar',[(.0001,-.86),(.015,-.86),(.015,.86),(.0001,.86)],kr,1,32);o.parent=BR;o.rotation_euler=(0,math.pi/2,0)
    for e_ in(-1,1):dsk(e_*.52,R_,.032,PL['turuncu']);dsk(e_*.52,R_*.42,.040,PL['krem']);dsk(e_*.60,R_*.90,.032,PL['sari']);dsk(e_*.68,R_*.76,.030,PL['mavi']);dsk(e_*.735,.045,.022,si)
    tr_=mat('ter','#6cc4f0',.1,Coat_Weight=.6)[0];TER=[]
    for i in range(6):o=torna('ter',[(.0001,-.020),(.013,-.014),(.017,-.002),(.011,.014),(.004,.028),(.0001,.034)],tr_,2,24);TER.append(o)
    def karele(f):
        global KK
        f%=36;en=yum((f-3)/9)*(1-yum((f-27)/5));t_=en*(.012*math.sin(f*2.1)+.007*math.sin(f*3.7+1));KK=1-.17*en+t_;_kr(f);yon(rig.pose.bones['head'],Quaternion((1,0,0),math.radians(-14*en))@Quaternion((0,0,1),math.radians(5*en*math.sin(f*1.6))));bpy.context.view_layer.update();ho.matrix_world=kok.matrix_world@bas.matrix@bas.bone.matrix_local.inverted()
        e=el();o_=(e[0]+e[1])/2;BR.location=(E0.x,o_.y,max(R_+.017,o_.z));BR.rotation_euler=(0,.05*en*math.sin(f*1.1),0);h_=ho.matrix_world@bas.bone.matrix_local@Vector((0,.12,0))
        for i,o in enumerate(TER):
            u=((f-6-i*4)%36)/13;o.hide_render=not(0<u<1 and 6<=f<=31);a_=i*2.2+.6;v_=Vector((math.cos(a_)*.30,.10*math.sin(a_),0));o.location=h_+v_*(.35+u*.9)+Vector((0,0,.10+.34*u-.62*u*u));o.scale=(1.5*min(1,(1-u)*3),)*3;o.rotation_euler=(0,.9*math.cos(a_)*(1-1.6*u),0)
    gunes((.72,.42,-.62));alan((-2.6,-2.6,2.7),(0,0,.7),2.2,2.2,80,(1,.95,.88));alan((2.4,-2.8,2.0),(0,0,.6),1.6,1.6,30,(1,.88,.76));yer,hed,lens,od,fs=(-3.2,-.98,1.12),(-.05,.24,.70),57,3.4,3.2
    p=saksi((1.75,-.02,0),3.0,'sari');yp=mat('yp','#4f8f55',.5)[0]
    for i in range(14):o=yaprak(random.uniform(.20,.32),.030,yp);o.parent=p;o.location=(0,0,.13);o.rotation_euler=(math.radians(-random.uniform(40,80)),0,i*2.4)
elif SAH=='fidan':
    tb=ahsap('tezgah',(9,1.1,1));kutu('tz',(-3,3),(-1.2,.62),(-.05,0),tb,.01);dv=mat('duvar','#e6ecdf',.85)[0];nesne('duv',[(-4,1.5,-1),(4,1.5,-1),(4,1.5,4),(-4,1.5,4)],[(0,1,2,3)],dv);kutu('cr',(.35,.95),(1.44,1.48),(.32,1.10),tah,.01);kutu('ck',(.39,.91),(1.43,1.45),(.36,1.06),KM['krem'],.003);o=torna('td',[(.0001,0),(.16,0)],KM['sari'],0,48);o.rotation_euler=(math.pi/2,0,0);o.location=(.65,1.425,.72)
    p=saksi((0,0,0),1.35);ys1=mat('yp1','#6fb84f',.45,Subsurface_Weight=.0)[0];t=ys1.node_tree;pb=t.nodes['Principled BSDF'];tr=nd(t,'ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=lin('#8fd35c');mx=nd(t,'ShaderNodeMixShader');mx.inputs[0].default_value=.35;ou=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];t.links.new(pb.outputs[0],mx.inputs[1]);t.links.new(tr.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],ou.inputs[0])
    sp=torna('sap',[(.0001,0),(.0060,0),(.0050,.5),(.0036,1),(.0001,1.004)],ys1,1,16);sp.parent=p;sp.location=(0,0,.128);YP=[]
    for i,h_ in enumerate((.055,.10,.145,.185,.215)):
        for e in(0,1):o=yaprak(.095-.009*i,.026-.002*i,ys1,.42);o.parent=p;o.rotation_euler=(math.radians(-24-7*i),0,i*1.35+e*math.pi+.5);YP.append((o,h_))
    # sulama kabi
    kb=bos('kb',(-.36,.16,0));kb.rotation_euler=(0,0,.5);o=torna('kap',[(.0001,0),(.085,0),(.092,.008),(.080,.15),(.072,.155),(.070,.145),(.0001,.14)],PL['mavi'],2,48);o.parent=kb;o=torna('agz',[(.017,0),(.011,.18),(.026,.20)],PL['mavi'],1,24);o.parent=kb;o.location=(.07,0,.04);o.rotation_euler=(0,math.radians(48),0);o=torna('kulp',[(.062,-.006),(.068,0),(.062,.006),(.056,0),(.062,-.006)],PL['mavi'],1,40);o.parent=kb;o.location=(-.085,0,.09);o.rotation_euler=(math.pi/2,0,0)
    def karele(f):
        H=.022+.215*yum(f/28);sp.scale=(1+.5*H,1+.5*H,H)
        for o,h_ in YP:k_=ger((H-h_*.82)/.05);o.scale=(max(.001,k_),)*3;o.location=(0,0,.128+min(h_,H*.99))
        if f<4:o,_=YP[0];YP[0][0].scale=YP[1][0].scale=(.32,)*3;YP[0][0].location=YP[1][0].location=(0,0,.128+H)
        else:
            for o,_ in YP[:2]:o.scale=(max(.32,o.scale[0]),)*3
    gunes((.75,.35,-.55),3.8);alan((-.9,-1.4,1.2),(0,0,.2),.9,.9,14,(1,.95,.88));alan((-.5,1.0,1.1),(0,0,.25),.6,.6,9,(1,.92,.8));yer,hed,lens,od,fs=(-.10,-1.18,.44),(.0,0,.215),50,1.24,2.6
elif SAH=='tabak':
    tb=ahsap('masa',(9,1.1,1));kutu('tz',(-3,3),(-1.6,1.1),(-.05,0),tb,.01);dv=mat('duvar','#e6ecdf',.85)[0];nesne('duv',[(-5,2.2,-2),(5,2.2,-2),(5,2.2,4),(-5,2.2,4)],[(0,1,2,3)],dv);kutu('amr',(-.20,.20),(-.19,.17),(0,.004),KM['mavi'],.002).rotation_euler=(0,0,.12)
    sr=mat('porselen','#fbf8f1',.18,Coat_Weight=.6)[0];o=torna('tabak',[(.0001,.008),(.085,.008),(.095,.012),(.128,.026),(.133,.028),(.131,.032),(.095,.018),(.085,.014),(.0001,.014)],sr,2,96);o.location=(0,0,.002)
    dm=dambil((.215,.10,0),math.radians(68),.95);GR=[]
    def grup(x,y):k=bos('gr',(x,y,.016));GR.append(k);return k
    def ko(p,*a):o=kure(*a,n=2);o.parent=p;return o
    g=grup(-.045,.030);bl=mat('bulgur','#e3b45c',.7)[0]   # bulgur
    for i in range(230):a=i*2.4;q=math.sqrt(i/230);o=ko(g,'b',.0052,bl,(.040*q*math.cos(a)+random.uniform(-.003,.003),.036*q*math.sin(a),.024*(1-q*q)+random.uniform(0,.003)),(1.3,.9,.8));o.rotation_euler=(random.random()*3,0,random.random()*6)
    g=grup(.045,.035);ysm=[mat('ys%d'%i,c,.45)[0] for i,c in enumerate(('#4f9a45','#7cbf52','#3c7f3c'))]   # yesillik
    for i in range(26):o=yaprak(random.uniform(.035,.055),.014,ysm[i%3],.6);o.parent=g;a=random.random()*6.28;o.location=(.020*math.cos(a)*random.random(),.018*math.sin(a),.006+.010*random.random());o.rotation_euler=(math.radians(-random.uniform(8,50)),0,i*2.4)
    g=grup(-.040,-.048);by_=mat('yb','#fffdf6',.35,Subsurface_Weight=.0)[0];sr_=mat('ys','#f7a823',.5)[0]   # yumurta
    for x,a in((-.022,.5),(.022,-.3)):
        o=kure('yum',.024,by_,(x,0,.012),(1,1.30,.62));o.parent=g;o.rotation_euler=(.18,0,a);o=kure('sar',.0125,sr_,(x,-.002,.0215),(1,1,.55));o.parent=g
    g=grup(.030,-.052);dom=mat('dom','#e23b2a',.18,Coat_Weight=.5)[0]   # cherry domates
    for x,y,r in((-.012,.008,.0165),(.020,.010,.0155),(.004,-.018,.0170)):ko(g,'d',r,dom,(x,y,r));o=yaprak(.012,.004,ysm[0]);o.parent=g;o.location=(x,y,2*r-.001);o.rotation_euler=(-.3,0,x*90)
    g=grup(.083,-.010);sa,sk_=mat('sal','#cfe6a4',.4)[0],mat('salk','#3d7a35',.4)[0]   # salatalik
    for i in range(5):k=bos('s',(0,.030-.015*i,.012),g);k.rotation_euler=(math.radians(52),0,.25);o=torna('s1',[(.0001,.0045),(.0165,.0045),(.0165,-.0045),(.0001,-.0045)],sa,0,36);o.parent=k;o=torna('s2',[(.0162,-.0046),(.0178,-.0035),(.0178,.0035),(.0162,.0046)],sk_,0,36);o.parent=k
    def karele(f):
        for i,k in enumerate(GR):q=ger((f-1-i*4)/7);k.scale=(max(.001,q),)*3;k.location.z=.016+.05*max(0,1-(f-1-i*4)/6 if f>1+i*4 else 1)
    gunes((.70,.30,-.60),3.8);alan((-.8,-1.2,1.1),(0,0,.05),.8,.8,11,(1,.95,.88));yer,hed,lens,od,fs=(-.06,-.86,.74),(.062,.012,.02),50,1.14,3.4
elif SAH=='yuru':
    # gunesli park yolu: hareket edenler ADIM m periyotlu, 24 karede dongu
    ADIM=.96;ym=kumas('cim','#7fb562',.95,60.,1.);nesne('cim',[(-30,-6,-.02),(30,-6,-.02),(30,40,-.02),(-30,40,-.02)],[(0,1,2,3)],ym);tas=mat('tas','#e4d8c3',.85)[0];HK=bos('hk')
    def yol(o):o.parent=HK;return o
    for i in range(-4,24):
        for j in range(3):
            z=ADIM/2;yol(kutu('tas',((j-1.5)*.62+.008,(j-.5)*.62-.008),(i*z+.008,(i+1)*z-.008),(-.05,0),tas,.008,2))
    cm=[mat('cal%d'%i,c,.7)[0] for i,c in enumerate(('#5f9e4e','#6fae58','#4f8c45'))];CIC=[PL['sari'],PL['pembe'],PL['krem']]
    def cali(x,y,r,i,sd):
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
        for v in bm.verts:v.co*=r*(1+.42*noise.noise(v.co*2.6+Vector((sd,0,0)))+.16*noise.noise(v.co*7+Vector((sd,3,0))))
        me_=bpy.data.meshes.new('cali');bm.to_mesh(me_);bm.free();me_.materials.append(cm[i%3]);[p.__setattr__('use_smooth',True) for p in me_.polygons];o=bpy.data.objects.new('cali',me_);S.collection.objects.link(o);o.location=(x,y,r*.55);return o
    A_=[cali(-1.38,0,.33,0,1),cali(-1.62,.5,.42,1,2),cali(1.40,.22,.36,2,3),cali(1.70,.7,.42,0,4)]
    for i in range(-3,16):
        for q,o in enumerate(A_):
            o2=o.copy();S.collection.objects.link(o2);o2.location.y+=i*ADIM;yol(o2)
        for q in range(4):
            e=-1 if q%2 else 1;x=e*(1.06+.05*q);yy=i*ADIM+.23*q;c_=kapsul('sap',.004,.004,.10,cm[0]);c_.location=(x,yy,.12);yol(c_);o=kure('cic',.026,CIC[q%3],(x,yy,.135),(1,1,.7),2);yol(o)
    for o in A_:o.hide_render=True
    rn=random.Random(4)   # uzak agaclar sabit
    for i in range(26):
        x=(-1)**i*rn.uniform(2.6,11);y=rn.uniform(13,24);o=cali(x,y,rn.uniform(1.5,2.5),i,i+9);o.location.z=rn.uniform(1.7,2.8);g=torna('gvd',[(.0001,0),(.16,0),(.11,2.2),(.0001,2.2)],tah,0,16);g.location=(x,y,0)
    s_=BLK[BLK.index("    gk,t,p=mat('gok'"):BLK.index("    yp=mat('yap'")];exec(textwrap.dedent(s_).replace("(-30,24,-12),(30,24,-12),(30,24,26),(-30,24,26)","(-60,38,-12),(60,38,-12),(60,38,34),(-60,38,34)").replace("(-60,24,-12),(60,24,-12),(60,24,26),(-60,24,26)","(-60,38,-12),(60,38,-12),(60,38,34),(-60,38,34)"))
    kisi();rig.animation_data_clear()
    for q in rig.pose.bones:q.rotation_mode='QUATERNION'
    # ayaklari gizle, spor ayakkabi + corap bagla
    bm=bmesh.new();bm.from_mesh(vu.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<.105 and abs(v.co.x)<.4],context='VERTS');bm.to_mesh(vu.data);bm.free();SHO=[]
    for L in('.L','.R'):
        b=rig.data.bones['foot'+L];x=b.head_local.x;y=b.head_local.y;k=ayakkabi('#f7f2e6',ol=1.0);k.scale=(1.03,1.0,1.0);k.rotation_euler=(0,0,math.radians(5 if x>0 else -5));k.location=(x+(.004 if x>0 else -.004),y-.052,.0);bpy.context.view_layer.update();c_=kapsul('crp',.040,.038,.09,KM['krem']);c_.location=(x,y+.012,.165);bpy.context.view_layer.update()
        SHO.append((L,k,k.matrix_world.copy(),c_,c_.matrix_world.copy()))
    def bacak(p):   # kalca, diz, ayak acisi (derece; + one)
        p%=1
        if p<.60:q=p/.60;th=23-43*q;kn=5+9*math.sin(math.pi*min(1,q*2.4)) if q<.42 else 5+20*yum((q-.72)/.28);fo=-14*(1-yum(q/.16))+24*yum((q-.70)/.30)
        else:q=(p-.60)/.40;th=-20+43*yum(q);kn=25+33*math.sin(math.pi*min(1,q*1.05))*(1-.0*q)-20*yum(q);fo=24*(1-yum(q/.55))-14*yum((q-.5)/.5)
        return th,kn,fo
    def karele(f):
        u=(f%24)/24;HK.location=(0,-ADIM*u,0)
        for q in rig.pose.bones:q.matrix_basis=Matrix()
        bpy.context.view_layer.update();yon(rig.pose.bones['spine03'],Quaternion((1,0,0),math.radians(3))@Quaternion((0,0,1),math.radians(4*math.sin(2*math.pi*u))));en=[]
        for s,L,p in((1,'.L',u),(-1,'.R',u+.5)):
            th,kn,fo=bacak(p);[yon(rig.pose.bones[n_+L],Quaternion((1,0,0),math.radians(-th))) for n_ in('upperleg01','upperleg02')];[yon(rig.pose.bones[n_+L],Quaternion((1,0,0),math.radians(-th+kn))) for n_ in('lowerleg01','lowerleg02')];yon(rig.pose.bones['foot'+L],Quaternion((1,0,0),math.radians(fo)))
            al=-26*math.sin(2*math.pi*(p+.02)+math.pi/2)
            r0=(rig.pose.bones['upperarm02'+L].bone.tail_local-rig.pose.bones['upperarm01'+L].bone.head_local).normalized();R=r0.rotation_difference(Vector((s*.24,-math.sin(math.radians(al)),-math.cos(math.radians(al)))).normalized());[yon(rig.pose.bones[n_+L],R) for n_ in('upperarm01','upperarm02')]
            q0=(rig.pose.bones['lowerarm02'+L].bone.tail_local-rig.pose.bones['lowerarm01'+L].bone.head_local).normalized();a2=al+38;R2=q0.rotation_difference(Vector((s*.12,-math.sin(math.radians(a2)),-math.cos(math.radians(a2)))).normalized());[yon(rig.pose.bones[n_+L],R2) for n_ in('lowerarm01','lowerarm02')]
        FM={L:rig.pose.bones['foot'+L].matrix@rig.pose.bones['foot'+L].bone.matrix_local.inverted() for L in('.L','.R')}
        dip=min((FM[L]@m0@Vector((0,yy,0))).z for L,k,m0,c_,c0 in SHO for yy in(-.13,-.08,.0,.115))
        kok.matrix_world=RZ@Matrix.Translation((.012*math.sin(2*math.pi*u),0,-dip));bpy.context.view_layer.update();ho.matrix_world=kok.matrix_world@bas.matrix@bas.bone.matrix_local.inverted()
        for L,k,m0,c_,c0 in SHO:k.matrix_world=kok.matrix_world@FM[L]@m0;b=rig.pose.bones['lowerleg02'+L];c_.matrix_world=kok.matrix_world@b.matrix@b.bone.matrix_local.inverted()@c0
    gunes((.55,.62,-.72),4.2);bg.inputs[0].default_value=(.78,.89,1,1);bg.inputs[1].default_value=.8;yer,hed,lens,od,fs=(.95,-2.95,1.12),(.03,.1,.93),46,3.2,3.
c=bpy.data.cameras.new('k');cam=bpy.data.objects.new('k',c);S.collection.objects.link(cam);S.camera=cam;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.clip_start=.01;c.lens=lens;c.dof.focus_distance=od;c.dof.aperture_fstop=fs
cam.location=yer;cam.rotation_euler=(Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
if SAH=='takvim':
    from bpy_extras.object_utils import world_to_camera_view as wc
    S.render.resolution_x=GEN;S.render.resolution_y=GEN*16//9;bpy.context.view_layer.update();json.dump([[q.x,1-q.y] for q in(wc(S,cam,Vector((x,Y0-.028,z))) for x,z in((TX0,TZ1),(TX1,TZ1),(TX1,TZ0),(TX0,TZ0)))],open(OUT+'/kose.json','w'))
exec(_y[_y.index("S.render.engine='CYCLES'"):].replace("y.max_bounces=5;y.diffuse_bounces=3","y.max_bounces=3;y.diffuse_bounces=2").replace("adaptive_threshold=.04","adaptive_threshold=.08").replace("o.name in('vucut','sweat','sac')","o in HAR"))
