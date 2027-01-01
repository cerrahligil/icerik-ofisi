"""TrioFit24 metal logo (altin/gumus, arkadan isikli). python3 metal3d.py <cikti.png> <boy> <ornek> [tam|isaret]"""
import sys,math,numpy as np,bpy
from mathutils import Vector
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
O,W,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);MOD=sys.argv[4] if len(sys.argv)>4 else 'tam'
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
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;lin=lambda c:[((int(c[i:i+2],16)/255+.055)/1.055)**2.4 for i in(0,2,4)]
def metal(ad,c,ro,koyu=.24):
    m=bpy.data.materials.new(ad);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(c),1);b.inputs['Metallic'].default_value=1;b.inputs['Roughness'].default_value=ro
    n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1;n.inputs['Detail'].default_value=5;mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(5,260,20);g=t.nodes.new('ShaderNodeTexCoord');bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.10;bu.inputs['Distance'].default_value=.01
    t.links.new(g.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs['Vector']);t.links.new(n.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal'])
    ge=t.nodes.new('ShaderNodeNewGeometry');m2=t.nodes.new('ShaderNodeMapping');m2.inputs['Rotation'].default_value=(0,0,math.radians(-52));m2.inputs['Location'].default_value=(.18,0,0);wv=t.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=.36;wv.inputs['Distortion'].default_value=0;cr=t.nodes.new('ShaderNodeValToRGB');L_=lin(c)   # capraz isik gecisi
    cr.color_ramp.elements[0].color=(*[q*koyu for q in L_],1);cr.color_ramp.elements[1].color=(*[min(1,q*1.12) for q in L_],1);cr.color_ramp.elements[0].position=.05;cr.color_ramp.elements[1].position=.80
    t.links.new(ge.outputs['Position'],m2.inputs[0]);t.links.new(m2.outputs[0],wv.inputs['Vector']);t.links.new(wv.outputs[1],cr.inputs[0]);t.links.new(cr.outputs[0],b.inputs['Base Color']);return m
ALT,GUM=metal('altin','eeb145',.20),metal('gumus','dfe3e6',.20)
def isikm(c,g):
    m=bpy.data.materials.new('i');m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);e.inputs[1].default_value=g;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
DUZ=metal('duz','e4e7e9',.3,.95);HAL=isikm((1,.50,.16),15)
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
tam=MOD=='tam';s=.66 if tam else 1.0;dy=.50 if tam else .12
for g,m in((yaprak,GUM),(zihin,ALT),(ag1,GUM),(ag2,ALT),(ag3,GUM)):levha(g,m,0,dy,s)
if tam:
    a=yazi('TrioFit',F1,GUM,0,-5,.52,1.0,.045,hal=False);b=yazi('24',F1,ALT,0,-5,.52,1.0,.045,hal=False);to=a+b+.035;x=-to/2
    yazi('TrioFit',F1,GUM,x,-.60,.52,1.0,.045);yazi('24',F1,ALT,x+a+.035,-.60,.52,1.0,.045)
    yazi('BESLENME  ·  SPOR  ·  ZİHİN',F2,DUZ,0,-.84,.118,1.22,.012,'CENTER',hal=False,bv=.0015)
# duvar: ince siva dokusu, koyu yesil
bpy.ops.mesh.primitive_plane_add(size=14);d=bpy.context.object;m=bpy.data.materials.new('duvar');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin('24322b'),1);b.inputs['Roughness'].default_value=.62
n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=26;n.inputs['Detail'].default_value=12;bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.16;bu.inputs['Distance'].default_value=.03;t.links.new(n.outputs[0],bu.inputs['Height']);t.links.new(bu.outputs[0],b.inputs['Normal']);d.data.materials.append(m)
def isik(p,h,b,e,r=(1,1,1),tip='AREA'):
    l=bpy.data.lights.new('l',tip);l.energy=e;l.color=r
    if tip=='AREA':l.size=b
    else:l.spot_size=math.radians(b);l.spot_blend=1;l.shadow_soft_size=.25
    o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(h)-Vector(p)).to_track_quat('-Z','Y').to_euler()
isik((0,3.1,2.0),(0,.2,0),62,120,(1,.90,.74),'SPOT');isik((-2.6,1.8,4.2),(0,0,0),1.5,46,(1,.96,.9));isik((2.8,-.6,4.4),(0,0,0),1.2,16,(.85,1,.93))
# metalin yansittigi studyo perdesi: duvari aydinlatmaz
bpy.ops.mesh.primitive_plane_add(size=9,location=(0,1.2,8.5),rotation=(math.radians(170),0,0));q=bpy.context.object;q.visible_diffuse=False;q.visible_camera=False
m=bpy.data.materials.new('perde');m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=1.25;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);tc=t.nodes.new('ShaderNodeTexCoord');ma=t.nodes.new('ShaderNodeMapping');ma.inputs['Rotation'].default_value=(0,0,math.radians(38));wv=t.nodes.new('ShaderNodeTexWave');wv.inputs['Scale'].default_value=1.15;wv.inputs['Distortion'].default_value=.8;cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.05,.05,.05,1);cr.color_ramp.elements[1].color=(1,.97,.9,1)
t.links.new(tc.outputs['Generated'],ma.inputs[0]);t.links.new(ma.outputs[0],wv.inputs[0]);t.links.new(wv.outputs[1],cr.inputs[0]);t.links.new(cr.outputs[0],e.inputs[0]);q.data.materials.append(m)
wd=bpy.data.worlds.new('w');wd.use_nodes=True;t=wd.node_tree;b=t.nodes['Background'];tc=t.nodes.new('ShaderNodeTexCoord');gr=t.nodes.new('ShaderNodeTexGradient');ma=t.nodes.new('ShaderNodeMapping');ma.inputs['Rotation'].default_value=(0,0,math.radians(-60));cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=(.01,.015,.012,1);cr.color_ramp.elements[1].color=(.55,.55,.5,1);t.links.new(tc.outputs['Generated'],ma.inputs[0]);t.links.new(ma.outputs[0],gr.inputs[0]);t.links.new(gr.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],b.inputs[0]);b.inputs[1].default_value=.35;sc.world=wd
c=bpy.data.cameras.new('c');c.lens=88 if tam else 70;k=bpy.data.objects.new('c',c);k.location=(0,-.30,6.2);k.rotation_euler=(math.radians(3.0 if tam else 2.8),0,0);sc.collection.objects.link(k);sc.camera=k
sc.render.engine='CYCLES';sc.cycles.samples=SP;sc.cycles.use_denoising=True;sc.render.resolution_x=sc.render.resolution_y=W;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.35;sc.render.filepath=O
bpy.ops.render.render(write_still=True)
