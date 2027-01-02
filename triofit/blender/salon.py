"""7. gun: cocukla oyun (kendi 3D modelimiz; 'antrenor': 5 yasinda cizgi film cocugu, gercek kisi degil). balkon.py/yatak.py yardimcilarini kullanir. CEK:
 cocuk (duduklu cocuk ziplar, dongu 24) | saklan (koltugun arkasindan cikar 0-20) | parkur (yastiklarda sekme 0-35) | balon (balonu dusurmeme, dongu 30) | egil (balonu yerden alma 0-36, step 2)
KISI=<bl/kis> CEK=cocuk python salon.py <cikti> <genislik> <ornek> <kareler>"""
import bpy,math,os,random,sys,bmesh,textwrap,numpy as np
from mathutils import Vector,Matrix,Quaternion,Euler,noise
OUT,GEN,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);KL=[int(q) for q in sys.argv[4].split(',')];SAH=os.environ['CEK'];KI=os.environ['KISI'];CEK='as' if SAH=='balon' else SAH
random.seed(7);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;_d=os.path.dirname(os.path.abspath(__file__));os.makedirs(OUT,exist_ok=True)
_k=open(_d+'/kahve.py').read();exec(_k[_k.index('def lin(h)'):_k.index('# --- malzemeler')])
_y=open(_d+'/yatak.py').read();exec(_y[_y.index('def kutu('):_y.index('# --- oda')]);exec(_y[_y.index('def yastik('):_y.index('yastik(-.44')])
BLK=open(_d+'/balkon.py').read();HAR=[]
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(1,.95,.88,1);bg.inputs[1].default_value=.74
RK=dict(krem='#f9f3e6',yesil='#6fb28b',turuncu='#f58a55',sari='#f7cf5c',mavi='#93bcd8',pembe='#f0b4bd',lac='#4a5c86');KM={k:kumas('k_'+k,v,.85,300.,.15) for k,v in RK.items()};PL={k:mat('p_'+k,v,.3,Coat_Weight=.4)[0] for k,v in RK.items()}
# --- salon
duv=mat('duvar','#e6ecdf',.85)[0];cer=mat('cerceve','#fbf8f0',.4)[0];tah=ahsap('mese',(1.5,1.5,14));DY=1.9
nesne('duv',[(-6,DY,0),(6,DY,0),(6,DY,4),(-6,DY,4)],[(0,1,2,3)],duv);nesne('duv2',[(3.2,-6,0),(3.2,6,0),(3.2,6,4),(3.2,-6,4)],[(0,1,2,3)],duv);kutu('sup',(-6,6),(DY-.02,DY),(0,.12),cer,.006);kutu('sup',(3.18,3.2),(-6,DY),(0,.12),cer,.006)
pk=ahsap('parke',(1.2,9,1))
for i in range(-14,15):kutu('p',(-6,6),(i*.16-.078,i*.16+.078),(-.03,0),pk,.003,2)
hal=kumas('hali','#f3e6cf',.95,160.,.5);torna('hali',[(.0001,.016),(1.30,.016),(1.33,.008),(1.33,0)],hal,1,96).location=(0,-.05,0)
for r0,r1,k in((1.05,1.14,'yesil'),(.80,.86,'turuncu')):torna('hc',[(r0,.0175),(r1,.0175)],KM[k],0,96).location=(0,-.05,0)
kol=kumas('koltuk','#5f9c86',.9,260.,.25);KX=.05
def koltuk(y):
    kutu('kg',(KX-1.0,KX+1.0),(y-.42,y+.42),(.12,.36),kol,.05,6);kutu('ks',(KX-1.0,KX+1.0),(y+.22,y+.46),(.2,.86),kol,.09,8)
    for e in(-1,1):kutu('kk',(KX+e*1.0-.12,KX+e*1.0+.12),(y-.44,y+.44),(.12,.60),kol,.08,8);kutu('kc',(KX+e*.44-.43,KX+e*.44+.43),(y-.44,y+.24),(.35,.50),kol,.06,8)
    [torna('ay',[(.0001,0),(.018,0),(.028,.13),(.0001,.13)],tah,0,24).__setattr__('location',(KX+a,y+b,0)) for a in(-.98,.98) for b in(-.34,.34)]
KY=.55 if SAH=='saklan' else 1.36;koltuk(KY)
def ys(x,y,z,ex,dn,k,ol=1.,yaw=0):
    global yas
    yas=KM[k];yastik(x,y,z,ex,dn);o=bpy.data.objects[[q.name for q in bpy.data.objects if q.name.startswith('yastik')][-1]];o=S.collection.objects[-1];o.scale=(ol,)*3;return o
ys(-.62,KY+.13,.70,66,6,'sari');ys(.70,KY+.13,.70,66,-7,'pembe')
# tablo, bayraklar, lamba, saksi, oyuncaklar
for x,z,a,k,k2 in((-.55,1.62,.27,'turuncu','sari'),(.10,1.70,.21,'mavi','krem'),(.66,1.60,.25,'yesil','pembe')):
    kutu('tb',(x-a,x+a),(DY-.03,DY-.005),(z-a*1.25,z+a*1.25),tah,.008);kutu('tk',(x-a+.03,x+a-.03),(DY-.035,DY-.028),(z-a*1.25+.03,z+a*1.25-.03),KM['krem'],.002,1)
    for q,(r,kk) in enumerate(((a*.58,k),(a*.34,k2))):o=torna('td',[(.0001,0),(r,0)],KM[kk],0,48);o.rotation_euler=(math.pi/2,0,0);o.location=(x+q*.06,DY-.037-q*.002,z-.05+q*.09)
sr=mat('saksi','#f3ebdf',.5)[0];yp=mat('yp','#4f8f55',.5)[0]
for sx_,sy_,B_ in((-1.62,1.45,1.),(2.2,1.35,1.2)):
    torna('saksi',[(.0001,0),(.13,0),(.17,.30),(.155,.30),(.15,.26),(.0001,.26)],sr,1,40).location=(sx_,sy_,0)
    for i in range(34):
        a=i*2.4;L_=random.uniform(.6,1.05)*B_;e_=random.uniform(.15,.8);v=[];g_=[]
        for j in range(9):
            s_=j/8;R=e_*L_*s_**1.6*.7;zz=.26+L_*s_*(1.1-.55*e_*s_);gw=.05*math.sin(math.pi*min(1,s_*.93+.05))
            for e in(-1,0,1):v.append((sx_+R*math.cos(a)-e*gw*math.sin(a),sy_+R*math.sin(a)+e*gw*math.cos(a),zz+abs(e)*gw*.3))
        for j in range(8):g_+=[(j*3,j*3+1,j*3+4,j*3+3),(j*3+1,j*3+2,j*3+5,j*3+4)]
        nesne('yaprak',v,g_,yp,1)
def kup(x,y,z,k,yaw,a=.055):o=kutu('kup',(-a,a),(-a,a),(0,2*a),PL[k],.012);o.location=(x,y,z);o.rotation_euler=(0,0,yaw)
for q in((-1.02,.50,.0,'mavi',.3),(-.90,.52,.0,'sari',-.2),(-.96,.51,.11,'turuncu',.1),(1.12,.42,.0,'pembe',.5),(1.25,.30,.0,'yesil',.1)):kup(*q)
def kure(ad,r,m,yer,ol=(1,1,1),n=3):
    bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=n+1,radius=r);me_=bpy.data.meshes.new(ad);bm.to_mesh(me_);bm.free();me_.materials.append(m);[p.__setattr__('use_smooth',True) for p in me_.polygons];o=bpy.data.objects.new(ad,me_);S.collection.objects.link(o);o.location=yer;o.scale=ol;return o
kure('top',.11,PL['mavi'],(1.42,.02,.11));
# --- oyuncak ayi (koltukta oturur)
def pelus(ad,renk):
    m,t,p=mat(ad,renk,.95,Sheen_Weight=.8);tc=nd(t,'ShaderNodeTexCoord');a=nd(t,'ShaderNodeTexNoise',Scale=60.,Detail=6.,Roughness=.7);t.links.new(tc.outputs['Object'],a.inputs['Vector']);b=nd(t,'ShaderNodeBump',Strength=.9,Distance=.012);t.links.new(a.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal']);r=rampa(t,(.3,'#%02x%02x%02x'%tuple(int(int(renk[i:i+2],16)*.72) for i in(1,3,5))),(.62,renk));t.links.new(a.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color']);return m
def ayi(yer,yaw=0,ol=1.,sade=True):
    A,B_=pelus('pel','#c98b52'),pelus('pel2','#f0d9b4');sy=mat('goz','#17120f',.08,Coat_Weight=1.)[0];bo=lambda ad,p,yr:(lambda e:(S.collection.objects.link(e),setattr(e,'parent',p),setattr(e,'location',yr),e)[3])(bpy.data.objects.new(ad,None))
    k=bo('ayi',None,yer);k.rotation_euler=(0,0,yaw);k.scale=(ol,)*3;g=bo('gov',k,(0,0,.0));P=lambda p,*a:(lambda o:(setattr(o,'parent',p),o)[1])(kure(*a))
    P(g,'gv',.135,A,(0,0,.235),(1,.88,1.12));P(g,'kr',.098,B_,(0,-.040,.225),(1,.88,1.12));h=bo('kafa',g,(0,-.005,.375))
    P(h,'kf',.125,A,(0,0,.085),(1.08,.95,.95));P(h,'mz',.056,B_,(0,-.108,.058),(1.12,.75,.85));P(h,'br',.020,sy,(0,-.152,.078),(1.25,.7,.85))
    for e in(-1,1):P(h,'kl',.047,A,(e*.096,.005,.175),(1,.55,1));P(h,'ki',.030,B_,(e*.096,-.018,.176),(1,.45,1));P(h,'gz',.0155,sy,(e*.047,-.107,.105),(1,.7,1.1));P(h,'gp',.004,cer,(e*.047-.005,-.1185,.111))
    # agiz, bant, duduk, 5 rozeti
    cu=bpy.data.curves.new('ag','CURVE');cu.dimensions='3D';cu.bevel_depth=.0028
    for pts in([(0,-.150,.062),(0,-.150,.047)],[(-.024,-.144,.046),(-.012,-.150,.036),(0,-.150,.046),(.012,-.150,.036),(.024,-.144,.046)]):sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);[setattr(p,'co',(*c,1)) for p,c in zip(sp.points,pts)]
    cu.materials.append(sy);o=bpy.data.objects.new('ag',cu);S.collection.objects.link(o);o.parent=h
    if not sade:
        o=torna('bant',[(.113,-.017),(.121,-.015),(.121,.015),(.113,.017)],KM['turuncu'],2,64);o.parent=h;o.location=(0,.0,.140);o.scale=(1.02,.90,1);o.rotation_euler=(math.radians(-5),0,0)
        o=torna('kordon',[(.088,-.006),(.094,0),(.088,.006),(.082,0),(.088,-.006)],KM['lac'],1,48);o.parent=g;o.location=(0,-.012,.352);o.rotation_euler=(math.radians(22),0,0);o.scale=(1.05,1.05,1)
        db=mat('duduk','#f2f2ee',.12,Metallic=.9)[0];d=bo('dd',g,(.0,-.128,.292));o=torna('d1',[(.0001,-.011),(.016,-.011),(.019,-.008),(.019,.008),(.016,.011),(.0001,.011)],db,2,40);o.parent=d;o.rotation_euler=(0,math.pi/2,0);o=kutu('d2',(-.009,.009),(-.012,.012),(.002,.042),db,.004);o.parent=d;o.location=(0,-.012,0);o.rotation_euler=(math.radians(-38),0,0)
        rz=bo('rz',g,(0,-.125,.205));o=torna('r1',[(.0001,.006),(.044,.006),(.048,.0),(.0001,-.004)],PL['sari'],1,64);o.parent=rz;o.rotation_euler=(math.pi/2+.10,0,0)
        f=bpy.data.curves.new('5','FONT');f.body='5';f.size=.072;f.align_x='CENTER';f.align_y='CENTER';f.extrude=.002;f.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf');f.materials.append(PL['lac']);o=bpy.data.objects.new('5',f);S.collection.objects.link(o);o.parent=rz;o.location=(0,-.009,0);o.rotation_euler=(math.pi/2+.10,0,0)
    kl=[];by=[]
    for e in(-1,1):
        a=bo('kol',g,(e*.105,-.01,.320));P(a,'ko',.052,A,(e*.045,-.01,-.055),(.92,.92,1.7));P(a,'kp',.030,B_,(e*.058,-.045,-.125),(1,.6,1));kl.append(a)
        b=bo('bck',g,(e*.070,-.01,.150));P(b,'bc',.062,A,(0,0,-.055),(1,1,1.35));P(b,'ay',.062,A,(0,-.035,-.108),(.95,1.35,.65));P(b,'tb',.034,B_,(0,-.112,-.105),(1,.35,1));by.append(b)
    def poz(z=0,sq=0,kol=(15,15),kafa=(0,0),yan=0,bac=(0,0)):   # kol derece: 0 asagi, 160 yukari
        g.location=(0,0,z);g.scale=(1+sq*.5,1+sq*.5,1-sq);g.rotation_euler=(0,math.radians(yan),0);h.rotation_euler=(math.radians(kafa[0]),math.radians(kafa[1]),0)
        for e,a,q in zip((-1,1),kl,kol):a.rotation_euler=(0,-e*math.radians(q),0)
        for b,q in zip(by,bac):b.rotation_euler=(math.radians(q),0,0)
    return k,poz
def kapsul(ad,r0,r1,L,m,ez=1.):   # z=0'dan asagi inen yuvarlak uclu parca
    pr=[(max(.0001,r0*math.sin(a)),r0*math.cos(a)) for a in np.linspace(0,math.pi/2,7)]+[(r0+(r1-r0)*q,-L*q) for q in(.25,.5,.75)]+[(max(.0001,r1*math.cos(a)),-L-r1*ez*math.sin(a)) for a in np.linspace(0,math.pi/2,7)];return torna(ad,pr[::-1],m,1,32)
def cocuk(yer,yaw=0,ol=1.):
    """5 yasinda cizgi film karakteri: buyuk bas, sweatshirt, esofman, corap, bant, duduk."""
    TN=mat('cten','#f3bd9a',.5,Subsurface_Weight=float(SAH=='10')*.25,Subsurface_Scale=.03)[0];TN.node_tree.nodes['Principled BSDF'].inputs['Subsurface Radius'].default_value=(1,.35,.2);AL=mat('yanak','#ee9a83',.6)[0];sy=mat('goz','#23150f',.06,Coat_Weight=1.)[0]
    SW,ES,CO,KH=kumas('csw','#f7c948',.9,260.,.3),kumas('ces','#4a5c86',.9,260.,.25),kumas('cco','#fbf6ea',.9,200.,.4),kumas('ckas','#5a3a22',.8)
    def sac_mat():m,t,p=mat('csac','#6b4327',.42,Sheen_Weight=.2);return m
    SC=sac_mat();bo=lambda ad,p,yr:(lambda e:(S.collection.objects.link(e),setattr(e,'parent',p),setattr(e,'location',yr),e)[3])(bpy.data.objects.new(ad,None))
    k=bo('cocuk',None,yer);k.rotation_euler=(0,0,yaw);k.scale=(ol,)*3;g=bo('gov',k,(0,0,0))
    def P(p,o,yr=(0,0,0),rot=(0,0,0),olc=(1,1,1)):o.parent=p;o.location=yr;o.rotation_euler=rot;o.scale=olc;return o
    K=lambda p,r,m,yr,olc=(1,1,1),rot=(0,0,0):P(p,kure('c',r,m,(0,0,0)),yr,rot,olc)
    # govde: sweatshirt (lastikli etek), boyun
    P(g,torna('sw',[(.0001,.392),(.126,.372),(.137,.376),(.140,.398),(.150,.418),(.153,.49),(.142,.60),(.122,.67),(.095,.715),(.062,.735),(.050,.738)],SW,2,64),olc=(1,.82,1));P(g,torna('yk',[(.046,.728),(.058,.734),(.058,.752),(.046,.752)],SW,2,48));P(g,kapsul('by',.043,.045,.09,TN),(0,0,.79))
    K(g,.120,ES,(0,0,.425),(1,.80,.55))
    h=bo('kafa',g,(0,0,.775));R=.152;K(h,R,TN,(0,0,.135),(1.0,.94,.98));K(h,.105,TN,(0,-.030,.065),(1.05,.95,.72))
    for e in(-1,1):
        K(h,.030,TN,(e*.149,.008,.120),(.5,.9,1.15));K(h,.0235,sy,(e*.052,-.1345,.130),(.86,.42,1.18),(math.radians(-3),0,e*math.radians(20)));K(h,.0062,cer,(e*.052-.007,-.1475,.143));K(h,.026,AL,(e*.088,-.108,.080),(1,.28,.7),(0,0,e*math.radians(38)))
        cu=bpy.data.curves.new('ks','CURVE');cu.dimensions='3D';cu.bevel_depth=.0052;sp=cu.splines.new('POLY');sp.points.add(4)
        for i,p in enumerate(sp.points):q=i/4;x=.028+.052*q;p.co=(e*x,-.1455+.020*q*q+.004*q,.180+.012*math.sin(math.pi*(q*.8+.1)),1);p.radius=.55+.45*math.sin(math.pi*q)
        cu.materials.append(KH);o=bpy.data.objects.new('ks',cu);S.collection.objects.link(o);o.parent=h
    K(h,.0165,TN,(0,-.148,.098),(1.1,.9,.9))
    n_=14;v=[];   # gulen agiz: koyu ic + ust dis
    agz=mat('agz','#7a2a22',.5)[0]
    for i in range(n_+1):
        x=-.036+.072*i/n_;q=1-(x/.036)**2;yy=lambda x_,z_:-.1385+.9*x_*x_-(z_-.05)*.12
        for zz in(.062-.006*q,.062-.034*q**.6):v.append((x,yy(x,zz)-.0015,zz))
    P(h,nesne('ag',v,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(n_)],agz,1));v2=[(x,y-.0015,z if j%2==0 else v[j-1][2]-(v[j-1][2]-v[j][2])*.36) for j,(x,y,z) in enumerate(v)];P(h,nesne('ds',v2,[(i*2,i*2+1,i*2+3,i*2+2) for i in range(1,n_-1)],cer,1))
    # sac: ic ice gecen kalin tutamlar
    rn=random.Random(3);K(h,R*1.035,SC,(0,.022,.152),(1.02,.94,.98));tm=[]
    for i in range(150):
        zc=1-1.25*(i+.5)/150;a=i*2.39996;s_=math.sqrt(max(0,1-zc*zc));d_=Vector((s_*math.cos(a),s_*math.sin(a),zc))
        if d_.y<-.35 and d_.z<.62:continue
        if d_.y<.15 and d_.z<.05:continue
        tm.append((d_,rn.uniform(.07,.10)))
    for i in range(9):tm.append((Vector((-.52+.13*i,-.78,.60)).normalized(),.066))   # percem
    te=Vector((.15,.35,1)).normalized();v=[];f=[]
    for d_,L_ in tm:
        ak=(d_-te*d_.dot(te));ak=(ak.normalized() if ak.length>.05 else Vector((0,-1,0)));ak=(ak+Vector((rn.uniform(-.35,.35),rn.uniform(-.2,.2),0))).normalized();sg=d_.cross(ak).normalized();p0=Vector((d_.x*R*1.02,d_.y*R*.95+.018,d_.z*R*1.0+.146));q0=len(v);ns=7
        for j in range(ns):
            u=j/(ns-1);no=(d_+ak*u*L_/R*.75).normalized();p=p0+ak*L_*u*.9;p=Vector((no.x*R*1.02,no.y*R*.95+.018,no.z*R+.146))+no*(.012*math.sin(math.pi*min(1,u*.8+.12))+.010*u*u);w_=.027*math.sin(math.pi*min(.985,.22+u*.77))**.8
            for t_ in range(8):b_=2*math.pi*t_/8;v.append(tuple(p+sg*w_*math.cos(b_)+no*w_*.5*math.sin(b_)))
        for j in range(ns-1):f+=[(q0+j*8+t_,q0+j*8+(t_+1)%8,q0+(j+1)*8+(t_+1)%8,q0+(j+1)*8+t_) for t_ in range(8)]
    P(h,nesne('sac',v,f,SC,1))
    o=torna('bant',[(.148,-.014),(.158,-.012),(.158,.012),(.148,.014)],KM['turuncu'],2,64);P(h,o,(0,.006,.205),(math.radians(-10),0,0),(1.035,.975,1))
    o=torna('kordon',[(.075,-.004),(.079,0),(.075,.004),(.071,0),(.075,-.004)],KM['lac'],1,48);P(g,o,(0,-.030,.700),(math.radians(38),0,0),(1,1.15,1))
    db=mat('duduk','#f2f2ee',.12,Metallic=.9)[0];d=bo('dd',g,(0,-.118,.638));P(d,torna('d1',[(.0001,-.010),(.014,-.010),(.017,-.007),(.017,.007),(.014,.010),(.0001,.010)],db,2,40),rot=(0,math.pi/2,0));P(d,kutu('d2',(-.008,.008),(-.010,.010),(.002,.036),db,.004),rot=(math.radians(-38),0,0))
    f_=bpy.data.curves.new('5','FONT');f_.body='5';f_.size=.125;f_.align_x='CENTER';f_.align_y='CENTER';f_.extrude=.003;f_.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf');f_.materials.append(PL['lac']);o=bpy.data.objects.new('5',f_);S.collection.objects.link(o);P(g,o,(0,-.1215,.545),(math.pi/2+.03,0,0))
    kl=[];by=[]
    for e in(-1,1):
        a=bo('kol',g,(e*.100,0,.685));P(a,kapsul('ko',.047,.040,.125,SW));b=bo('drs',a,(0,0,-.125));P(b,kapsul('oa',.041,.036,.085,SW));P(b,torna('mn',[(.030,-.012),(.037,-.010),(.037,.010),(.030,.012)],SW,2,32),(0,0,-.098));K(b,.034,TN,(0,-.004,-.138),(.85,.72,1.1));P(b,kapsul('bp',.012,.010,.020,TN),(-e*.006,-.028,-.122),(math.radians(35),0,0))
        for q in range(4):P(b,kapsul('pr',.0105,.009,.030-.004*abs(q-1.5),TN),((q-1.5)*.0165,-.003,-.160),(0,math.radians(-(q-1.5)*7),0))
        kl.append((a,b));c_=bo('bck',g,(e*.066,0,.405));P(c_,kapsul('us',.068,.062,.165,ES));d_=bo('diz',c_,(0,0,-.165));P(d_,kapsul('al',.062,.058,.135,ES));P(d_,torna('pc',[(.036,-.018),(.055,-.014),(.058,.012),(.044,.018)],ES,2,32),(0,0,-.158));fo=bo('ayk',d_,(0,0,-.195));P(fo,kapsul('bl',.034,.034,.03,CO),(0,0,.03));K(fo,.043,CO,(0,-.028,-.008),(.92,1.75,.78));by.append((c_,d_,fo))
    def poz(z=0,sq=0,kol=(15,15),kafa=(0,0),yan=0,bac=(0,0),dr=None):   # kol: 0 asagi 160 yukari; bac: kalca acisi (- one)
        c__=max(0,sq)*2.6;g.location=(0,0,z-.31*(1-math.cos(c__)));g.rotation_euler=(c__*.25,math.radians(yan),0);h.rotation_euler=(math.radians(kafa[0])-c__*.2,math.radians(kafa[1]),0)
        for e,(a,b),q in zip((-1,1),kl,kol):a.rotation_euler=(0,-e*math.radians(q),0);b.rotation_euler=(0,-e*math.radians(dr if dr is not None else 22),0) if q>60 else (math.radians(-35),0,0)
        for (a,b,f0),q in zip(by,bac):w_=c__;a.rotation_euler=(math.radians(q)-w_-c__*.25,0,0);dz=math.radians(abs(q)*1.35)+2*w_;b.rotation_euler=(dz,0,0);f0.rotation_euler=(-w_-(math.radians(q)*.0)+(math.radians(28) if z>.03 else 0),0,0)
    return k,poz
def balon(k='turuncu'):
    m,t,p=mat('balon',{'turuncu':'#ff6a2b','sari':'#ffc93a'}[k],.12,Subsurface_Weight=.35,Subsurface_Scale=.12,Coat_Weight=.6);r=.155;pr=[(.0001,-r*1.24)]+[(r*math.sin(a)*(1-.10*(1+math.cos(a))/2),-r*1.18*math.cos(a)) for a in np.linspace(.12,math.pi-.03,22)]+[(.0001,r*1.18)]
    o=torna('balon',pr,m,1,48);d=torna('dug',[(.0001,.0),(.008,-.004),(.016,-.026),(.0001,-.02)],m,1,24);d.parent=o;d.location=(0,0,-r*1.18);return o
yum=lambda x:(lambda q:q*q*(3-2*q))(max(0.,min(1.,x)))
def kisi():   # balkon.py'deki karakter, bol esofman ve yon()
    G=globals();a=BLK.index("        giy='giysi'");b=BLK.index("        if CEK in('as','topuk'):\n");exec(textwrap.dedent(BLK[a:b]),G)
if SAH!='saklan':
    _a,_p=ayi((.30,KY-.10,.41),.15,.95);_p(0,0,(25,25),(0,8),0,(-78,-78))
if SAH=='cocuk':
    k,poz=cocuk((0,-.25,.018));ys(-.52,.30,.16,60,14,'mavi');ys(.60,.35,.16,62,-14,'sari');b=balon();b.location=(.66,.15,.20);b.rotation_euler=(.2,.35,0)
    def karele(f):   # dongu: 24 karede bir ziplama + 'bir daha' el isareti
        u=(f%24)/24;z=max(0,math.sin(2*math.pi*(u-.18)/.64*.5)) if .18<u<.82 else 0;sq=.10*math.exp(-((u-.10)/.06)**2)+.12*math.exp(-((u-.88)/.05)**2)-.05*z
        poz(z*.17,sq,(24+126*z,24+126*z),(-2-5*z,5*math.sin(2*math.pi*u)),0,(-22*z,-10*z))
    yer,hed,lens,od,fs=(-.20,-2.55,.80),(0,-.2,.70),50,2.2,2.8
elif SAH=='saklan':
    k,poz=cocuk((.05,KY+.64,.0))
    def karele(f):a=yum(f/14);z=-.42+.56*a+.05*math.sin(math.pi*min(1,max(0,(f-8)/10)));poz(z,0,(62+90*yum((f-6)/10),62+90*yum((f-6)/10)),(-2,9*math.sin(f/20*math.pi)),0)
    yer,hed,lens,od,fs=(-.45,-2.05,1.02),(.05,.7,.86),46,2.9,3.2
elif SAH=='parkur':
    PX=[-.50,-.02,.46];[ys(x,-.10+.05*i,.085,0,(12,-8,20)[i],k,1.) for i,(x,k) in enumerate(zip(PX,('turuncu','sari','mavi')))];[setattr(o,'scale',(.70,.9,1)) for o in S.collection.objects if o.name.startswith('yastik') and o.location.z<.1];ys(.98,.55,.20,62,-20,'pembe');k,poz=cocuk((0,0,0))
    D=[(-.98,-.15,.018),(PX[0],-.10,.155),(PX[1],-.05,.155),(PX[2],0.,.155),(.94,.05,.018)]
    def karele(f):   # 4 sekme, 9'ar kare
        i=min(3,f//9);u=(f-9*i)/9;a,b=Vector(D[i]),Vector(D[i+1]);q=a.lerp(b,yum(u*.9+.05));q.z=a.z+(b.z-a.z)*u+.24*4*u*(1-u);k.location=q;k.rotation_euler=(0,0,math.radians(52));h_=4*u*(1-u);poz(.031*(h_>.05),.16*(1-h_)**4,(28+85*h_,28+85*h_),(-2,0),0,(-52*h_,20*h_))
    yer,hed,lens,od,fs=(-.62,-4.15,1.25),(-.02,0,.72),46,4.2,3.4
elif SAH=='balon':
    kisi();bl=balon();P_={}
    for f in range(26,48):S.frame_set(f+35);bpy.context.view_layer.update();P_[f]=[q.matrix_basis.copy() for q in rig.pose.bones]
    rig.animation_data_clear();k,poz=cocuk((.56,.12,.018),math.radians(155))
    def karele(f):
        u=(f%30)/30;c_=.5+.5*math.cos(2*math.pi*(u));a=c_**1.3;g=26+int(round(21*a))   # u=0: temas, eller yukarida
        for q,m_ in zip(rig.pose.bones,P_[g]):q.rotation_mode='QUATERNION';q.matrix_basis=m_
        me.vertices.foreach_set('co',KUM[g]);me.update();kok.matrix_world=Matrix.Translation((-.18,0,.016))@RZ;bpy.context.view_layer.update();ho.matrix_world=kok.matrix_world@bas.matrix@bas.bone.matrix_local.inverted()
        h=4*u*(1-u);bl.location=(-.18+.05*math.sin(2*math.pi*u),.10,2.03+.36*h);bl.rotation_euler=(.25*math.sin(2*math.pi*u),.3*math.sin(2*math.pi*u+1),0)
        z=max(0,math.sin(2*math.pi*u*1-.5));poz(.13*z,.10*(1-z)**6,(75+75*z,75+75*z),(-14,0),0,(-18*z,-8*z))
    yer,hed,lens,od,fs=(.75,-3.75,1.35),(.10,.1,1.32),46,3.85,3.6
else:
    kisi();bl=balon();a=BLK.index("            rig.animation_data_clear();sep=");b=BLK.index("            yer,hed,lens,od,fs=((-2.55");exec(textwrap.dedent(BLK[a:b]).replace("sep=sepet((.0,.52,0),1.);","").replace("                    kol_(s,L,k)\n","                    kol_(s,L,.5+.5*k)\n").replace("        kol_(s,L,k)\n","        kol_(s,L,.5+.5*k)\n"));_kr=karele;HAR+=[bl];ka,poz=cocuk((-.28,.82,.018),math.radians(17));poz(0,0,(140,28),(-6,8),0)
    def karele(f):
        _kr(f);e=[kok.matrix_world@rig.pose.bones['finger3-1'+L].matrix.to_translation() for L in('.L','.R')];o_=(e[0]+e[1])/2;bl.location=(o_.x,o_.y+.13,max(.20,o_.z+.02));bl.rotation_euler=(.5,0,0)
    yer,hed,lens,od,fs=(-2.45,-2.30,1.08),(-.10,.33,.84),46,3.5,3.5
# isik: pencereden gunes (golge veren cerceve kadraj disinda)
gn=bpy.data.lights.new('gunes','SUN');gn.energy=3.6;gn.angle=.02;gn.color=(1,.90,.74);go=bpy.data.objects.new('gunes',gn);S.collection.objects.link(go);go.rotation_euler=Vector((.72,.42,-.62)).to_track_quat('-Z','Y').to_euler()
gb=[kutu('gb',(-3.62,-3.58),y,z,cer,.002,1) for y,z in(((-9,-3.2),(0,6)),((-.1,9),(0,6)),((-3.2,-.1),(0,1.35)),((-3.2,-.1),(3.6,8)),((-1.70,-1.62),(0,6)),((-3.2,-.1),(2.45,2.53)))]
for o in gb:o.visible_camera=False
alan((-2.6,-2.6,2.7),(0,0,.7),2.2,2.2,95,(1,.95,.88));alan((2.4,-2.8,2.0),(0,0,.6),1.6,1.6,34,(1,.88,.76))
c=bpy.data.cameras.new('k');cam=bpy.data.objects.new('k',c);S.collection.objects.link(cam);S.camera=cam;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.clip_start=.01;c.lens=lens;c.dof.focus_distance=od;c.dof.aperture_fstop=fs
cam.location=yer;cam.rotation_euler=(Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
# hizli ayar: ic mekanda 3 sekme + az ornek yeter (OIDN temizler)
exec(_y[_y.index("S.render.engine='CYCLES'"):].replace("y.max_bounces=5;y.diffuse_bounces=3","y.max_bounces=3;y.diffuse_bounces=2").replace("adaptive_threshold=.04","adaptive_threshold=.08").replace("o.name in('vucut','sweat','sac')","o in HAR"))
