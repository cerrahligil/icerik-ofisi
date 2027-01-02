"""Mutfakta arkadan gorunen, kollarini yukari uzatip esneyen 3D karakter (SAHNE=6). kahve.py -> mutfak.py -> bu dosya.
KISI=<klasor>: insan_poz.py ve insan_sac.py ciktilari (giysi.blend, kumas.npy, sac.npz). Karakter kendi modelimiz: MPFB (CC0) govde, kumas simulasyonu, tel tel sac."""
import numpy as np
from mathutils import Matrix,Quaternion
KI=os.environ['KISI'];BEK=os.environ.get('BEKLE');EKL='_b' if BEK else '';ON=36;OLC=25.
if not BEK:sil('akis')
with bpy.data.libraries.load(KI+f'/giysi{EKL}.blend') as (a,b_):b_.objects=[x for x in a.objects if x in('vucut','sweat') or 'rig' in x.lower() or x.startswith('Human')]
ob={o.name:o for o in b_.objects if o};rig=[o for o in ob.values() if o.type=='ARMATURE'][0];vu,sw=ob['vucut'],ob['sweat']
for o in(rig,vu,sw):S.collection.objects.link(o)
rig.hide_render=True;KUM=np.load(KI+f'/kumas{EKL}.npy')
YER=Matrix.Translation((-9.4 if BEK else -7.6,-10.2,-23.9))@Matrix.Rotation(math.radians(180-14),4,'Z')@Matrix.Scale(OLC,4)
kok=bpy.data.objects.new('kok',None);S.collection.objects.link(kok);kok.matrix_world=YER
for o in(rig,vu,sw):
    o.parent=kok;o.matrix_parent_inverse=Matrix()
sw.modifiers.clear();yu=sw.modifiers.new('y','SMOOTH');yu.factor=.5;yu.iterations=5;ss=sw.modifiers.new('s','SUBSURF');ss.levels=ss.render_levels=2
for m in list(vu.modifiers):
    if m.type not in('ARMATURE',):vu.modifiers.remove(m)
ss=vu.modifiers.new('s','SUBSURF');ss.levels=ss.render_levels=1
def bagla(t,p,bm):t.links.new(bm.outputs[0],p.inputs['Normal'])
# ten
ten,t,p=mat('ten','#e2ab8b',.45,Subsurface_Weight=.12,Subsurface_Scale=.5);p.inputs['Subsurface Radius'].default_value=(1.,.35,.2)
ir=nd(t,'ShaderNodeTexImage');ir.image=bpy.data.images.load(KI+'/ten.png');t.links.new(ir.outputs[0],p.inputs['Base Color'])
tayt,t,p=mat('tayt','#1c2438',.62,Sheen_Weight=.3)
vu.data.materials.clear();vu.data.materials.append(ten);vu.data.materials.append(tayt)
for q in vu.data.polygons:
    q.use_smooth=True;c_=q.center;q.material_index=1 if c_.z<1.02 and abs(c_.x)<.26 else 0
# polar kumas: tuylu yuzey + manset, etek ve yakada fitil
kum,t,p=mat('polar','#a98bc9',.92,Sheen_Weight=.7,Sheen_Roughness=.45);p.inputs['Sheen Tint'].default_value=lin('#e6d8f5')
me=sw.data;at=me.color_attributes.new('fitil','FLOAT_COLOR','POINT');rs=me.attributes.new('dinlen','FLOAT_VECTOR','POINT')
wr=np.array((.427,-.163,.98));el=np.array((.315,-.025,1.102));kd=(wr-el)/np.linalg.norm(wr-el)
for i,v in enumerate(me.vertices):
    x,y,z=v.co;k=(np.array((abs(x),y,z))-el)@kd/np.linalg.norm(wr-el) if abs(x)>.24 else 0
    f_=1. if k>.80 or (abs(x)<.24 and z<.865) or(abs(x)<.12 and z>1.375) else 0.;at.data[i].color=(f_,f_,f_,1);rs.data[i].vector=(math.atan2(y,x)*.2 if abs(x)<.24 else math.atan2(y+.12*k,z-1.1+.12*k)*.05,z if abs(x)<.24 else k*.2,0)
a_=nd(t,'ShaderNodeAttribute',attribute_name='fitil');rr=nd(t,'ShaderNodeAttribute',attribute_name='dinlen')
wv=nd(t,'ShaderNodeTexWave',Scale=48.,wave_type='BANDS',bands_direction='X');t.links.new(rr.outputs['Vector'],wv.inputs['Vector'])
b1=nd(t,'ShaderNodeBump',Distance=.10);t.links.new(a_.outputs['Fac'],b1.inputs['Strength']);t.links.new(wv.outputs['Fac'],b1.inputs['Height'])
tc=nd(t,'ShaderNodeTexCoord');n1=nd(t,'ShaderNodeTexNoise',Scale=11.,Detail=6.,Roughness=.7);t.links.new(tc.outputs['Object'],n1.inputs['Vector']);n1.inputs['Scale'].default_value=260.
b2=nd(t,'ShaderNodeBump',Strength=.35,Distance=.05);t.links.new(n1.outputs[0],b2.inputs['Height']);t.links.new(b1.outputs[0],b2.inputs['Normal']);bagla(t,p,b2)
me.materials.clear();me.materials.append(kum)
for q in me.polygons:q.use_smooth=True
so=sw.modifiers.new('kal','SOLIDIFY');so.thickness=.004;so.offset=-1
# sac telleri
z_=np.load(KI+'/sac.npz');SK=z_['k'];n_,m_,_=SK.shape
hc=bpy.data.hair_curves.new('sac');hc.add_curves([m_]*n_);hc.position_data.foreach_set('vector',SK.reshape(-1).astype('f'))
rd=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');u=np.linspace(0,1,m_);R_=np.where(z_['t'][:,None]==0,.00042*(1-.25*u),.00040*(1-.5*np.abs(2*u-1)**4));rd.data.foreach_set('value',R_.reshape(-1).astype('f'))
hm=bpy.data.materials.new('sac');hm.use_nodes=True;t=hm.node_tree;t.nodes.clear();ou=nd(t,'ShaderNodeOutputMaterial');hb=nd(t,'ShaderNodeBsdfHairPrincipled');hb.parametrization='COLOR'
ci=nd(t,'ShaderNodeHairInfo');rp=rampa(t,(.0,'#4a2c17'),(.45,'#684224'),(.8,'#875930'),(1.,'#a87646'));t.links.new(ci.outputs['Random'],rp.inputs[0]);t.links.new(rp.outputs[0],hb.inputs['Color']);hb.inputs['Roughness'].default_value=.32;hb.inputs['Radial Roughness'].default_value=.4;t.links.new(hb.outputs[0],ou.inputs[0])
hc.materials.append(hm);ho=bpy.data.objects.new('sac',hc);S.collection.objects.link(ho);S.render.hair_type='STRIP' if hasattr(S.render,'hair_type') else None
# sacli deri koyu: seyrek yerlerden ten gozukmesin
sd,t,p=mat('sacdibi','#3b2212',.7);vu.data.materials.append(sd);gi=vu.vertex_groups['scalp'].index;sc={v.index for v in vu.data.vertices for g_ in v.groups if g_.group==gi and g_.weight>.3}
for q in vu.data.polygons:
    if all(i in sc for i in q.vertices):q.material_index=2
bas=rig.pose.bones['head']
def karele(f):   # f: 1..107
    S.frame_set(f);bpy.context.view_layer.update()
    me.vertices.foreach_set('co',KUM[min(f-1,len(KUM)-1)]);me.update()
    ho.matrix_world=YER@bas.matrix@bas.bone.matrix_local.inverted()
# rig animasyonu ON kare once basliyor
ac=rig.animation_data
if ac and ac.action:
    tr=ac.nla_tracks.new();st=tr.strips.new('a',1,ac.action);ac.action=None;st.action_frame_start=1;st.frame_start=1-(ON-1);st.frame_end=st.frame_start+(st.action_frame_end-1);st.extrapolation='HOLD'
for v,l_ in zip(du.data.vertices,du.data.uv_layers[0].data):
    if v.co.z>30:v.co.z=70;l_.uv=(l_.uv[0],70)
# isik + kamera (mutfagin pencere isigi karaktere cok yakin: uzaga alinir)
for o in S.objects:
    if o.type=='LIGHT' and o.location.x<-14:o.location=(-30,-14,20);o.rotation_euler=(Vector((-4,0,6))-o.location).to_track_quat('-Z','Y').to_euler();o.data.energy=8800;o.visible_glossy=False
alan((-17,-22,24),(-7,-10,8),12,14,3000,(1,.95,.88));alan((9,-25,12),(-6,-10,5),8,8,1300,(1,.9,.8))
for q in [o for o in S.objects if o.type=='LIGHT'][-2:]:q.visible_glossy=False;q.data.specular_factor=.6
cam.animation_data_clear();c.shift_y=0;c.lens=50;od.location=(-7.6,-10.2,8);c.dof.aperture_fstop=1.6
for fr,(loc,hed) in zip((1,114),(((-5.6,-60,14.),(-6.3,0,13.6)),((-5.3,-55.5,13.),(-6.1,0,12.8)))) if BEK else zip((1,107),(((-4.4,-62,15.5),(-5.6,0,15.2)),((-4.9,-57,15.),(-5.9,0,14.4)))):
    cam.location=loc;cam.rotation_euler=(Vector(hed)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=fr);cam.keyframe_insert('rotation_euler',frame=fr)
