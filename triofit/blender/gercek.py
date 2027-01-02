"""GERCEKCI gorunum (Zihin bolumu): fotografla taranmis CC0 modeller ve dokular (Poly Haven), gercek olcek, aksam isigi, alan derinligi.
PH=<indirilen klasor: m/<model>/<model>.gltf, t/<doku>_{d,r,n}.jpg> CEK=kurabiye|dolap|yakin|kase (0-5: azalir)|kirinti|cay|tabak|sabah python gercek.py <cikti> <genislik> <ornek> <kareler>"""
import bpy,bmesh,sys,os,math,random,glob
from mathutils import Vector,Matrix,noise
OUT,GEN,ORN=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);KL=[int(q) for q in sys.argv[4].split(',')];SAH=os.environ['CEK'];PH=os.environ['PH'];os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;yum=lambda x:(lambda q:q*q*(3-2*q))(min(1,max(0,x)))
lin=lambda h:tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(1,3,5))+(1,)
def koy(d,ad='o'):o=bpy.data.objects.new(ad,d);S.collection.objects.link(o);return o
def mat(ad,renk,r=.5,**k):
    m=bpy.data.materials.new(ad);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=lin(renk);p.inputs['Roughness'].default_value=r
    for a,b in k.items():p.inputs[a.replace('_',' ')].default_value=b
    return m
def doku(ad,ol,koyu=1.,kab=1.,don=0):   # kutu izdusumlu gercek doku (metre basina 1/ol)
    m=bpy.data.materials.new(ad);m.use_nodes=True;t=m.node_tree;N,L=t.nodes,t.links;p=N['Principled BSDF'];c=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/ol,)*3;mp.inputs['Rotation'].default_value=(0,0,don);L.new(c.outputs['Object'],mp.inputs[0]);T={}
    for k in 'drn':
        i=N.new('ShaderNodeTexImage');i.image=bpy.data.images.load(f'{PH}/t/{ad}_{k}.jpg');i.projection='BOX';i.projection_blend=.2;L.new(mp.outputs[0],i.inputs[0]);T[k]=i
        if k!='d':i.image.colorspace_settings.name='Non-Color'
    h=N.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=koyu;L.new(T['d'].outputs[0],h.inputs['Color']);L.new(h.outputs[0],p.inputs['Base Color']);q=N.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=kab;L.new(T['r'].outputs[0],q.inputs[0]);L.new(q.outputs[0],p.inputs['Roughness']);n=N.new('ShaderNodeNormalMap');L.new(T['n'].outputs[0],n.inputs['Color']);n.inputs['Strength'].default_value=.8;L.new(n.outputs[0],p.inputs['Normal']);return m
def kutu(x,y,z,m,r=.003,sg=3):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);[setattr(v,'co',Vector((x[0]+(v.co.x+.5)*(x[1]-x[0]),y[0]+(v.co.y+.5)*(y[1]-y[0]),z[0]+(v.co.z+.5)*(z[1]-z[0])))) for v in bm.verts];d=bpy.data.meshes.new('k');bm.to_mesh(d);bm.free();d.materials.append(m);o=koy(d)
    if r:b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=sg;[setattr(q,'use_smooth',True) for q in d.polygons];w=o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def model(ad,yer=(0,0,0),yaw=0,ol=1.,sec=None,ana=(0,0,0)):   # sec: dosyadaki parca adlari
    b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{PH}/m/{ad}/{ad}.gltf');k=koy(None,ad)
    for o in set(bpy.data.objects)-b-{k}:
        if sec and o.name.split('.')[0] not in sec:bpy.data.objects.remove(o,do_unlink=True);continue
        if sec:o.location=(0,0,sec[o.name.split('.')[0]])
        o.parent=k
    k.location=yer;k.rotation_euler=(0,0,yaw);k.scale=(ol,)*3;return k
def isik(tur,yer,hed,guc,renk,boy=.3):
    l=bpy.data.lights.new('i',tur);l.energy=guc;l.color=renk
    if tur=='AREA':l.size=boy
    elif tur=='POINT':l.shadow_soft_size=boy
    o=koy(l);o.location=yer;o.rotation_euler=(Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def kurabiye(sd=0,lokma=(),r=.044,h=.0125,cip=15):   # gercekci: catlak, kizarmis kenar, erimis parcalar
    rn=random.Random(sd);k=koy(None,'kb');NA,NR=300,96;ofs=Vector((sd*3.7,sd*1.3,0))
    def kenar(a):
        R=r*(1+.045*noise.noise(Vector((math.cos(a)*1.3,math.sin(a)*1.3,sd)))+.018*noise.noise(Vector((math.cos(a)*5,math.sin(a)*5,sd+9))));w=0;d=Vector((math.cos(a),math.sin(a)))
        for x,y,q in lokma:
            c=Vector((x*r,y*r));q=q*r*(1+.10*noise.noise(Vector((a*14,sd,2)))+.05*noise.noise(Vector((a*45,sd,5))));b=d.dot(c);D=b*b-c.length_squared+q*q
            if D>0 and b>0 and b-math.sqrt(D)<R:R=max(.001,b-math.sqrt(D));w=1
        return R,w
    E=[kenar(2*math.pi*i/NA) for i in range(NA)];V=[];F=[];KE=[];IC=[]
    def ust(x,y,q,w):
        p=Vector((x,y,0))/r+ofs;f,_=noise.voronoi(p*3.1+Vector((noise.noise(p*4),noise.noise(p*4+Vector((5,0,0))),0))*.35);c=min(1,(f[1]-f[0])*6);z=h*(.62+.38*(1-(math.hypot(x,y)/r)**4))+.0013*noise.noise(p*5)+.0006*noise.noise(p*14)+.00035*noise.noise(p*36)-.0016*(1-c)**2*(noise.noise(p*1.7)>-.15);return z
    for j in range(NR+1):
        for i,(R,w) in enumerate(E):
            q=j/NR;a=2*math.pi*i/NA;x,y=R*q*math.cos(a),R*q*math.sin(a);z=ust(x,y,q,w);e=0 if w else max(0,(q-.90)/.10);z=z*(1-.62*(1-math.sqrt(max(0,1-e*e))));V.append((x,y,z));KE.append(0 if w else q**6);IC.append(0)
    nb=12
    for j in range(1,nb+1):   # yan yuz + taban
        for i,(R,w) in enumerate(E):
            a=2*math.pi*i/NA;q=j/nb;x0,y0,z0=V[NR*NA+i];z=z0*(1-q);g=.0011*noise.noise(Vector((math.cos(a)*30,math.sin(a)*30,q*6+sd))) if w else .0008*math.sin(math.pi*q)+.0004*noise.noise(Vector((math.cos(a)*22,math.sin(a)*22,q*4)));V.append((x0+g*math.cos(a),y0+g*math.sin(a),z));KE.append(0 if w else 1);IC.append(w)
    T=NR+nb;F=[(j*NA+i,j*NA+(i+1)%NA,(j+1)*NA+(i+1)%NA,(j+1)*NA+i) for j in range(T) for i in range(NA)];F=[f[::-1] for f in F];F.append(tuple(T*NA+i for i in range(NA)))
    d=bpy.data.meshes.new('kr');d.from_pydata(V,[],F);d.update();[setattr(p,'use_smooth',True) for p in d.polygons]
    for ad,L in(('kenar',KE),('ic',IC)):at=d.attributes.new(ad,'FLOAT','POINT');at.data.foreach_set('value',[float(q) for q in L])
    m=bpy.data.materials.get('kurab')
    if not m:
        m=mat('kurab','#c48a4e',.72,Subsurface_Weight=.10,Subsurface_Scale=.003);t=m.node_tree;N,L=t.nodes,t.links;p=N['Principled BSDF'];c=N.new('ShaderNodeTexCoord')
        def gur(s,det=6):n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=det;L.new(c.outputs['Object'],n.inputs['Vector']);return n
        def kar(f,a,b):x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(f,x.inputs[0]);[L.new(q,x.inputs[i]) if hasattr(q,'links') else setattr(x.inputs[i],'default_value',lin(q)) for i,q in((6,a),(7,b))];return x.outputs[2]
        def esik(o,a,b):x=N.new('ShaderNodeMapRange');L.new(o,x.inputs[0]);x.inputs[1].default_value=a;x.inputs[2].default_value=b;return x.outputs[0]
        def at(n):x=N.new('ShaderNodeAttribute');x.attribute_name=n;return x.outputs['Fac']
        r1=kar(esik(gur(70).outputs[0],.35,.68),'#d6a467','#b87a3d');r2=kar(esik(gur(420,3).outputs[0],.56,.70),r1,'#94592a');r3=kar(at('kenar'),r2,'#8a5024');r4=kar(at('ic'),r3,'#d9ab70');L.new(r4,p.inputs['Base Color']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.0009;L.new(gur(650,8).outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal'])
    d.materials.append(m);o=koy(d);o.parent=k;cm=bpy.data.materials.get('ciko') or mat('ciko','#3b1d10',.48,Specular_IOR_Level=.35);P=[]
    for _ in range(400):
        if len(P)>=cip:break
        a=rn.uniform(0,6.283);u=r*.84*math.sqrt(rn.random());x,y=u*math.cos(a),u*math.sin(a);g=rn.uniform(.0034,.0066)
        if any(math.hypot(x-X,y-Y)<(g+G)*1.15 for X,Y,G in P) or any(math.hypot(x-X*r,y-Y*r)<q*r+g*.7 for X,Y,q in lokma):continue
        P.append((x,y,g));bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=g);s=rn.uniform(0,90)
        for v in bm.verts:
            c=v.co.normalized();v.co*=1+.42*noise.noise(c*1.5+Vector((s,0,0)))+.14*noise.noise(c*4+Vector((s,0,0)));v.co.z*=.42
        c=bpy.data.meshes.new('c');bm.to_mesh(c);bm.free();c.materials.append(cm);[setattr(p,'use_smooth',True) for p in c.polygons];c=koy(c);c.parent=k;c.location=(x,y,ust(x,y,0,0)-.0006);c.rotation_euler=(0,0,rn.uniform(0,6))
    return k
def kirinti(n,x,y,z,sd=3):
    rn=random.Random(sd);m=bpy.data.materials.get('kurab') or kurabiye().children[0].data.materials[0]
    for _ in range(n):
        g=rn.uniform(.0006,.0021);bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=2,radius=g);s=rn.uniform(0,99);[setattr(v,'co',v.co*(1+.7*noise.noise(v.co/g*1.4+Vector((s,0,0))))) for v in bm.verts];d=bpy.data.meshes.new('kt');bm.to_mesh(d);bm.free();d.materials.append(m);o=koy(d);o.location=(rn.gauss(*x),rn.gauss(*y),z+g*.6)
W=S.world or bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;bg=W.node_tree.nodes['Background'];SON=lambda f:None
if SAH=='kurabiye':
    kutu((-1.2,1.2),(-.5,.42),(-.04,0),doku('wood_table_001',1.1,1.05,.95),.004);kutu((-3,3),(1.5,1.6),(-1,2.5),doku('plastered_wall',1.5,.34),0)
    T=model('tea_set_01',(0,0,0),.3,1.02,{'tea_set_01_plate_large_circular_03':0});C=model('tea_set_01',(.155,.185,0),-.7,1.,{'tea_set_01_saucer_circular_03':0,'tea_set_01_cup_small_02':.006})
    cy=mat('cay','#5a1c06',.05);bpy.ops.mesh.primitive_circle_add(vertices=48,radius=.040,fill_type='NGON',location=(.155,.185,.056));o=bpy.context.object;o.data.materials.append(cy)
    a=kurabiye(1);a.location=(-.024,.028,.008);a.rotation_euler=(.02,.03,.4);b=kurabiye(2);b.location=(.036,.020,.0135);b.rotation_euler=(-.06,-.13,2.);c=kurabiye(5,((.30,.98,.46),(.86,.66,.44)),.046);c.location=(-.002,-.010,.028);c.rotation_euler=(.50,.03,.05);kirinti(26,(.045,.030),(-.045,.016),.0065);kirinti(22,(.06,.05),(-.135,.022),0,8)
    isik('AREA',(-.55,.35,.62),(0,0,.02),15,(1,.74,.48),.26);isik('AREA',(.7,-.5,.8),(0,0,.02),5.5,(.72,.80,1),.8);isik('POINT',(-.62,1.2,.55),(0,0,0),9,(1,.62,.32),.06)
    for x,y,z,g in((-.34,1.25,.16,.045),(.34,1.3,.10,.028),(.20,1.32,.22,.020),(-.08,1.35,.27,.022),(.05,1.33,.05,.018),(-.20,1.3,.02,.02)):   # arkada bulanik sicak isiklar
        bpy.ops.mesh.primitive_uv_sphere_add(radius=g,location=(x,y,z));o=bpy.context.object;o.data.materials.append(mat('bk','#ffb060',.5,Emission_Color=lin('#ff9a45'),Emission_Strength=9))
    bg.inputs[0].default_value=(.10,.12,.2,1);bg.inputs[1].default_value=.35;yer,hed,lens,od,fs=(.02,-.47,.185),(.006,.02,.046),60,(.004,-.02,.04),2.8
elif SAH in('yakin','kase','kirinti','cay','tabak','sabah'):
    GUN=SAH=='sabah';kutu((-1.2,1.2),(-.5,.42 if not GUN else .6),(-.04,0),doku('wood_table_001',1.1,1.05 if not GUN else 1.5,.95),.004);kutu((-3,3),(1.5,1.6),(-1,2.5),doku('plastered_wall',1.5,.34 if not GUN else 1.1),0)
    buyuk=lambda x,y,z=0,a=.3,o=1.02:model('tea_set_01',(x,y,z),a,o,{'tea_set_01_plate_large_circular_03':0})
    def fincan(x,y,a=-.7,dol=True):
        model('tea_set_01',(x,y,0),a,1.,{'tea_set_01_saucer_circular_03':0,'tea_set_01_cup_small_02':.006})
        if dol:bpy.ops.mesh.primitive_circle_add(vertices=48,radius=.040,fill_type='NGON',location=(x,y,.056));bpy.context.object.data.materials.append(bpy.data.materials.get('cay') or mat('cay','#5a1c06',.05))
    if not GUN:
        isik('AREA',(-.55,.35,.62),(0,0,.02),15,(1,.74,.48),.26);isik('AREA',(.7,-.5,.8),(0,0,.02),5.5,(.72,.80,1),.8);isik('POINT',(-.62,1.2,.55),(0,0,0),9,(1,.62,.32),.06);bg.inputs[0].default_value=(.10,.12,.2,1);bg.inputs[1].default_value=.35
        for x,y,z,g in((-.34,1.25,.16,.045),(.34,1.3,.10,.028),(.20,1.32,.22,.020),(-.08,1.35,.27,.022),(-.20,1.3,.02,.02)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=g,location=(x,y,z));bpy.context.object.data.materials.append(bpy.data.materials.get('bk') or mat('bk','#ffb060',.5,Emission_Color=lin('#ff9a45'),Emission_Strength=9))
    if SAH=='yakin':
        buyuk(0,0);c=kurabiye(5,((.30,.98,.46),(.86,.66,.44)),cip=15);c.location=(-.002,-.010,.010);c.rotation_euler=(.10,.03,.05);b=kurabiye(2,cip=15);b.location=(-.055,.052,.0085);kirinti(34,(.034,.014),(.030,.012),.0065);yer,hed,lens,od,fs=(.10,-.21,.135),(.004,.004,.012),62,(.016,.014,.018),4.
    elif SAH=='kase':
        model('wooden_bowl_01',(0,.02,0),.4,.62);L=[]
        for i,(x,y,z,rx,ry,rz) in enumerate(((-.030,.040,.030,.10,.25,0),(.034,.034,.031,.15,-.25,1),(.002,-.018,.034,-.20,.0,2),(-.024,.016,.046,.35,.22,3),(.030,.008,.048,.30,-.28,4),(.0,.040,.062,.50,.0,5))):k=kurabiye(i+1,cip=15);k.location=(x,y,z);k.rotation_euler=(rx,ry,rz);L.append(k)
        kirinti(30,(.0,.075),(-.125,.022),0,8);fincan(.20,.22)
        def SON(f):
            for i,k in enumerate(L):[setattr(q,'hide_render',i>=len(L)-f) for q in k.children]
        yer,hed,lens,od,fs=(.02,-.44,.34),(.004,.012,.035),58,(0,-.02,.05),3.2
    elif SAH=='kirinti':
        kurabiye(1).location=(9,9,0);buyuk(0,0);kirinti(60,(0,.034),(-.004,.026),.0065);kirinti(26,(.07,.05),(-.135,.02),0,8);fincan(.155,.185,dol=False);yer,hed,lens,od,fs=(.02,-.46,.23),(.006,.012,.025),58,(0,-.01,.008),2.8
    elif SAH=='cay':
        fincan(-.01,.0,.5);kurabiye(4,cip=15).location=(.135,.075,.0);kirinti(12,(.11,.03),(.0,.02),0,4);yer,hed,lens,od,fs=(-.06,-.42,.17),(.012,.02,.045),58,(-.01,-.03,.06),2.6
    elif SAH=='tabak':
        buyuk(0,0,0,.3,1.15);fincan(.18,.20);yer,hed,lens,od,fs=(.0,-.44,.30),(.006,.012,.055),54,(0,-.02,.01),3.5
    else:
        model('wooden_bowl_01',(-.02,.05,0),.4,.80);[model('food_apple_01',(x,y,z),a,.95) for x,y,z,a in((-.07,.03,.022,0),(.015,.0,.022,2),(-.03,.09,.026,4))];[model('lemon',(x,y,z),a) for x,y,z,a in((.045,.075,.072,1),(-.015,.045,.112,2.4))];model('food_pomegranate_01',(.165,-.045,0),.5);model('metal_jug',(-.20,.24,0),.6,.9);buyuk(.19,.20,0,.3,1.);model('croissant',(.19,.20,.030),.4)
        g=bpy.data.lights.new('g','SUN');g.energy=4.6;g.angle=.02;g.color=(1,.90,.74);o=koy(g);o.rotation_euler=Vector((.75,.28,-.52)).to_track_quat('-Z','Y').to_euler();isik('AREA',(.7,-.8,.9),(0,0,.05),6,(.80,.88,1),1.);bg.inputs[0].default_value=(.75,.86,1,1);bg.inputs[1].default_value=.75;yer,hed,lens,od,fs=(.03,-.72,.34),(.0,.05,.09),56,(0,0,.06),3.2
elif SAH=='dolap':
    kutu((-4,4),(.75,.85),(-.1,3.2),doku('plastered_wall',2.2,.5),0);kutu((-4,4),(-6,.8),(-.1,0),doku('dark_wooden_planks',2.4,.6,.7),0)
    g=mat('gv','#d5d7d8',.32,Metallic=.55,Coat_Weight=.2);b=mat('ic','#f1f3f2',.35);cam=mat('cam','#dff0ee',.04,Transmission_Weight=.92,IOR=1.45);cer=mat('mt','#b9bcc0',.22,Metallic=1.);H,Wd=1.82,.33
    for q in(((-Wd,-Wd+.035),(0,.66),(.05,H)),((Wd-.035,Wd),(0,.66),(.05,H)),((-Wd,Wd),(0,.66),(H-.04,H)),((-Wd,Wd),(0,.66),(.05,.10)),((-Wd,Wd),(.60,.66),(.05,H))):kutu(*q,g,.006)
    for q in(((-Wd+.035,-Wd+.045),(.01,.6),(.1,H-.04)),((Wd-.045,Wd-.035),(.01,.6),(.1,H-.04)),((-Wd+.04,Wd-.04),(.585,.60),(.1,H-.04)),((-Wd+.04,Wd-.04),(.01,.6),(H-.055,H-.04)),((-Wd+.04,Wd-.04),(.01,.6),(.1,.115))):kutu(*q,b,.003)
    lm=mat('led','#ffffff',.5,Emission_Color=lin('#fff1d6'),Emission_Strength=26);kutu((-.16,.16),(.12,.16),(H-.062,H-.056),lm,.001)
    RF=(.42,.74,1.05,1.36)
    for z in RF:kutu((-Wd+.046,Wd-.046),(.05,.58),(z,z+.006),cam,.001);kutu((-Wd+.046,Wd-.046),(.042,.052),(z-.006,z+.012),b,.002)
    ck=mat('ck','#e6f0f2',.12,Transmission_Weight=.55,IOR=1.3)
    for z0,z1 in((.13,.39),):kutu((-Wd+.055,Wd-.055),(.06,.075),(z0,z1),ck,.008);kutu((-Wd+.10,Wd-.10),(.045,.06),(z1-.04,z1-.02),b,.004)
    model('strawberry_chocolate_cake',(-.02,.24,RF[2]+.022),.6);model('tea_set_01',(-.02,.24,RF[2]+.006),0,1.45,{'tea_set_01_plate_large_circular_03':0});model('carrot_cake',(-.08,.28,RF[1]+.008),.2,.95);model('metal_jug',(.18,.33,RF[1]+.006),.8,.8);model('croissant',(-.13,.20,RF[3]+.03),.5);model('croissant',(-.02,.27,RF[3]+.03),-.4)
    [model('lemon',(.12+x,.28+y,RF[3]+z),a) for x,y,z,a in((-.02,-.04,.052,1),(.06,.01,.052,2),(.02,.07,.052,.4))];[model('food_apple_01',(x,.20+y,RF[0]+.006),a,.95) for x,y,a in((-.20,.02,0),(-.10,-.04,1.4),(.0,.03,2.7),(-.15,.13,4))];[model('food_pomegranate_01',(x,.24,RF[0]+.006),a) for x,a in((.12,0),(.215,2))];[model('food_apple_01',(x,.16,.13),a) for x,a in((-.18,1),(-.07,2),(.04,3),(.15,4))]
    KP=koy(None,'kp');KP.location=(Wd,-.005,0)
    def s(o):o.parent=KP;return o
    s(kutu((-2*Wd,0),(-.065,-.012),(.05,H),g,.01));s(kutu((-2*Wd+.02,-.02),(-.013,.005),(.08,H-.03),b,.006));s(kutu((-2*Wd+.035,-2*Wd+.055),(-.115,-.095),(.75,1.25),cer,.008));[s(kutu((-2*Wd+.038,-2*Wd+.052),(-.10,-.06),(z,z+.02),cer,.003)) for z in(.78,1.20)]
    for z in(.35,.80,1.22):s(kutu((-2*Wd+.05,-.05),(.10,.108),(z,z+.09),ck,.004));s(kutu((-2*Wd+.05,-.05),(.004,.108),(z,z+.008),b,.003))
    for x0,x1 in((-2.4,-Wd-.03),(Wd+.03,2.4)):kutu((x0,x1),(.02,.72),(.08,.86),mat('dl','#2c3440',.45),.004);kutu((x0,x1),(-.01,.74),(.86,.90),doku('wood_table_001',1.4,.45,.7),.003)
    for i in range(3):kutu((-Wd-.03-.62*(i+1)+.004,-Wd-.03-.62*i-.004),(0,.03),(.10,.84),bpy.data.materials['dl'],.004)
    I1=isik('AREA',(0,-.02,1.05),(0,-2,.7),0,(1,.88,.68),.5);I1.data.shape='RECTANGLE';I1.data.size_y=1.4;I2=isik('POINT',(0,.16,H-.10),(0,0,0),0,(1,.92,.78),.05);I3=[isik('POINT',(x,.075,z),(0,0,0),0,(1,.93,.82),.04) for z in(.68,1.00,1.31) for x in(-.2,.2)];isik('AREA',(-2.6,-2.6,2.3),(0,.3,.9),16,(.42,.56,1),1.2)
    def SON(f):a=yum(f/14);KP.rotation_euler=(0,0,math.radians(124*a));I1.data.energy=9*a;I2.data.energy=5*min(1,a*4);[setattr(q.data,'energy',.95*min(1,a*4)) for q in I3]
    bg.inputs[0].default_value=(.10,.16,.35,1);bg.inputs[1].default_value=.10;yer,hed,lens,od,fs=(-.42,-2.75,1.32),(.08,.1,.99),50,(0,.1,1.05),3.2
c=bpy.data.cameras.new('k');K=koy(c);K.location=yer;K.rotation_euler=(Vector(hed)-Vector(yer)).to_track_quat('-Z','Y').to_euler();c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;c.dof.use_dof=True;c.dof.focus_distance=(Vector(od)-Vector(yer)).length;c.dof.aperture_fstop=fs;c.clip_start=.01;S.camera=K
S.render.engine='CYCLES';C_=S.cycles;C_.device='CPU';C_.samples=ORN;C_.use_adaptive_sampling=True;C_.adaptive_threshold=.03;C_.use_denoising=True;C_.denoiser='OPENIMAGEDENOISE';C_.max_bounces=7;C_.glossy_bounces=3;C_.transmission_bounces=5;C_.sample_clamp_indirect=4;C_.caustics_reflective=C_.caustics_refractive=False
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.resolution_x,S.render.resolution_y=GEN,GEN*16//9;S.render.use_persistent_data=True
for f in KL:SON(f);S.render.filepath=f'{OUT}/k_{f:04d}.png';bpy.ops.render.render(write_still=True)
