# karakter: poz + bol sweatshirt (kumas simulasyonu). Birim metre, yuzu -Y.  k2.py -> kis/giysi.blend
import os,bpy,bmesh,math,numpy as np,time,sys
from mathutils import Vector,Matrix,Quaternion
B='/tmp/claude-0/s/294400358625/scratchpad/bl/kis/';bpy.ops.wm.open_mainfile(filepath=B+'insan.blend')
S=bpy.context.scene;S.render.fps=30;ON=36;BEK=os.environ.get('BEKLE');N=ON+(114 if BEK else 107);S.frame_start=1;S.frame_end=N
b=[o for o in S.objects if o.type=='MESH'][0];rig=[o for o in S.objects if o.type=='ARMATURE'][0]
# sekil anahtarlarini uygula
if b.data.shape_keys:
    dg=bpy.context.evaluated_depsgraph_get();ms=[m.show_viewport for m in b.modifiers]
    for m in b.modifiers:m.show_viewport=False
    dg.update();co=np.empty(len(b.data.vertices)*3,'f');b.evaluated_get(dg).data.vertices.foreach_get('co',co) if len(b.evaluated_get(dg).data.vertices)==len(b.data.vertices) else print('UYARI')
    b.shape_key_clear();b.data.vertices.foreach_set('co',co)
    for m,v in zip(b.modifiers,ms):m.show_viewport=v
G={g.name:g.index for g in b.vertex_groups}
def grup(ad):i=G[ad];return {v.index for v in b.data.vertices for g in v.groups if g.group==i and g.weight>.3}
def parca(ad,sec):
    o=b.copy();o.data=b.data.copy();o.name=ad;S.collection.objects.link(o);bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table()
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in sec],context='VERTS');bm.to_mesh(o.data);bm.free()
    for m in list(o.modifiers):
        if m.type!='ARMATURE':o.modifiers.remove(m)
    return o
tay=grup('helper-tights');gov=grup('body');P=[v.co.copy() for v in b.data.vertices]
wr=Vector((.427,-.163,.98));el=Vector((.315,-.025,1.102));kd=(wr-el).normalized()
def kol(p):q=Vector((abs(p.x),p.y,p.z));return (q-el).dot(kd)/(wr-el).length if q.x>.24 else 0
def s1(p):return kol(p)<.97 and p.z>.80 and not(abs(p.x)<.24 and p.z>1.385) if abs(p.x)<.24 else kol(p)<.97
print('tayt z',min(P[i].z for i in tay),max(P[i].z for i in tay),len(tay))
sw=parca('sweat',{i for i in tay if s1(P[i])});print('sweat',len(sw.data.vertices))
def ak(o,f):
    bpy.context.view_layer.objects.active=o;[q.select_set(q==o) for q in S.objects];return f
# bollastir: normal boyunca sisir, duzlestir (vucut hatti kaybolsun)
bm=bmesh.new();bm.from_mesh(sw.data);kn=[v for v in bm.verts if v.is_boundary]
for _ in range(3):
    bm.normal_update()
    for v in bm.verts:
        k=kol(v.co);m_=.014 if k<=0 else .017*(1-.7*max(0,min(1,(k-.6)/.37)))
        if v.co.z>1.33 and abs(v.co.x)<.1:m_*=.35
        v.co+=v.normal*m_
    for _ in range(4):bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
# govde kesiti elips: bol, beli belli etmeyen kesim; etek lastikte hafif toplanir
for v in bm.verts:
    q=v.co
    if abs(q.x)<.24 and q.z<1.24 and kol(q)<=0:
        w_=min(1,max(0,(1.24-q.z)/.16));a_=math.atan2((q.y+.0)/.15,q.x/.2);tz=max(0,min(1,(q.z-.81)/.09));A=.172+.036*tz;C=.135+.026*tz
        q.x+=w_*(A*math.cos(a_)-q.x);q.y+=w_*(C*math.sin(a_)-q.y)
bm.verts.ensure_lookup_table()
# dik yaka: boyun kenarini yukari uzat
by=[e for e in bm.edges if e.is_boundary and all(v.co.z>1.3 and abs(v.co.x)<.2 for v in e.verts)];oz=None
for ad_ in range(3):
    r_=bmesh.ops.extrude_edge_only(bm,edges=by);nv=[x for x in r_['geom'] if isinstance(x,bmesh.types.BMVert)];by=[x for x in r_['geom'] if isinstance(x,bmesh.types.BMEdge)]
    ort=sum((v.co for v in nv),Vector())/len(nv)
    for v in nv:
        d_=(v.co-ort);d_.z=0;d_.normalize();hd=Vector((ort.x,ort.y-.004,0))+d_*.066;v.co=Vector((v.co.x+(hd.x-v.co.x)*.6,v.co.y+(hd.y-v.co.y)*.6,v.co.z+(ort.z-v.co.z)*.4+.014))
print('yaka kenar',len(by),ort[:])
bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=1,use_grid_fill=True,smooth=.5)
bm.to_mesh(sw.data);bm.free();print('sweat2',len(sw.data.vertices))
ig=sw.vertex_groups.new(name='igne');bm=bmesh.new();bm.from_mesh(sw.data);kenar=[v.index for v in bm.verts if v.is_boundary];bm.free()
from mathutils.kdtree import KDTree
kt=KDTree(len(kenar));[kt.insert(sw.data.vertices[i].co,i) for i in kenar];kt.balance();say={'boyun':0,'manset':0,'etek':0}
for v in sw.data.vertices:
    d=kt.find(v.co)[2];q=v.co;w_=0
    if q.z>1.28 and abs(q.x)<.2:w_=max(0,1-d/.075);say['boyun']+=w_>0
    elif kol(q)>.5:w_=max(0,1-d/.045);say['manset']+=w_>0
    elif q.z<.95:w_=max(0,1-d/.05);say['etek']+=w_>0
    if w_>0:ig.add([v.index],w_**.6,'REPLACE')
print(say)
# --- poz
bpy.context.view_layer.objects.active=rig
Z=lambda x:max(0,min(1,x))
yum=lambda x:Z(x)**2*(3-2*Z(x))
def yon(pb,R):   # kemigi armatur uzayinda R kadar dondur (basi yerinde)
    bas=pb.matrix.to_translation();pb.matrix=Matrix.Translation(bas)@(R@pb.bone.matrix_local.to_quaternion()).to_matrix().to_4x4();bpy.context.view_layer.update()
def poz(f):
    for pb in rig.pose.bones:pb.matrix_basis=Matrix()
    bpy.context.view_layer.update();t=(f-ON)/30
    acik=18+24*yum((f-1)/(ON-1))+125*yum((t-.05)/1.5)   # kol acikligi (derece; 180 = tam yukari)
    acik+=4*yum((t-1.6)/1.);eg=11*math.sin(math.pi*2*Z((t-1.75)/2.1)*.5)*yum((t-1.6)/.6);ger=yum((t-.6)/1.4)
    if BEK:acik=18+12*yum((f-1)/(ON-1))+1.2*math.sin(t*1.7);eg=2.6*math.sin(t*1.5);ger=.25*math.sin(t*1.9)   # tezgaha yaslanip bekler, hafifce salinir
    ek=Vector((0,1,0))
    for i,n in enumerate(('spine04','spine03','spine02','spine01')):yon(rig.pose.bones[n],Quaternion(ek,math.radians(eg*(i+1)/4))@Quaternion((1,0,0),math.radians(4*ger*(i+1)/4)))
    govde=Quaternion(ek,math.radians(eg))@Quaternion((1,0,0),math.radians(4*ger));yon(rig.pose.bones['neck01'],govde);yon(rig.pose.bones['head'],Quaternion(ek,math.radians(eg*.7+(7*math.sin(t*1.5-.5) if BEK else 0)))@Quaternion((1,0,0),math.radians(-6*ger)))
    for s,L in((1,'.L'),(-1,'.R')):
        kl=24*yum((acik-60)/110);yon(rig.pose.bones['clavicle'+L],govde@Quaternion(ek,math.radians(-s*kl)));yon(rig.pose.bones['shoulder01'+L],govde@Quaternion(ek,math.radians(-s*kl*1.6)))
        a=math.radians(acik);hed=govde@Vector((s*math.sin(a)*.62,-.08-.78*math.sin(a),-math.cos(a))).normalized()
        r0=(rig.pose.bones['upperarm02'+L].bone.tail_local-rig.pose.bones['upperarm01'+L].bone.head_local).normalized();R=r0.rotation_difference(hed)
        yon(rig.pose.bones['upperarm01'+L],R);yon(rig.pose.bones['upperarm02'+L],R)
        bk=math.radians(12+16*yum((acik-40)/60)*(1-yum((acik-110)/60)));a2=a+bk*.9;h2=govde@Vector((s*math.sin(a2)*.5,-.1-.74*math.sin(a),-math.cos(a2))).normalized()
        q0=(rig.pose.bones['lowerarm02'+L].bone.tail_local-rig.pose.bones['lowerarm01'+L].bone.head_local).normalized();R2=q0.rotation_difference(h2)
        yon(rig.pose.bones['lowerarm01'+L],R2);yon(rig.pose.bones['lowerarm02'+L],R2)
    for pb in rig.pose.bones:
        pb.rotation_mode='QUATERNION';pb.keyframe_insert('rotation_quaternion',frame=f);pb.keyframe_insert('location',frame=f)
t0=time.time()
for f in list(range(1,N+1,3))+[N]:poz(f)
print('poz',time.time()-t0)
vuc=parca('vucut',gov);cl=vuc.modifiers.new('c','COLLISION');vuc.collision.thickness_outer=.006;vuc.collision.cloth_friction=8
for m in sw.modifiers:
    if m.type=='ARMATURE':m.use_deform_preserve_volume=True
c=sw.modifiers.new('k','CLOTH');k=c.settings;k.quality=6;k.mass=.35;k.tension_stiffness=k.compression_stiffness=9;k.shear_stiffness=3;k.bending_stiffness=.05;k.shrink_min=-.10;k.air_damping=2;k.tension_damping=k.compression_damping=6;k.vertex_group_mass='igne';k.pin_stiffness=1.
c.collision_settings.distance_min=.005;c.collision_settings.collision_quality=3;c.collision_settings.use_self_collision=False;c.point_cache.frame_start=1;c.point_cache.frame_end=N
for f in range(1,N+1):
    S.frame_set(f);
    if f%30==0:print(f,round(time.time()-t0),flush=True)
    if f in(36,60,N-20):
        dg=bpy.context.evaluated_depsgraph_get();e=sw.evaluated_get(dg).data;print('  z',min(v.co.z for v in e.vertices),max(v.co.z for v in e.vertices))
    e=sw.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;a=np.empty(len(e.vertices)*3,'f');e.vertices.foreach_get('co',a)
    if f>=ON:globals().setdefault('K',[]).append(a)
np.save(B+('kumas_b.npy' if BEK else 'kumas.npy'),np.stack(K));b.hide_render=b.hide_viewport=True
bpy.ops.wm.save_as_mainfile(filepath=B+('giysi_b.blend' if BEK else 'giysi.blend'))
