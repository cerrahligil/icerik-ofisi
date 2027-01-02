"""5. gun: sabah yatak odasi (tamami kendi 3D modelimiz, marka/logo yok). Olcek metre. Cekim=CEK ortam degiskeni:
 saat (calan zilli saat) | ayak / ayak2 (yorgandan cikan ayaklar, bilek dairesi) | otur (arkadan: oturur, dogrulur, kalkar)
KISI=<bl/kis> CEK=ayak python yatak.py <cikti klasoru> <genislik> <ornek> <kare,kare,...> ;  TUR: bir dairenin kare sayisi"""
import bpy,math,os,random,sys,numpy as np
from mathutils import Vector,Matrix,Quaternion,noise
OUT,GEN,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);KL=[int(q) for q in sys.argv[4].split(',')];CEK=os.environ['CEK'];KI=os.environ['KISI'];TUR=int(os.environ.get('TUR',60))
random.seed(5);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;_d=os.path.dirname(os.path.abspath(__file__))
_k=open(_d+'/kahve.py').read();exec(_k[_k.index('def lin(h)'):_k.index('# --- malzemeler')])
os.makedirs(OUT,exist_ok=True)
def kutu(ad,x,y,z,m,r=.01,sg=4):
    v=[(a,b,c_) for a in x for b in y for c_ in z];o=nesne(ad,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
    b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=sg;b.limit_method='NONE';o.modifiers.new('n','WEIGHTED_NORMAL').keep_sharp=False;return o
def alan(yer,hed,gx,gy,guc,renk):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size,l.size_y=gx,gy;l.energy=guc;l.color=renk;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=yer;o.rotation_euler=(Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def kumas(ad,renk,r=.85,ol=420.,g=.12,**k):   # dokuma kumas
    m,t,p=mat(ad,renk,r,Sheen_Weight=.35,**k);tc=nd(t,'ShaderNodeTexCoord');n=nd(t,'ShaderNodeTexNoise',Scale=ol,Detail=3.);t.links.new(tc.outputs['Object'],n.inputs['Vector']);b=nd(t,'ShaderNodeBump',Strength=g,Distance=.002);t.links.new(n.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal']);return m
def ahsap(ad,ekv):
    m,t,p=mat(ad,'#a8703d',.38,Coat_Weight=.2,Coat_Roughness=.25);tc=nd(t,'ShaderNodeTexCoord');mp=nd(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=ekv;t.links.new(tc.outputs['Object'],mp.inputs[0]);g=nd(t,'ShaderNodeTexNoise',Scale=2.2,Detail=8.,Distortion=.7);t.links.new(mp.outputs[0],g.inputs['Vector']);r=rampa(t,(.28,'#7a4a24'),(.48,'#a8703d'),(.62,'#c08a52'),(.8,'#8f5b2e'));t.links.new(g.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color']);return m
# --- oda
ZY=.55;duv=mat('duvar','#efe3cf',.8)[0];tah=ahsap('ahsap',(1.5,1.5,22));zmn=ahsap('parke',(14,1.2,1));car=kumas('carsaf','#f6f1e7');yor=kumas('yorgan','#4f9069',.85);_t=yor.node_tree;_p=_t.nodes['Principled BSDF'];_n=nd(_t,'ShaderNodeTexNoise',Scale=9.,Detail=5.,Roughness=.55,Distortion=1.2);_c=nd(_t,'ShaderNodeTexCoord');_t.links.new(_c.outputs['Object'],_n.inputs['Vector']);_b=nd(_t,'ShaderNodeBump',Strength=.55,Distance=.02);_t.links.new(_n.outputs[0],_b.inputs['Height']);_t.links.new(_p.inputs['Normal'].links[0].from_socket,_b.inputs['Normal']);_t.links.new(_b.outputs[0],_p.inputs['Normal']);yas=kumas('yastik','#fbf7ee');hal=kumas('hali','#ded2ba',.95,90.,.6)
nesne('d1',[(-3,2.14,0),(2.6,2.14,0),(2.6,2.14,4.6),(-3,2.14,4.6)],[(0,1,2,3)],duv);nesne('zemin',[(-4,-4,0),(4,-4,0),(4,4,0),(-4,4,0)],[(0,1,2,3)],zmn)
PX=2.35;cam_y=(-.15,1.95);cam_z=(.75,2.35)   # pencere duvari x=PX
for y,z in(((-4,cam_y[0]),(0,4.6)),((cam_y[1],2.2),(0,4.6)),(cam_y,(0,cam_z[0])),(cam_y,(cam_z[1],4.6))):kutu('pd',(PX,PX+.15),y,z,duv,.002,1)
cer=mat('cerceve','#fbf8f0',.4)[0];ym=sum(cam_y)/2
for y in(cam_y[0]+.03,ym,cam_y[1]-.03):kutu('cer',(PX+.03,PX+.09),(y-.03,y+.03),cam_z,cer,.006)
for z in(cam_z[0]+.03,1.72,cam_z[1]-.03):kutu('cer',(PX+.035,PX+.085),cam_y,(z-.025,z+.025),cer,.006)
kutu('denizlik',(PX-.12,PX+.1),(cam_y[0]-.08,cam_y[1]+.08),(cam_z[0]-.04,cam_z[0]),cer,.01)
gok,t,p=mat('gok','#ffffff',1.,Emission_Strength=2.6);tc=nd(t,'ShaderNodeTexCoord');sx=nd(t,'ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Object'],sx.inputs[0]);r=rampa(t,(.0,'#9fbf8a'),(.30,'#d9dcae'),(.42,'#ffe2ae'),(.62,'#ffeccd'),(1.,'#cfe4f2'));mr=nd(t,'ShaderNodeMapRange');mr.inputs['From Min'].default_value=.2;mr.inputs['From Max'].default_value=3.;t.links.new(sx.outputs['Z'],mr.inputs[0]);t.links.new(mr.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Emission Color'])
nesne('gok',[(5,-6,-1),(5,8,-1),(5,8,6),(5,-6,6)],[(0,1,2,3)],gok)
prd,t,p=mat('perde','#fff6e6',.9,Transmission_Weight=.0);tr=nd(t,'ShaderNodeBsdfTranslucent');tr.inputs[0].default_value=lin('#fff1da');mxs=nd(t,'ShaderNodeMixShader');mxs.inputs[0].default_value=.55;ou=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0];t.links.new(p.outputs[0],mxs.inputs[1]);t.links.new(tr.outputs[0],mxs.inputs[2]);t.links.new(mxs.outputs[0],ou.inputs[0])
for y0,y1 in((-.55,.22),(1.62,2.12)):
    n=160;v=[];
    for i in range(n+1):
        a=i/n;dx=.035*math.sin(a*2*math.pi*9)+.012*math.sin(a*41+1)
        for z in(.04,1.2,2.6):v.append((PX-.1+dx*(1.15-.25*z/2.6),y0+(y1-y0)*a,z))
    nesne('perde',v,[(i*3+j,(i+1)*3+j,(i+1)*3+j+1,i*3+j+1) for i in range(n) for j in(0,1)],prd,1)
kutu('korn',(PX-.13,PX-.07),(-.7,2.13),(2.6,2.63),tah,.01)
# --- yatak
kutu('kasa',(-.95,.95),(-.36,2.06),(.12,.30),tah,.02);[kutu('ayk',(x-.04,x+.04),(y-.04,y+.04),(0,.13),tah,.01) for x in(-.85,.85) for y in(-.26,1.95)]
kutu('basl',(-.98,.98),(2.05,2.12),(.1,1.12),tah,.025);kutu('silte',(-.9,.9),(-.30,2.04),(.28,ZY),car,.06,6);kutu('hali',(-2.,2.1),(-1.6,1.2),(.0,.018),hal,.008)
def kirisik(x,y,k=1):   # keskin kat + yumusak dalga
    q=lambda a,b,c:noise.noise(Vector((a,b,c)));w=.25*q(x*2,y*2,9)
    return k*(q(x*3.1+.6*y,y*1.5,1)*.022+(1-abs(q(x*4.2+2.2*y+w,y*1.6-x,5))*2.2)**3*.020+(1-abs(q(x*7-3*y+w*3,y*4+x,7))*2.4)**3*.009+q(x*13,y*8,9)*.004)
def yastik(x,y,z,ex,dn):
    n=24;v=[];f=[]
    for s in(1,-1):
        for i in range(n+1):
            for j in range(n+1):
                a,b=i/n*2-1,j/n*2-1;h=(max(0,1-a**4)*max(0,1-b**4))**.55;k=1-.06*(a*a*b*b);v.append((a*.34*k,b*.22*k,s*.085*h+.004*math.sin(a*7+b*5)*h))
    m_=(n+1)**2
    for q in(0,m_):f+=[(q+i*(n+1)+j,q+(i+1)*(n+1)+j,q+(i+1)*(n+1)+j+1,q+i*(n+1)+j+1)[::1 if q==0 else -1] for i in range(n) for j in range(n)]
    o=nesne('yastik',v,f,yas,1);o.location=(x,y,z);o.rotation_euler=(math.radians(ex),0,math.radians(dn))
yastik(-.44,1.80,.72,38,3);yastik(.44,1.80,.72,38,-4);yastik(-.40,1.58,.67,24,-5)
# --- komodin, lamba, zilli saat
KX,KY,KZ=-1.30,1.78,.60;kutu('kom',(KX-.27,KX+.27),(KY-.24,KY+.24),(.16,KZ),tah,.015);kutu('cek',(KX-.24,KX+.24),(KY-.25,KY-.235),(.38,KZ-.03),tah,.006);[kutu('ka',(x-.02,x+.02),(y-.02,y+.02),(0,.17),tah,.005) for x in(KX-.22,KX+.22) for y in(KY-.19,KY+.19)]
ser_=mat('lser','#f3ebdf',.25,Coat_Weight=.5)[0];abj,t,p=mat('abajur','#ffeccb',.9,Emission_Color=lin('#ffcf8a'),Emission_Strength=1.1)
torna('lamba',[(.0001,0),(.055,0),(.06,.01),(.045,.03),(.062,.09),(.05,.15),(.015,.19),(.012,.25),(.0001,.25)],ser_,2,48).location=(KX+.13,KY+.10,KZ);torna('abajur',[(.12,.22),(.085,.40)],abj,0,64).location=(KX+.13,KY+.10,KZ)
if CEK=='saat':
    grn=mat('saatg','#1c7a48',.25,Metallic=.0,Coat_Weight=.8,Coat_Roughness=.05)[0];prc=mat('pirinc','#e0ad55',.18,Metallic=1.)[0];kdr=mat('kad','#fffaf0',.5)[0];syh=mat('syh','#1d1f22',.4)[0];kir=mat('kir','#f04a10',.4)[0]
    kok=bpy.data.objects.new('saat',None);S.collection.objects.link(kok);P=[]
    def tor(ad,pr,m,yer=(0,0,0),rot=(math.pi/2,0,0),sub=2):o=torna(ad,pr,m,sub,64);o.location=yer;o.rotation_euler=rot;P.append(o);return o
    R=.062;cz=.088
    tor('govde',[(.0001,-.022),(R-.012,-.022),(R,-.012),(R,.02),(R-.002,.023)],grn,(0,0,cz));tor('cember',[(R-.006,.020),(R+.003,.018),(R+.004,.024),(R-.001,.028),(R-.007,.024)],prc,(0,0,cz));tor('kad',[(.0001,.0195),(R-.005,.0195)],kdr,(0,0,cz),sub=0)
    def cub(ad,r0,r1,w,a,y,m):o=kutu(ad,(-w/2,w/2),(-.0008,.0008),(r0,r1),m,.0004,2);o.location=(0,y,cz);o.rotation_euler=(0,a,0);P.append(o)
    for i in range(60):cub('cz',.0505 if i%5 else .046,.054,.0008 if i%5 else .0024,math.radians(i*6),-.0205,syh)
    cub('saat7',-.006,.029,.005,math.radians(210),-.0222,syh);cub('dak',-.008,.044,.0034,0,-.0234,syh);cub('alr',-.004,.034,.0016,math.radians(210),-.0215,kir);tor('gbk',[(.0001,.026),(.004,.026),(.004,.02)],prc,(0,0,cz),sub=0)
    for s in(-1,1):
        a=math.radians(33*s);q=Vector((math.sin(a),0,math.cos(a)));tor('zil',[(.033,0),(.0325,.006),(.027,.018),(.015,.026),(.0001,.028)],prc,Vector((0,0,cz))+q*(R+.010),(0,a,0));tor('zil2',[(.003,-.02),(.003,.03),(.005,.03),(.005,.034),(.0001,.035)],prc,Vector((0,0,cz))+q*(R+.010),(0,a,0),0)
        a=math.radians(145*s);q=Vector((math.sin(a),0,math.cos(a)));tor('ayk',[(.005,-.004),(.0055,.015),(.007,.026),(.0001,.029)],prc,Vector((0,0,cz))+q*(R-.002),(0,a,0),1)
    tok=kutu('tokmak',(-.0014,.0014),(-.0014,.0014),(R-.01,R+.036),prc,.0006,2);tok.location=(0,0,cz);P.append(tok);bs=torna('tokb',[(.0001,-.007),(.007,-.005),(.008,0),(.007,.005),(.0001,.007)],prc,2,32);bs.location=(0,0,R+.036);bs.parent=tok
    for q in((-.030,R+.034),(.030,R+.034)):pass
    v=[];n=24
    kul=[(R+.052)*Vector((math.sin(b),0,math.cos(b))) for b in[math.radians(-22+44*i/n) for i in range(n+1)]]
    cu=bpy.data.curves.new('kulp','CURVE');cu.dimensions='3D';cu.bevel_depth=.0024;cu.bevel_resolution=6;sp=cu.splines.new('POLY');yol=[Vector((math.sin(math.radians(-24)),0,math.cos(math.radians(-24))))*(R-.002)]+kul+[Vector((math.sin(math.radians(24)),0,math.cos(math.radians(24))))*(R-.002)];sp.points.add(len(yol)-1)
    for a,b in zip(sp.points,yol):a.co=(*b,1)
    cu.materials.append(prc);ko=bpy.data.objects.new('kulp',cu);S.collection.objects.link(ko);ko.location=(0,0,cz);P.append(ko)
    for o in P:o.parent=kok
    SY=Vector((KX-.06,KY-.12,KZ-.0145));kok.location=SY;kok.rotation_euler=(0,0,math.radians(10))
    def karele(f):   # 0 durgun; 1..4 titreme dongusu
        k=[0,1,-.3,-1,.4][f%5];kok.rotation_euler=(0,math.radians(3.2*k),math.radians(10+1.2*k));kok.location=SY+Vector((.0016*k,0,.0022*abs(k)));tok.rotation_euler=(0,math.radians(9*(1 if k>0 else -1) if f else 0),0)
else:
    giy='giysi_b' if CEK=='otur' else 'giysi'
    with bpy.data.libraries.load(KI+f'/{giy}.blend') as (a,b_):b_.objects=[x for x in a.objects if x in('vucut','sweat') or 'rig' in x.lower() or x.startswith('Human')]
    ob={o.name:o for o in b_.objects if o};rig=[o for o in ob.values() if o.type=='ARMATURE'][0];vu,sw=ob['vucut'],ob['sweat']
    for o in(rig,vu,sw):S.collection.objects.link(o)
    rig.hide_render=True;KUM=np.load(KI+('/kumas_b.npy' if CEK=='otur' else '/kumas.npy'));kok=bpy.data.objects.new('kok',None);S.collection.objects.link(kok)
    for o in(rig,vu,sw):o.parent=kok;o.matrix_parent_inverse=Matrix()
    sw.modifiers.clear();yu=sw.modifiers.new('y','SMOOTH');yu.factor=.5;yu.iterations=5;ss=sw.modifiers.new('s','SUBSURF');ss.levels=ss.render_levels=2
    for m in list(vu.modifiers):
        if m.type!='ARMATURE':vu.modifiers.remove(m)
    ss=vu.modifiers.new('s','SUBSURF');ss.levels=ss.render_levels=1 if CEK=='otur' else 2
    _e=open(_d+'/esneme.py').read();eski=set(bpy.data.materials);exec(_e[_e.index('def bagla('):_e.index("bas=rig.pose.bones['head']")])
    for m in set(bpy.data.materials)-eski:   # olcek 25 -> 1
        for n in m.node_tree.nodes:
            if n.type=='BUMP':n.inputs['Distance'].default_value/=25
            if n.type=='BSDF_PRINCIPLED':n.inputs['Subsurface Scale'].default_value/=25
    bas=rig.pose.bones['head']
    if CEK=='otur':
        nx,ny=230,240;X_=np.linspace(-.93,.42,nx);Y_=np.linspace(-.28,1.62,ny);vv=[]   # acilmis yorgan
        for x in X_:
            for y in Y_:
                k=max(0,(x-.0)/.42);e=min(1,(.42-x)/.06);vv.append((x+.05*math.sin(y*5+1)*k+.02*math.sin(y*13)*k,y,ZY+.03+kirisik(x,y,1.05)+.075*math.sin(math.pi*min(1,k))*(1+.6*noise.noise(Vector((y*3,2,2))))-.02*(1-e)))
        yr=nesne('yorg',vv,[(a*ny+b,(a+1)*ny+b,(a+1)*ny+b+1,a*ny+b+1) for a in range(nx-1) for b in range(ny-1)],yor);so=yr.modifiers.new('kal','SOLIDIFY');so.thickness=.034;so.offset=1
        def karele(f):   # 0..: f/30 sn. otur+dogrul 0-1.3, dur 1.3-2.1, kalk 2.1-3.4
            t=f/30;y_=lambda a,b:(lambda q:q*q*(3-2*q))(max(0,min(1,(t-a)/(b-a))));S.frame_set(40)
            for me_f in(0,):me.vertices.foreach_set('co',KUM[4]);me.update()
            e=26*(1-y_(0,1.35))+30*(y_(1.95,2.5)-y_(2.45,3.35));z=-.335+.335*y_(2.25,3.4);x=1.06+.10*y_(2.0,2.9)
            pv=Vector((0,.02,.93));kok.matrix_world=Matrix.Translation((x,.92,z))@Matrix.Rotation(math.radians(90),4,'Z')@Matrix.Translation(pv)@Matrix.Rotation(math.radians(e),4,'X')@Matrix.Translation(-pv);bpy.context.view_layer.update();ho.matrix_world=kok.matrix_world@bas.matrix@bas.bone.matrix_local.inverted()
            cam.rotation_euler=(Vector((1.2,.94,1.06+.60*y_(1.85,3.0)))-cam.location).to_track_quat('-Z','Y').to_euler()   # kamera onunla kalkar: hep belden yukarisi
    else:
        sw.hide_render=ho.hide_render=True;rig.animation_data_clear()
        for q in vu.data.polygons:q.material_index=0
        def yon(pb,R):
            b0=pb.matrix.to_translation();pb.matrix=Matrix.Translation(b0)@(R@pb.bone.matrix_local.to_quaternion()).to_matrix().to_4x4();bpy.context.view_layer.update()
        for pb in rig.pose.bones:pb.rotation_mode='QUATERNION';pb.matrix_basis=Matrix()
        print([b.name for b in rig.data.bones if 'foot' in b.name or 'leg' in b.name or 'toe1-1' in b.name])
        # pijama pacasi (govdenin ustu ve kollar gorunmez: yorgan altinda)
        import bmesh
        bm=bmesh.new();bm.from_mesh(vu.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>.95 or abs(v.co.x)>.26],context='VERTS');bm.to_mesh(vu.data);bm.free()
        paj=kumas('pijama','#27324d',.85);pj=vu.copy();pj.data=vu.data.copy();S.collection.objects.link(pj);bm=bmesh.new();bm.from_mesh(pj.data)
        bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,.135),plane_no=(0,0,1),clear_inner=True);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,1.0),plane_no=(0,0,1),clear_outer=True);bmesh.ops.delete(bm,geom=[v for v in bm.verts if abs(v.co.x)>.26],context='VERTS');bm.normal_update()
        for v in bm.verts:v.co+=v.normal*(.007+.010*max(0,1-abs(v.co.z-.13)/.2))
        bm.to_mesh(pj.data);bm.free();pj.data.materials.clear();pj.data.materials.append(paj)
        for q in pj.data.polygons:q.material_index=0
        so=pj.modifiers.new('k','SOLIDIFY');so.thickness=.004
        def poz(f):
            a=2*math.pi*f/TUR
            for s,L in((1,'.L'),(-1,'.R')):
                R=Quaternion((0,0,1),math.radians(s*9))@Quaternion((0,1,0),math.radians(s*5.5))
                if f==KL[0]:yon(rig.pose.bones['upperleg01'+L],R)
                yon(rig.pose.bones['foot'+L],R@Quaternion((0,0,1),math.radians(21*math.sin(a)))@Quaternion((1,0,0),math.radians(24+19*math.cos(a))))
        poz(KL[0]);kok.matrix_world=Matrix.Translation((0,0,ZY+.062))@Matrix.Rotation(math.radians(-90),4,'X');bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
        e=vu.evaluated_get(dg);q=[e.matrix_world@v.co for v in e.data.vertices];mn=min(p.z for p in q if p.y<.3);print('topuk',mn,'parmak',max(p.z for p in q if p.y<.3),min(p.y for p in q));kok.location.z-=mn-ZY+.004
        # yorgan: bacaklarin ustune gerilmis yukseklik alani + kirisiklar (kumas simulasyonu cok yavasti)
        from mathutils.bvhtree import BVHTree
        dg=bpy.context.evaluated_depsgraph_get();bv=BVHTree.FromObject(pj,dg);tw=pj.matrix_world;ti=tw.inverted();nx,ny=280,190;X_=np.linspace(-1.0,1.0,nx);Y_=np.linspace(.215,1.62,ny);H=np.full((nx,ny),ZY+.012)
        for a in range(0,nx,2):
            for b in range(0,ny,2):
                h=bv.ray_cast(ti@Vector((X_[a],Y_[b],2)),(ti.to_3x3()@Vector((0,0,-1))).normalized())
                if h[0]:H[a:a+2,b:b+2]=max(H[a,b],(tw@h[0]).z+.014)
        def bl(q,n,ek):
            for _ in range(n):
                r=np.concatenate([q[:1],q,q[-1:]],0) if ek==0 else np.concatenate([q[:,:1],q,q[:,-1:]],1);q=(r[:-2]+2*r[1:-1]+r[2:])/4 if ek==0 else (r[:,:-2]+2*r[:,1:-1]+r[:,2:])/4
            return q
        G=H.copy()
        for n_ in(260,140,70,30,10):G=np.maximum(bl(bl(G,n_,0),n_//2,1),H)
        G=np.maximum(bl(bl(G,14,0),14,1),H-.004);XX,YY=np.meshgrid(X_,Y_,indexing='ij')
        kr=np.array([[kirisik(x,y) for y in Y_] for x in X_]);G=G+kr+.012
        ks=np.clip((np.abs(XX)-.86)/.14,0,1);G-=.42*ks**2.2;XX=np.where(np.abs(XX)>.86,np.sign(XX)*(.86+.09*np.sin(ks*math.pi/2)),XX);YY=YY+.022*np.sin(XX*6+1)*np.clip((.5-YY)/.3,0,1)+.01*np.sin(XX*17)*np.clip((.4-YY)/.2,0,1)
        yr=nesne('yorg',np.stack([XX,YY,G],-1).reshape(-1,3).tolist(),[(a*ny+b,(a+1)*ny+b,(a+1)*ny+b+1,a*ny+b+1) for a in range(nx-1) for b in range(ny-1)],yor);so=yr.modifiers.new('kal','SOLIDIFY');so.thickness=.034;so.offset=1;b=yr.modifiers.new('b','BEVEL');b.width=.017;b.segments=4;b.limit_method='ANGLE';b.angle_limit=math.radians(60)
        karele=poz
# --- isik
gn=bpy.data.lights.new('gunes','SUN');gn.energy=3.6;gn.angle=.05;gn.color=(1,.80,.55);go=bpy.data.objects.new('gunes',gn);S.collection.objects.link(go);go.rotation_euler=Vector((-1,.18 if CEK!='saat' else .12,-.42)).to_track_quat('-Z','Y').to_euler()
alan((PX-.2,.9,1.6),(0,.6,.7),1.9,1.6,42,(1,.93,.82));alan((-1.6,-2.4,2.3),(0,.4,.6),2.2,1.6,38,(1,.95,.88))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.9,.78,1);w.node_tree.nodes['Background'].inputs[1].default_value=.35
c=bpy.data.cameras.new('k');cam=bpy.data.objects.new('k',c);S.collection.objects.link(cam);S.camera=cam;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.clip_start=.01
yer,hed,c.lens,c.dof.focus_distance,c.dof.aperture_fstop={'saat':((KX-.17,KY-.80,KZ+.17),(KX-.035,KY-.1,KZ+.10),58,.68,3.2),'ayak':((.12,-.86,1.10),(.0,.07,.665),52,1.02,3.5),'ayak2':((-.62,-.52,.86),(.02,.05,.645),46,.80,3.),'otur':((-2.2,.25,1.62),(1.2,.94,1.02),58,3.3,3.2)}[CEK]
cam.location=yer;cam.rotation_euler=(Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES';y=S.cycles;y.device='CPU';y.samples=ORN;y.use_adaptive_sampling=True;y.adaptive_threshold=.04;y.use_denoising=True;y.denoiser='OPENIMAGEDENOISE';y.denoising_prefilter='FAST';y.max_bounces=5;y.diffuse_bounces=3;y.glossy_bounces=2;y.transparent_max_bounces=4;y.caustics_reflective=y.caustics_refractive=False
S.render.resolution_x=GEN;S.render.resolution_y=GEN*16//9;S.render.use_persistent_data=True;S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
if os.environ.get('MASKE'):   # yalniz karakter beyaz, gerisi siyah: ara kareleri temiz birlestirmek icin
    ak_={m.name for o in S.objects if o.name in('vucut','sweat','sac') for m in o.data.materials if m}
    for m in bpy.data.materials:
        if not m.use_nodes:continue
        t=m.node_tree;t.nodes.clear();e_=t.nodes.new('ShaderNodeEmission');b=float(m.name in ak_);e_.inputs[0].default_value=(b,b,b,1);t.links.new(e_.outputs[0],t.nodes.new('ShaderNodeOutputMaterial').inputs[0])
    for o in list(S.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o,do_unlink=True)
    w.node_tree.nodes['Background'].inputs[1].default_value=0;y.max_bounces=0;y.use_denoising=False;y.use_adaptive_sampling=False;S.view_settings.look='None';S.view_settings.view_transform='Raw'
for f in KL:karele(f);S.render.filepath=f'{OUT}/k_{f:04d}.png';bpy.ops.render.render(write_still=True)
