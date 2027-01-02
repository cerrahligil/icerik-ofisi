"""Mutfak tezgahinda fincana yaslanmis telefon (SAHNE=7). Tek kare cizilir; ekran arayuzu kurguda 4 koseye oturtulur (hizli yontem). Kendi modelimiz, marka/logo yok.
EKRAN=1 acik, 0 kapali. Ekran koseleri <OUT>/kose.json (0-1, sol ust kosegen: sol-ust, sag-ust, sag-alt, sol-alt)."""
import json
from bpy_extras.object_utils import world_to_camera_view
KT=os.environ.get('KAPAK')   # KAPAK=1 SAHNE=7: turuncu kapak masasinda telefon (arkasi seffaf)
sil('taban','ayak','tepsi','izgara','cerceve','sirt','sirtpanel','kafa','kafapanel','grup','filtre','huni','sapmetal','bilezik','sap','cember','kadran','cizgi','ibre','gobek','dugme','dugmeic','led','boru','kulp0','uc','mafsal','fincan2','govde','akis')
for o in list(S.objects):
    if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name in('krom','metal','siyah','celik','koyu'):bpy.data.objects.remove(o,do_unlink=True)
ACK=int(os.environ.get('EKRAN',1));T0=Matrix.Translation((1.72,-.5,.04))@Matrix.Rotation(math.radians(-13),4,'Z')@Matrix.Rotation(math.radians(-10),4,'X')@Matrix.Scale(.60,4) if KT else Matrix.Translation((-.9,-1.6,-1.33))@Matrix.Rotation(math.radians(-7),4,'Z')@Matrix.Rotation(math.radians(-11),4,'X')
gvd,_,_=mat('telgovde','#2b2d33',.28,Metallic=.85);cam_,_,_=mat('telcam','#050506',.06,Coat_Weight=1.)
ek,_,_=mat('telekran','#0c1a14' if ACK else '#040405',.08,Coat_Weight=1.,Emission_Color=lin('#2f8f63'),Emission_Strength=.9 if ACK else 0.)
def yuvarlak(ad,w,h,r,y0,y1,m,pah):
    p=[(sx*(w-r)+r*math.cos(a),(h-r)*sz+h+r*math.sin(a)) for sx,sz,b in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for a in[math.radians(b+q*9) for q in range(11)]]
    n=len(p);o=nesne(ad,[(x,y0,z) for x,z in p]+[(x,y1,z) for x,z in p],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],m)
    if pah:b=o.modifiers.new('b','BEVEL');b.width=pah;b.segments=4;b.limit_method='ANGLE'
    q=o.modifiers.new('n','WEIGHTED_NORMAL');o.matrix_world=T0;return o
W2,H2=1.42,2.98;yuvarlak('tel',W2,H2,.34,0,.27,gvd,.07);yuvarlak('camon',W2-.05,H2-.05,.30,-.012,.03,cam_,0).location=T0@Vector((0,0,.05))
e_=yuvarlak('ekran',W2-.13,H2-.13,.24,-.018,.0,ek,0);e_.location=T0@Vector((0,0,.13));
if KT:
    od.location=(1.6,-.6,1.5);cam.animation_data_clear();cam.location=(0,-12,4.5);cam.rotation_euler=(math.pi/2,0,0);c.lens=42.7;c.shift_y=-.115;c.dof.aperture_fstop=1.1
else:
    for o in S.objects:   # fincan sagda, telefonun arkasinda
        if o.type=='MESH' and any(k in o.name for k in('fincan','kulp','kahve','yuzey')) and o.name!='ekran':o.matrix_world=Matrix.Translation((2.35,.9,-1.33-Zc))@o.matrix_world
    cam.animation_data_clear();c.shift_y=0;c.lens=62;L_=Vector((-3.0,-17.5,3.1));cam.location=L_;cam.rotation_euler=(Vector((-.25,-1,1.75))-L_).to_track_quat('-Z','Y').to_euler();od.location=(-.9,-1.6,1.6);c.dof.aperture_fstop=.9
    alan((-6,-9,7),(-1,-1,1.5),5,5,420,(1,.96,.9))
bpy.context.view_layer.update();S.render.resolution_x=GEN;S.render.resolution_y=GEN*16//9
M_=T0@Matrix.Translation((0,-.018,.13));json.dump([[(q:=world_to_camera_view(S,cam,M_@Vector(p)))[0],1-q[1]] for p in((-(W2-.13),0,2*(H2-.13)),(W2-.13,0,2*(H2-.13)),(W2-.13,0,0),(-(W2-.13),0,0))],open(os.path.dirname(OUT)+'/kose.json','w'))
