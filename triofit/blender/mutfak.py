"""Mutfak + ev tipi kahve makinesi. kahve.py icinden SAHNE=4 (genel cekim) ve SAHNE=5 (yakin cekim) ile calisir.
Olcek: 1 birim ~ 4 cm. Fincan ve akan kahve kahve.py'den gelir. Makine kendi modelimiz, marka/logo yok."""
def sil(*adlar):
    for o in list(S.objects):
        if o.name.split('.')[0] in adlar:bpy.data.objects.remove(o,do_unlink=True)
sil('fon','tabak','govde','c');[bpy.data.objects.remove(o,do_unlink=True) for o in list(S.objects) if o.type=='LIGHT']
def kutu(ad,x,y,z,m,r=.12,sg=4):
    v=[(a,b,c_) for a in x for b in y for c_ in z];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=nesne(ad,v,f,m);b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=sg;b.limit_method='NONE'
    n_=o.modifiers.new('n','WEIGHTED_NORMAL');n_.keep_sharp=False;return o
def sil_y(ad,r,b0,b1,m,yer=(0,0,0),rot=(0,0,0),pah=.06):   # torna silindir, kenari pahli
    o=torna(ad,[(.0001,b0),(r-pah,b0),(r-pah*.3,b0+pah*.3),(r,b0+pah),(r,b1-pah),(r-pah*.3,b1-pah*.3),(r-pah,b1),(.0001,b1)],m,1,48);o.location=yer;o.rotation_euler=rot;return o
celik,t,p=mat('celik','#c9c7c2',.27,Metallic=1.)
tc=nd(t,'ShaderNodeTexCoord');mp=nd(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(.6,.6,60);g=nd(t,'ShaderNodeTexNoise',Scale=3.,Detail=4.);t.links.new(tc.outputs['Object'],mp.inputs[0]);t.links.new(mp.outputs[0],g.inputs['Vector'])
b=nd(t,'ShaderNodeBump',Strength=.06,Distance=.02);t.links.new(g.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal'])
krom,_,_=mat('krom','#e6e4e0',.08,Metallic=1.);siyah,_,_=mat('siyah','#141414',.38,Coat_Weight=.3);koyu,_,_=mat('koyu','#060606',.5);govr,_,_=mat('govde_renk','#f1e9da',.3,Coat_Weight=.6,Coat_Roughness=.08)
beyaz,_,_=mat('kadran','#f6f3ec',.4);kirmizi,_,_=mat('ibre','#c8321a',.4);isik_,_,_=mat('led','#ff8a2a',.4,Emission_Color=lin('#ff8a2a'),Emission_Strength=4.)
# ahsap tezgah
ahs,t,p=mat('ahsap','#a8703d',.34,Coat_Weight=.25,Coat_Roughness=.2)
tc=nd(t,'ShaderNodeTexCoord');mp=nd(t,'ShaderNodeMapping');mp.inputs['Scale'].default_value=(.10,1.9,1.);t.links.new(tc.outputs['Object'],mp.inputs[0]);g=nd(t,'ShaderNodeTexNoise',Scale=2.2,Detail=8.,Distortion=.7);t.links.new(mp.outputs[0],g.inputs['Vector'])
r=rampa(t,(.28,'#7a4a24'),(.48,'#a8703d'),(.62,'#c08a52'),(.8,'#8f5b2e'));t.links.new(g.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],p.inputs['Base Color']);b=nd(t,'ShaderNodeBump',Strength=.12,Distance=.04);t.links.new(g.outputs[0],b.inputs['Height']);t.links.new(b.outputs[0],p.inputs['Normal'])
kutu('tezgah',(-40,40),(-4.6,14),(-2.9,-1.35),ahs,.12)
dolap,_,_=mat('dolap','#7d9470',.45);kutu('dolap',(-40,40),(-4,14),(-30,-2.9),dolap,.05)
# parlak fayans duvar
fay,t,p=mat('fayans','#f2ede2',.12,Coat_Weight=.4)
tc=nd(t,'ShaderNodeTexCoord');br=nd(t,'ShaderNodeTexBrick',offset=.5);br.inputs['Color1'].default_value=lin('#f3eee4');br.inputs['Color2'].default_value=lin('#e6dfd0');br.inputs['Mortar'].default_value=lin('#b9b0a0')
for k_,v_ in(('Scale',1.),('Mortar Size',.045),('Mortar Smooth',.25),('Brick Width',4.2),('Row Height',2.)):br.inputs[k_].default_value=v_
t.links.new(tc.outputs['UV'],br.inputs['Vector']);t.links.new(br.outputs['Color'],p.inputs['Base Color'])
bt=nd(t,'ShaderNodeBump',Strength=.5,Distance=.08,invert=True);t.links.new(br.outputs['Fac'],bt.inputs['Height']);g=nd(t,'ShaderNodeTexNoise',Scale=.5);b2=nd(t,'ShaderNodeBump',Strength=.12,Distance=.2);t.links.new(tc.outputs['UV'],g.inputs['Vector']);t.links.new(g.outputs[0],b2.inputs['Height']);t.links.new(bt.outputs[0],b2.inputs['Normal']);t.links.new(b2.outputs[0],p.inputs['Normal'])
du=nesne('duvar',[(-40,13,-2),(40,13,-2),(40,13,40),(-40,13,40)],[(0,1,2,3)],fay);uv=du.data.uv_layers.new(name='UV')
for l_,q in zip(uv.data,((-40,-2),(40,-2),(40,40),(-40,40))):l_.uv=q
# --- kahve makinesi
Z0=Zc   # fincanin bastigi izgara
kutu('taban',(-3.18,3.18),(-2.3,6.3),(-1.15,Z0-.28),govr,.22);[sil_y('ayak',.35,-1.36,-1.1,siyah,(x,y,0)) for x in(-2.5,2.5) for y in(-1.7,5.5)]
kutu('tepsi',(-2.75,2.75),(-2.05,1.5),(Z0-.34,Z0-.2),koyu,.05)
for i in range(23):kutu('izgara',(-2.65+i*.24,-2.65+i*.24+.12),(-1.95,1.42),(Z0-.14,Z0-.0),krom,.03,2)
kutu('cerceve',(-2.8,2.8),(-2.08,-1.92),(Z0-.2,Z0+.02),krom,.04,2)
kutu('sirt',(-3.0,3.0),(1.7,6.1),(-1.0,8.4),govr,.3,5);kutu('sirtpanel',(-2.75,2.75),(1.62,1.8),(Z0,5.4),celik,.06)
kutu('kafa',(-3.1,3.1),(-1.55,6.2),(5.35,8.6),govr,.34,6);kutu('kafapanel',(-2.7,2.7),(-1.64,-1.4),(5.75,8.2),celik,.1)
# grup basligi + portafiltre + sap
sil_y('grup',1.12,4.95,5.5,krom);sil_y('filtre',.98,4.32,5.0,krom,pah=.12);torna('huni',[(.95,4.4),(.8,4.25),(.35,4.12),(.17,4.02),(.17,3.9)],krom,1,48)
ac=math.radians(-118);ux,uy=math.cos(ac),math.sin(ac)
def yatay(ad,r,a,b_,m,z=4.66,pah=.06):return sil_y(ad,r,a,b_,m,(0,0,z),(0,math.pi/2,ac),pah)
yatay('sapmetal',.17,.9,1.75,krom);yatay('bilezik',.29,1.65,1.85,krom)
sp=torna('sap',[(.0001,1.8),(.25,1.8),(.29,2.1),(.35,3.0),(.37,3.9),(.31,4.25),(.0001,4.33)],siyah,2,32);sp.location=(0,0,4.66);sp.rotation_euler=(0,math.pi/2,ac)
# basinc gostergesi, dugmeler
on=lambda ad,r,x,z,a,b_,m,pah=.03:sil_y(ad,r,a,b_,m,(x,-1.64,z),(math.pi/2,0,0),pah)
on('cember',.86,0,7.0,-.05,.2,krom);on('kadran',.76,0,7.0,.0,.215,beyaz)
for i in range(11):
    a=math.radians(225-27*i);q=kutu('cizgi',(-.018,.018),(-.01,.01),(-.07,.07) if i%5 else(-.11,.11),koyu,.002,1);q.location=(.62*math.cos(a),-1.862,7.0+.62*math.sin(a));q.rotation_euler=(0,math.pi/2-a,0)
ib=kutu('ibre',(-.022,.022),(-.012,.012),(-.12,.55),kirmizi,.004,1);ib.location=(0,-1.875,7.0);on('gobek',.08,0,7.0,.2,.25,koyu,.02)
for fr,dg in((1,-70),(25,8),(60,20),(DN,14)):ib.rotation_euler=(0,math.radians(dg),0);ib.keyframe_insert('rotation_euler',frame=fr)
for x in(-1.95,1.95):on('dugme',.42,x,7.0,.0,.26,krom,.07);on('dugmeic',.3,x,7.0,.2,.29,siyah);on('led',.06,x,7.68,.0,.05,isik_,.01)
# buhar cubugu
cb=boru(bez((2.55,-1.0,5.5),(2.6,-1.0,4.6),(2.75,-1.35,3.4),(2.5,-1.7,1.9)),.1,.1,krom,20);cb.modifiers[0].levels=cb.modifiers[0].render_levels=1;sil_y('uc',.15,-.12,.2,krom,(2.5,-1.7,1.9));sil_y('mafsal',.24,5.2,5.45,krom,(2.55,-1.0,0))
# ustte fincanlar + kahve kavanozu + saksi + kesme tahtasi
for x,y_ in((-1.6,1.4),(1.0,1.9)):
    k2=torna('fincan2',[(.0,0),(.5,0),(.58,.05),(.66,.12),(.86,.42),(.98,.9),(1.03,1.38),(1.0,1.44),(.955,1.36),(.91,.9),(.79,.46),(.58,.2),(.0,.16)],ser,2,48);k2.location=(x,y_,8.6)
for q in((-3.9,-2.9),(-4.6,-2.4),(-4.3,-3.5),(4.3,-3.2),(-5.3,-3.3)):kopya((*q,-1.35+.07),(math.pi*random.randint(0,1),0,random.uniform(0,6)),.21)
tahta=kutu('tahta',(5.0,10.2),(11.2,11.8),(-1.35,8.4),ahs,.25);tahta.rotation_euler.x=-.09
toprak,_,_=mat('saksi','#e9e2d4',.5);yap_,_,_=mat('yaprak','#3f6b35',.45,Subsurface_Weight=.1)
torna('saksi',[(.0001,-1.35),(1.1,-1.35),(1.45,1.0),(1.5,1.05),(1.4,1.05),(1.3,.6),(.0001,.6)],toprak,1,40).location=(6.4,5.2,0)
for i in range(34):
    a=i*2.4;L_=random.uniform(2.0,3.6);eg=random.uniform(.25,1.05);w_=random.uniform(.28,.45);v=[];f=[]
    for j in range(9):
        s_=j/8;R=eg*L_*s_**1.4;zz=.6+L_*s_*(1-.32*eg*s_);gw=w_*math.sin(math.pi*min(1,s_*.93+.05))
        for e in(-1,0,1):v.append((6.4+R*math.cos(a)-e*gw*math.sin(a),5.2+R*math.sin(a)+e*gw*math.cos(a),zz+abs(e)*gw*.3))
    for j in range(8):f+=[(j*3,j*3+1,j*3+4,j*3+3),(j*3+1,j*3+2,j*3+5,j*3+4)]
    nesne('yaprak',v,f,yap_,1)
# --- isik: soldan pencere, sicak dolgu
alan((-15,-8,13),(0,1,3),9,11,5200,(1,.955,.88));alan((10,-14,9),(0,0,3),8,8,900,(1,.88,.74));alan((-2,3,19),(0,2,0),10,6,900,(1,.93,.84));alan((.6,-2.6,5.2),(0,0,1),1.2,.4,14,(1,.85,.65))
w.node_tree.nodes['Background'].inputs[0].default_value=(1,.86,.7,1);w.node_tree.nodes['Background'].inputs[1].default_value=.25
# --- kamera
cam.animation_data_clear();c.shift_y=0
if SAH=='4':od.location=(0,-1.6,4.5);c.lens=52;c.dof.aperture_fstop=.55;YOL=((-7.2,-23.5,8.2),(0,0,4.2)),((-5.2,-20.5,7.2),(0,0,4.0))
else:od.location=(0,-.85,1.6);c.lens=50;c.dof.aperture_fstop=.45;YOL=((3.4,-9.6,4.6),(0,0,2.55)),((2.2,-8.6,4.3),(0,0,2.35))
if os.environ.get('DURGUN'):   # kahve hazir: akis yok, yuzey durgun
    sil('akis');[setattr(x.inputs['Strength'],'default_value',.02) for x in kah.node_tree.nodes if x.type=='BUMP' and abs(x.inputs['Strength'].default_value-.2)<1e-3]
    YOL=YOL[::-1] if SAH=='4' else (((-3.9,-9.4,5.4),(.1,0,2.5)),((-2.7,-8.5,4.9),(.1,0,2.4)))   # genel cekim videonun ilk karesinde biter (dongu)
for fr,(loc,hed) in zip((1,DN),YOL):
    cam.location=loc;cam.rotation_euler=(Vector(hed)-Vector(loc)).to_track_quat('-Z','Y').to_euler();cam.keyframe_insert('location',frame=fr);cam.keyframe_insert('rotation_euler',frame=fr)
S.frame_end=DN
