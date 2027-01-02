"""TrioFit24 metal logo (altin/gumus, arkadan isikli). python3 metal3d.py <cikti.png> <boy> <ornek> [tam|isaret] [yeni|ilk|uc] [duvar rengi] [yaprak rengi]   (ilk = ekibin kendi logosu: halter T + yaprak + beyin)"""
import sys,math,numpy as np,bpy
from mathutils import Vector
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
O,W,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);MOD=sys.argv[4] if len(sys.argv)>4 else 'tam';ILK=len(sys.argv)>5 and sys.argv[5]=='ilk';UC=len(sys.argv)>5 and sys.argv[5]=='uc';DUV=sys.argv[6] if len(sys.argv)>6 else '24322b';YP=sys.argv[7] if len(sys.argv)>7 else '4fbf6b'
F1='/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf';F2='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
pah=lambda g,c:g.buffer(-c,join_style=2).buffer(c,join_style=3)      # dis koseleri pahla
ser=lambda P,w:LineString(P).buffer(w/2,cap_style=2,join_style=2,mitre_limit=9)
bez=lambda a,b,c,d,n=30:[tuple((1-t)**3*np.array(a)+3*(1-t)**2*t*np.array(b)+3*(1-t)*t*t*np.array(c)+t**3*np.array(d)) for t in np.linspace(0,1,n)]
# ZIHIN: kivrimli yol (meander), T'nin sag yarisi
w=.17;zihin=pah(ser([(.13,-.50),(.13,.645),(.905,.645),(.905,.035),(.45,.035),(.45,.335),(.635,.335)],w),.035)
# BESLENME: yaprak, T'nin sol yarisi; damar kesikleri
yap=Polygon([(-.045,-.50),(-.045,.73),(-1.0,.73)]+bez((-1.0,.73),(-1.0,.12),(-.66,-.05),(-.215,-.05))[1:]+[(-.215,-.50)])
kes=[ser(bez((-.215,.03),(-.36,.24),(-.52,.40),(-.80,.575)),.050),ser([(-.335,.205),(-.64,.165)],.036),ser([(-.335,.205),(-.33,.50)],.036),ser([(-.52,.375),(-.79,.345)],.036),ser([(-.52,.375),(-.535,.57)],.036)]
yaprak=yap.difference(unary_union(kes))
# FIT: agirlik plakalari
tr=lambda a,y0,y1,e=.05:Polygon([(-a,y1),(a,y1),(a-e,y0),(-a+e,y0)])
ag1,ag2,ag3=tr(.46,-.70,-.57),tr(.345,-.85,-.74),tr(.20,-.97,-.89,.06)
# ekibin ilk logosu (1000'lik cizim olcusunden)
c_=lambda x,y:((x-500)/330,(473-y)/330);yv=lambda x0,y0,x1,y1,q:box(*c_(x0,y1),*c_(x1,y0)).buffer(-q).buffer(q)
iT=unary_union([box(*c_(334,324),*c_(666,248)),yv(458,260,542,760,.05)]);iH=unary_union([yv(192,221,248,351,.055),yv(262,186,330,386,.06),yv(670,186,738,386,.06),yv(752,221,808,351,.055)])
iY=Polygon([c_(*q) for q in bez((222,432),(340,432),(432,520),(424,690))+bez((424,690),(292,704),(206,590),(222,432))[1:-1]]).difference(LineString([c_(*q) for q in bez((276,492),(330,536),(368,590),(390,655))]).buffer(.029))
BY=[[9.5,2],[9.84,2.02],[10.18,2.09],[10.5,2.21],[10.81,2.37],[11.09,2.57],[11.34,2.8],[11.55,3.07],[11.73,3.37],[11.86,3.68],[11.95,4.01],[12,4.36],[12,4.7],[12,5.04],[12,5.39],[12,5.73],[12,6.08],[12,6.42],[12,6.76],[12,7.11],[12,7.45],[12,7.8],[12,8.14],[12,8.48],[12,8.83],[12,9.17],[12,9.51],[12,9.86],[12,10.2],[12,10.55],[12,10.89],[12,11.23],[12,11.58],[12,11.92],[12,12.27],[12,12.61],[12,12.95],[12,13.3],[12,13.64],[12,13.99],[12,14.33],[12,14.67],[12,15.02],[12,15.36],[12,15.71],[12,16.05],[12,16.39],[12,16.74],[12,17.08],[12,17.43],[12,17.77],[12,18.11],[12,18.46],[12,18.8],[12,19.15],[12,19.49],[11.98,19.83],[11.91,20.17],[11.79,20.49],[11.63,20.8],[11.44,21.08],[11.2,21.33],[10.93,21.54],[10.64,21.72],[10.32,21.86],[9.99,21.95],[9.65,21.99],[9.31,21.99],[8.97,21.94],[8.64,21.84],[8.32,21.7],[8.03,21.52],[7.77,21.3],[7.54,21.04],[7.34,20.76],[7.19,20.45],[7.08,20.13],[6.89,19.97],[6.55,20],[6.2,19.98],[5.87,19.92],[5.54,19.81],[5.23,19.66],[4.95,19.46],[4.69,19.23],[4.47,18.97],[4.29,18.68],[4.15,18.36],[4.05,18.03],[4,17.69],[4,17.35],[4.05,17.01],[3.9,16.8],[3.59,16.65],[3.29,16.47],[3.02,16.26],[2.78,16.02],[2.56,15.75],[2.38,15.46],[2.23,15.15],[2.11,14.83],[2.04,14.49],[2,14.15],[2,13.81],[2.05,13.47],[2.13,13.13],[2.24,12.81],[2.4,12.5],[2.59,12.22],[2.81,11.95],[3.06,11.72],[3.33,11.51],[3.63,11.33],[3.59,11.12],[3.39,10.84],[3.22,10.54],[3.1,10.22],[3.03,9.88],[3,9.54],[3.02,9.2],[3.08,8.86],[3.19,8.54],[3.35,8.23],[3.54,7.95],[3.77,7.69],[4.04,7.47],[4.33,7.29],[4.64,7.15],[4.97,7.06],[5.02,6.79],[5,6.44],[5.03,6.1],[5.11,5.77],[5.23,5.45],[5.4,5.15],[5.6,4.87],[5.84,4.62],[6.12,4.42],[6.41,4.25],[6.73,4.12],[7.05,4.01],[7.14,3.68],[7.27,3.36],[7.45,3.07],[7.66,2.8],[7.91,2.57],[8.19,2.37],[8.5,2.21],[8.82,2.09],[9.16,2.02]];b_=lambda P,a:[c_(553+(24.0-x+.75 if a else x-.75)*11.6,424+y*11.6) for x,y in P]
KI=[bez((5.9,9.6),(7.4,9.4),(8.5,10.1),(8.8,11.5)),bez((6.1,15.6),(7.4,16.1),(8.7,15.7),(9.4,14.6)),bez((8.7,5.9),(8.9,6.9),(9.6,7.5),(10.6,7.6))]
iB=unary_union([Polygon(b_(BY,a)).buffer(0).difference(unary_union([LineString(b_(q,a)).buffer(.019) for q in KI])) for a in(0,1)])
# uc bicimden T (sade.js A) + ic ayrinti: yaprak damari, labirent, agirlik plakalari
d_=lambda x,y:((x-500)/318,(513-y)/318);yy_=lambda cx,cy,q,a,b,n=40:[d_(cx+q*math.cos(t),cy+q*math.sin(t)) for t in np.radians(np.linspace(a,b,n))]
uY=Polygon([d_(192,205)]+yy_(312,377,172,-90,0)+[d_(484,497)]+yy_(364,325,172,90,180))
SL=lambda P,w:LineString([d_(*q) for q in P]).buffer(w/318/2)
uY=uY.difference(unary_union([SL([(520,533),(262,275)],17),SL([(412,425),(412,318)],13),SL([(412,425),(305,425)],13),SL([(345,358),(345,268)],13),SL([(345,358),(255,358)],13)]))
YL=lambda q,a,b:LineString(yy_(662,351,q,a,b,90)).buffer(.024);IS=lambda t,q1,q2:LineString([d_(662+q*math.cos(math.radians(t)),351+q*math.sin(math.radians(t))) for q in(q1,q2)]).buffer(.024)
uD=Polygon(yy_(662,351,146,0,360,160)).difference(unary_union([YL(112,-75,255),YL(72,105,435),IS(90,112,150),IS(-90,72,112),Polygon(yy_(662,351,30,0,360,60))]))   # labirent: giristen merkeze
pl_=lambda x0,y0,x1,y1,q=.045:box(*d_(x0,y1),*d_(x1,y0)).buffer(-q).buffer(q)
kb=Polygon(yy_(500,722,142,0,360,160)).intersection(box(*d_(300,842),*d_(700,500)))   # girya: govde + kulp, T'nin govdesi
kl=Polygon([d_(392,529),d_(608,529),d_(634,565),d_(590,680),d_(410,680),d_(366,565)]).buffer(-.04).buffer(.04);ki=Polygon([d_(428,569),d_(572,569),d_(584,582),d_(560,622),d_(440,622),d_(416,582)]).buffer(-.02).buffer(.02)
uB=unary_union([kb,kl]).buffer(.02).buffer(-.04).buffer(.02).difference(ki)
from shapely import affinity
if UC:   # giryanin uzerine 24 (gercek agirlik boyu + isim)
    from fontTools.ttLib import TTFont;from fontTools.pens.recordingPen import DecomposingRecordingPen
    tf=TTFont(F1);gs=tf.getGlyphSet();cm=tf.getBestCmap();em=tf['head'].unitsPerEm;x0=0;say=[]
    for ch in '24':
        pn=DecomposingRecordingPen(gs);gs[cm[ord(ch)]].draw(pn);R=[];cur=None
        for op,ar in pn.value:
            if op=='moveTo':R.append([ar[0]]);cur=ar[0]
            elif op=='lineTo':R[-1].append(ar[0]);cur=ar[0]
            elif op=='curveTo':R[-1]+=bez(cur,*ar);cur=ar[-1]
            elif op=='qCurveTo':
                pts=list(ar)
                for i in range(len(pts)-1):
                    c0=pts[i];e0=pts[-1] if i==len(pts)-2 else ((c0[0]+pts[i+1][0])/2,(c0[1]+pts[i+1][1])/2)
                    R[-1]+=[tuple((1-t)**2*cur[j]+2*t*(1-t)*c0[j]+t*t*e0[j] for j in(0,1)) for t in np.linspace(.1,1,10)];cur=e0
        g=Polygon()
        for q in R:g=g.symmetric_difference(Polygon(q).buffer(0))
        say.append(affinity.translate(g,x0,0));x0+=gs[cm[ord(ch)]].width*.97
    say=unary_union(say);b_=say.bounds;f_=104/318/(b_[3]-b_[1]);say=affinity.scale(say,f_,f_,origin=(0,0));b_=say.bounds;mx,my=d_(500,733)
    uB=uB.difference(affinity.translate(say,mx-(b_[0]+b_[2])/2,my-(b_[1]+b_[3])/2).buffer(.004))
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;lin=lambda c:[((int(c[i:i+2],16)/255+.055)/1.055)**2.4 for i in(0,2,4)]
def metal(ad,c,ro,koyu=.24):
    m=bpy.data.materials.new(ad);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(c),1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=ro
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=5;mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(5,260,20);g=t.nodes.new('ShaderNodeTexCoord');bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.10;bu.inputs['Distance'].default_value=.01
    t.links.new(g.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector']);t.links.new(n.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
    ge=t.nodes.new('ShaderNodeNewGeometry');m2=t.nodes.new('ShaderNodeMapping');m2.inputs['Rotation'].default_value=(0,0,math.radians(-52));m2.inputs['Location'].default_value=(.18,0,0);wv=t.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=.36;wv.inputs['Distortion'].default_value=0;cr=t.nodes.new('ShaderNodeValToRGB');L_=lin(c)   # capraz isik gecisi
    cr.color_ramp.elements[0].color=(*[q*koyu for q in L_],1);cr.color_ramp.elements[1].color=(*[min(1,q*1.12) for q in L_],1);cr.color_ramp.elements[0].position=.05;cr.color_ramp.elements[1].position=.80
    t.links.new(ge.outputs['Position'],m2.inputs[0]);t.links.new(m2.outputs[0],wv.inputs['Vector']);t.links.new(wv.outputs[1],cr.inputs[0]);t.links.new(cr.outputs[0],b.inputs['Base Color']);return m
CAN=DUV!='24322b'   # canli zeminde metal daha parlak, hale daha kisik
ALT,GUM=(metal('altin','ffc81e',.20,.24),metal('gumus','ffffff',.20,.28)) if CAN else (metal('altin','eeb145',.20),metal('gumus','dfe3e6',.20))
def isikm(c,g):
    m=bpy.data.materials.new('i');m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=g;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
DUZ=metal('duz','e4e7e9',.3,.95);HAL=isikm((1,.78,.42),5) if CAN else isikm((1,.50,.16),15)
Z=.10   # duvardan uzaklik
def levha(g,m,dx,dy,s,ex=.055,bv=.012,hal=True):
    for kat in((0,1) if hal else (0,)):
        cu=bpy.data.curves.new('c','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';gg=g if not kat else g.buffer(-.022,join_style=2)
        for po in(gg.geoms if hasattr(gg,'geoms') else [gg]):
            for h in[po.exterior,*po.interiors]:
                P=list(h.coords)[:-1]
                if len(P)<3:continue
                sp=cu.splines.new('POLY');sp.points.add(len(P)-1);sp.use_cyclic_u=True
                for q,(x,y) in zip(sp.points,P):q.co=(x,y,0,1)
        if kat:cu.extrude=.004
        else:cu.extrude=ex;cu.bevel_depth=bv;cu.bevel_resolution=3;cu.offset=-bv
        cu.materials.append(HAL if kat else m);o=bpy.data.objects.new('o',cu);sc.collection.objects.link(o);o.scale=(s,)*3;o.location=(dx,dy,Z+ex*s if not kat else Z-.035)
def yazi(t,f,m,x,y,b,ara,ex,hiza='LEFT',hal=True,bv=.006):
    fo=bpy.data.fonts.load(f);r=None
    for kat in((0,1) if hal else (0,)):
        cu=bpy.data.curves.new('t','FONT');cu.font=fo;cu.body=t;cu.size=b;cu.space_character=ara;cu.align_x=hiza
        if kat:cu.extrude=.003;cu.offset=-.008
        else:cu.extrude=ex;cu.bevel_depth=bv;cu.bevel_resolution=2;cu.offset=-bv*.6
        cu.materials.append(HAL if kat else m);o=bpy.data.objects.new('t',cu);sc.collection.objects.link(o);o.location=(x,y,(Z+ex) if not kat else Z-.03)
        if not kat:bpy.context.view_layer.update();r=o.dimensions.x
    return r
tam=MOD=='tam';s=.66 if tam else 1.0;dy=(.43 if ILK or UC else .50) if tam else (0 if ILK or UC else .12)
YSL=metal('yesil',YP if YP!='g' else 'ffffff',.22,.34 if YP=='4fbf6b' else .5)
for g,m in(((iT,GUM),(iH,ALT),(iY,YSL),(iB,ALT)) if ILK else ((uY,GUM if YP=='g' else YSL),(uD,ALT),(uB,GUM)) if UC else ((yaprak,GUM),(zihin,ALT),(ag1,GUM),(ag2,ALT),(ag3,GUM))):levha(g,m,0,dy,s)
if tam:
    a=yazi('TrioFit',F1,GUM,0,-5,.52,1.0,.045,hal=False);b=yazi('24',F1,ALT,0,-5,.52,1.0,.045,hal=False);to=a+b+.035;x=-to/2
    yazi('TrioFit',F1,GUM,x,-.60,.52,1.0,.045);yazi('24',F1,ALT,x+a+.035,-.60,.52,1.0,.045)
    yazi('BESLENME  ·  SPOR  ·  ZİHİN',F2,DUZ,0,-.84,.118,1.22,.012,'CENTER',hal=False,bv=.0015)
# duvar: ince siva dokusu, koyu yesil
bpy.ops.mesh.primitive_plane_add(size=14);d=bpy.context.object;m=bpy.data.materials.new('duvar');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(DUV),1);b.inputs['Roughness'].default_value=.62
n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=26;n.inputs['Detail'].default_value=12;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.16;bu.inputs['Distance'].default_value=.03;t.links.new(n.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal']);d.data.materials.append(m)
def isik(p,h,b,e,r=(1,1,1),tip='AREA'):
    l=bpy.data.lights.new('l',tip);l.energy=e;l.color=r
    if tip=='AREA':l.size=b
    else:l.spot_size=math.radians(b);l.spot_blend=1;l.shadow_soft_size=.25
    o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler()
isik((0,3.1,2.0),(0,.2,0),62,120,(1,.90,.74),'SPOT');isik((-2.6,1.8,4.2),(0,0,0),1.5,46,(1,.96,.9));isik((2.8,-.6,4.4),(0,0,0),1.2,16,(.85,1,.93))
# metalin yansittigi studyo perdesi: duvari aydinlatmaz
bpy.ops.mesh.primitive_plane_add(size=9,location=(0,1.2,8.5),rotation=(math.radians(170),0,0));q=bpy.context.object;q.visible_diffuse=False;q.visible_camera=False
m=bpy.data.materials.new('perde');m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=2.6 if CAN else 1.25;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);tc=t.nodes.new('ShaderNodeTexCoord');ma=t.nodes.new('ShaderNodeMapping');ma.inputs['Rotation'].default_value=(0,0,math.radians(38));wv=t.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=1.15;wv.inputs['Distortion'].default_value=.8;cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.05,.05,.05,1);cr.color_ramp.elements[1].color=(1,.97,.9,1)
t.links.new(tc.outputs['Generated'],ma.inputs[0]);t.links.new(ma.outputs[0],wv.inputs[0]);t.links.new(wv.outputs[1],cr.inputs[0]);t.links.new(cr.outputs[0],e.inputs[0]);q.data.materials.append(m)
wd=bpy.data.worlds.new('w');wd.use_nodes=True;t=wd.node_tree;b=t.nodes['Background'];tc=t.nodes.new('ShaderNodeTexCoord');gr=t.nodes.new('ShaderNodeTexGradient');ma=t.nodes.new('ShaderNodeMapping');ma.inputs['Rotation'].default_value=(0,0,math.radians(-60));cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.01,.015,.012,1);cr.color_ramp.elements[1].color=(.55,.55,.5,1);t.links.new(tc.outputs['Generated'],ma.inputs[0]);t.links.new(ma.outputs[0],gr.inputs[0]);t.links.new(gr.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],b.inputs[0]);b.inputs[1].default_value=.35;sc.world=wd
c=bpy.data.cameras.new('c');c.lens=88 if tam else 70;k=bpy.data.objects.new('c',c);k.location=(0,-.30,6.2);k.rotation_euler=(math.radians(3.0 if tam else 2.8),0,0);sc.collection.objects.link(k);sc.camera=k
sc.render.engine='CYCLES';sc.cycles.samples=SP;sc.cycles.use_denoising=True;sc.render.resolution_x=sc.render.resolution_y=W;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35;sc.render.filepath=O
bpy.ops.render.render(write_still=True)
