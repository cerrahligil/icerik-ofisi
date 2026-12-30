"""9. gun: asansor yerine merdiven (kendi 3D modelimiz, logo yok). hata.py yardimcilari + karakteri kullanir. CEK:
 asansor (0-15 dugmeye basma dongusu; 100 = eli asagida bekler) | cik (yandan merdiven cikma, dongu 32) | ayak (ayni, ayak yakin) | trabzan (ayni, el yakin) | yuruyen (AVM yuruyen merdiveni) | bina (1,2 = o kata kadar isikli; 11-15 = tek kat isikli)
KISI=<bl/kis> CEK=cik python merdiven.py <cikti> <genislik> <ornek> <kareler>"""
import os
_dm=os.path.dirname(os.path.abspath(__file__));_h=open(_dm+'/hata.py').read();exec(_h[:_h.index("if SAH in('sayi',):")].split('"""',2)[2])
def fi(v):return math.atan2(-v.y,-v.z)   # 0 asagi, + one (rig'de one = -y)
def ik2(A,T,l1,l2,kut):   # iki kemikli IK: orta eklem kut yonune bukulur
    d=T-A;D=min(d.length,(l1+l2)*.999);u=d.normalized();a=(l1*l1-l2*l2+D*D)/(2*D);h=math.sqrt(max(0,l1*l1-a*a));n=(kut-u*kut.dot(u)).normalized();return A+u*a+n*h,A+u*D
def hazirla():
    global SHO,FMf
    kisi();rig.animation_data_clear()
    for q in rig.pose.bones:q.rotation_mode='QUATERNION'
    a=_h.index("    bm=bmesh.new();bm.from_mesh(vu.data)");b=_h.index("    def bacak(p)");exec(textwrap.dedent(_h[a:b]),globals())
def kb(n):return rig.data.bones[n]
def kol2(s,L,T,kut):   # bilek hedefi (rig uzayi)
    P=rig.pose.bones;S_=P['upperarm01'+L].matrix.to_translation();E_=kb('upperarm02'+L).tail_local;A_=kb('upperarm01'+L).head_local;W_=kb('lowerarm02'+L).tail_local;e,w_=ik2(S_,T,(E_-A_).length,(W_-E_).length,kut)
    R=(E_-A_).rotation_difference(e-S_);[yon(P[n+L],R) for n in('upperarm01','upperarm02')];R=(W_-E_).rotation_difference(w_-e);[yon(P[n+L],R) for n in('lowerarm01','lowerarm02')]
def sonla(M):
    kok.matrix_world=M;bpy.context.view_layer.update();ho.matrix_world=kok.matrix_world@bas.matrix@bas.bone.matrix_local.inverted()
    for L,k,m0,c_,c0 in SHO:
        q=rig.pose.bones['foot'+L];k.matrix_world=kok.matrix_world@q.matrix@q.bone.matrix_local.inverted()@m0;b=rig.pose.bones['lowerleg02'+L];c_.matrix_world=kok.matrix_world@b.matrix@b.bone.matrix_local.inverted()@c0
def sifir():
    for q in rig.pose.bones:q.matrix_basis=Matrix()
    bpy.context.view_layer.update()
def cubuk(ad,a,b,r,m):
    a,b=Vector(a),Vector(b);o=torna(ad,[(.0001,0),(r,0),(r,(b-a).length),(.0001,(b-a).length)],m,1,24);o.location=a;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();return o
def bitki(yer,ol,renk='sari'):
    p=saksi(yer,ol,renk);yp=mat('yp','#4f8f55',.5)[0]
    for i in range(14):o=yaprak(random.uniform(.20,.32),.030,yp);o.parent=p;o.location=(0,0,.13);o.rotation_euler=(math.radians(-random.uniform(40,80)),0,i*2.4)
if SAH=='asansor':
    duv=mat('duvar','#e6ecdf',.85)[0];DY=1.0;nesne('d',[(-5,DY,0),(5,DY,0),(5,DY,4),(-5,DY,4)],[(0,1,2,3)],duv);kutu('sup',(-5,5),(DY-.02,DY),(0,.10),cer,.006);kutu('zm',(-6,6),(-6,DY),(-.05,0),mat('zmn','#d9c9ae',.35)[0],.002)
    for i in range(-8,9):kutu('drz',(i*.6-.003,i*.6+.003),(-6,DY),(-.01,.001),cer,.0005,1)
    ce=mat('celik','#c3c9cc',.28,Metallic=.85)[0];kr=PL['krem'];X0=-.80;kutu('ks',(X0-.62,X0+.62),(DY-.05,DY+.02),(0,2.22),PL['yesil'],.012)
    for e in(-1,1):kutu('kp',(X0+e*.255-.25,X0+e*.255+.25),(DY-.065,DY-.045),(.01,2.10),ce,.004)
    kutu('ek',(X0-.24,X0+.24),(DY-.07,DY),(2.30,2.58),mat('ekr','#14181b',.2)[0],.02);em=mat('kirmizi','#ff5a2a',.5,Emission_Color=lin('#ff5a2a'),Emission_Strength=3.2)[0]
    def yazi(t,x,y,z,b,m,d=.004):f=bpy.data.curves.new(t,'FONT');f.body=t;f.size=b;f.align_x='CENTER';f.align_y='CENTER';f.extrude=d;f.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf');f.materials.append(m);o=bpy.data.objects.new(t,f);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(math.pi/2,0,0);return o
    yazi('5',X0+.06,DY-.074,2.44,.25,em);nesne('ok',[(X0-.17,DY-.076,2.41),(X0-.07,DY-.076,2.41),(X0-.12,DY-.076,2.49)],[(0,1,2)],em)
    PX,PZ=.06,1.16;kutu('pn',(PX-.075,PX+.075),(DY-.02,DY),(PZ-.15,PZ+.15),ce,.012);dgm=mat('dgm','#ffb04a',.4,Emission_Color=lin('#ff8a1e'),Emission_Strength=.4)[0];BT=torna('dg',[(.0001,.016),(.030,.016),(.036,.010),(.036,0)],dgm,1,40);BT.rotation_euler=(math.pi/2,0,0);BT.location=(PX,DY-.02,PZ+.03);yazi('AÇ',PX,DY-.024,PZ-.075,.05,mat('syh','#2b3338',.5)[0],.001)
    bitki((1.35,DY-.35,0),2.6,'turuncu');hazirla();CX=.22;CY=DY-.66
    def karele(f):
        sifir();P=rig.pose.bones;b=f==100;p=0 if b else .5-.5*math.cos(2*math.pi*(f%8)/8);yon(P['spine03'],Quaternion((1,0,0),math.radians(3+2*p)));yon(P['head'],Quaternion((1,0,0),math.radians(-10 if b else 6)));bpy.context.view_layer.update()
        inv=RZ.inverted();B_=inv@Vector((PX-CX,DY-.036-CY,PZ+.03));S_=P['upperarm01.L'].matrix.to_translation();T=B_+(S_-B_).normalized()*(.185+.055*(1-p))+Vector((0,0,.0))
        for s,L in((1,'.L'),(-1,'.R')):
            if L=='.L' and not b:kol2(s,L,T,Vector((.5,.2,-1)))
            else:kol2(s,L,S_*0+P['upperarm01'+L].matrix.to_translation()+Vector((s*.10,-.06,-.47)),Vector((s*.3,1,0)))
        BT.location.y=DY-.02+(.010*(p>.8));t=dgm.node_tree.nodes['Principled BSDF'];t.inputs['Emission Strength'].default_value=2.6 if p>.55 else .5
        sonla(Matrix.Translation((CX,CY,0))@RZ)
    gunes((.62,.62,-.62),2.6);alan((-2.2,-2.0,2.7),(0,.6,1.1),2,2,70,(1,.95,.88));alan((2.2,-1.6,2.2),(0,.6,1),1.4,1.4,24,(1,.88,.76));yer,hed,lens,od,fs=(-2.05,-2.75,1.50),(-.20,.62,1.32),40,3.7,4.
elif SAH=='bina':
    ym=kumas('cim','#7fb562',.95,40.,1.);nesne('cim',[(-30,-8,0),(30,-8,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],ym);gv=mat('govde','#f6ead2',.8)[0];kt=mat('kat','#fbf8f0',.6)[0];cm=mat('camk','#9fb6c2',.2)[0];KT=[];H=.46;W=.92
    s_=BLK[BLK.index("    gk,t,p=mat('gok'"):BLK.index("    yp=mat('yap'")];exec(textwrap.dedent(s_).replace("-30,24,-12","-60,28,-12").replace("30,24,-12","60,28,-12").replace("30,24,26","60,28,34").replace("-30,24,26","-60,28,34"))
    kutu('bn',(-W,W),(0,1.1),(0,.10+5*H+.06),gv,.03);kutu('ct',(-W-.07,W+.07),(-.07,1.17),(.10+5*H+.04,.10+5*H+.14),PL['yesil'],.03);kutu('sc',(.35,.62),(.4,.7),(.1+5*H+.1,.1+5*H+.36),PL['turuncu'],.02)
    for i in range(5):
        z=.10+i*H;m,_t,_p=mat('cam%d'%i,'#8fa9b8',.25,Emission_Color=lin('#ffcf6a'),Emission_Strength=0.);KT.append(_p);kutu('sr',(-W-.02,W+.02),(-.02,.02),(z-.025,z+.012),kt,.006)
        for j,x in enumerate((-.10,.28,.66)):
            if i==0 and j==1:kutu('kpi',(x-.13,x+.13),(-.025,.02),(.0,.40),PL['turuncu'],.012);kure('kl',.014,PL['sari'],(x+.09,-.035,.20));continue
            kutu('cr',(x-.135,x+.135),(-.022,.02),(z+.09,z+.385),kt,.008);kutu('cm',(x-.112,x+.112),(-.028,-.01),(z+.112,z+.363),m,.004);kutu('cz',(x-.006,x+.006),(-.032,-.02),(z+.112,z+.363),kt,.002)
            if i>0:kutu('bl',(x-.15,x+.15),(-.10,0),(z+.055,z+.085),kt,.006);[kutu('bp',(x+q-.004,x+q+.004),(-.098,-.090),(z+.085,z+.175),PL[('turuncu','sari','mavi','pembe','yesil')[i]],.001,1) for q in np.linspace(-.14,.14,8)];kutu('bk',(x-.15,x+.15),(-.102,-.086),(z+.172,z+.184),kt,.003)
        d=torna('nm',[(.0001,.02),(.125,.02),(.135,.010),(.135,-.01)],PL[('turuncu','sari','mavi','pembe','yesil')[i]],1,48);d.rotation_euler=(math.pi/2,0,0);d.location=(-.62,-.015,z+.235);f=bpy.data.curves.new('n','FONT');f.body=str(i+1);f.size=.20;f.align_x='CENTER';f.align_y='CENTER';f.extrude=.006;f.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf');f.materials.append(PL['krem']);o=bpy.data.objects.new('n',f);S.collection.objects.link(o);o.location=(-.62,-.045,z+.235);o.rotation_euler=(math.pi/2,0,0)
    ys_=[mat('cal%d'%i,c,.7)[0] for i,c in enumerate(('#5f9e4e','#6fae58','#4f8c45'))]
    def cali(x,y,r,i,z=None):
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
        for v in bm.verts:v.co*=r*(1+.35*noise.noise(v.co*2.6+Vector((i*3.1,0,0)))+.12*noise.noise(v.co*7+Vector((i,3,0))))
        me_=bpy.data.meshes.new('cali');bm.to_mesh(me_);bm.free();me_.materials.append(ys_[i%3]);[p.__setattr__('use_smooth',True) for p in me_.polygons];o=bpy.data.objects.new('cali',me_);S.collection.objects.link(o);o.location=(x,y,r*.6 if z is None else z)
    for i,(x,y,r) in enumerate(((-1.05,-.12,.17),(-.62,-.20,.13),(-.28,-.18,.11),(.80,-.18,.14),(1.10,-.1,.19))):cali(x,y,r,i)
    for i,(x,y,r) in enumerate(((-1.55,.5,.42),(1.55,.6,.46),(-2.1,2.2,.6),(2.2,2.4,.65))):cali(x,y,r,i+6,1.0+.2*(i%2));torna('gvd',[(.0001,0),(.06,0),(.045,1.0),(.0001,1.0)],tah,0,16).location=(x,y,0)
    kutu('yl',(.12,.44),(-6,0),(-.01,.012),mat('tas','#e4d8c3',.85)[0],.004)
    def karele(f):
        for i,p in enumerate(KT):p.inputs['Emission Strength'].default_value=2.6 if (i==f-11 if f>10 else i<f) else 0.
    gunes((.50,.62,-.52),3.0);bg.inputs[0].default_value=(.78,.89,1,1);bg.inputs[1].default_value=.75;yer,hed,lens,od,fs=(-1.0,-5.6,1.25),(0,.1,1.28),44,5.6,5.6
else:
    RUN,RIS=.29,.165;F_,ST=.20,.60;EG=RIS/RUN;hazirla();HK=bos('hk');YUR=SAH=='yuruyen'
    H0=kb('upperleg01.L').head_local.copy();K0=kb('lowerleg01.L').head_local.copy();A0=kb('foot.L').head_local.copy();l1=math.hypot(K0.y-H0.y,K0.z-H0.z);l2=math.hypot(A0.y-K0.y,A0.z-K0.z);fT,fS=fi(K0-H0),fi(A0-K0)
    def ayak(u):   # (ileri, taban yuksekligi, ayak acisi) govdeye gore
        u%=1
        if u<ST:f_=F_-2*RUN*u;q=max(0,(u-.42)/(ST-.42));return f_,EG*f_,26*yum(q)
        q=(u-ST)/(1-ST);b=F_-2*RUN*ST;f_=b+(F_-b)*yum((q-.10)/.90);return f_,EG*b+EG*(F_-b)*yum(q*1.3)+.085*math.sin(math.pi*min(1,q*1.02))**1.0*(1-.3*q),26*(1-yum(q/.55))-10*math.sin(math.pi*max(0,(q-.4)/.6))
    def hedef(u,C):f_,z,p=ayak(u);p_=math.radians(p);return Vector((0,A0.y-f_-(.15*(1-math.cos(p_)) if p>0 else 0),A0.z+C+z+(.155*math.sin(p_) if p>0 else 0))),p
    C=.0
    while max(math.hypot(hedef(i/64,C)[0].y-H0.y,hedef(i/64,C)[0].z-H0.z) for i in range(64))>.988*(l1+l2):C+=.004
    print('BACAK',l1,l2,'C',C)
    def karele(f):
        u=(f%32)/32;HK.location=(0,-2*RUN*u,-2*RIS*u);sifir();P=rig.pose.bones;yon(P['spine03'],Quaternion((1,0,0),math.radians(7))@Quaternion((0,0,1),math.radians(3*math.sin(2*math.pi*u))));yon(P['head'],Quaternion((1,0,0),math.radians(1)));bpy.context.view_layer.update()
        for L,p in(('.L',u),('.R',u+.5)):
            T,pi_=hedef(p,C);k_,a_=ik2(Vector((0,H0.y,H0.z)),T,l1,l2,Vector((0,-1,.15)));th=fi(k_-Vector((0,H0.y,H0.z)))-fT;sh=fi(a_-k_)-fS
            for n_ in('upperleg01','upperleg02'):yon(P[n_+L],Quaternion((1,0,0),-th))
            for n_ in('lowerleg01','lowerleg02'):yon(P[n_+L],Quaternion((1,0,0),-sh))
            yon(P['foot'+L],Quaternion((1,0,0),math.radians(pi_)))
        kol2(1,'.L',Vector((RX,-ELY+.10,ELZ-EG*.10+.034)),Vector((.35,.5,-1)));S_=P['upperarm01.R'].matrix.to_translation();al=math.radians(-8+24*math.sin(2*math.pi*u-1.2));kol2(-1,'.R',S_+Vector((-.09,-.44*math.sin(al)-.10,-.44*math.cos(al)+.03)),Vector((-.2,1,0)))
        sonla(RZ)
    RX,ELY=.335,.30;RB=C+EG*0+.86;ELZ=RB+EG*ELY   # trabzan: basamak cizgisinin .86 ustunde
    TY=F_+.045-A0.y;yol=lambda o:(o.__setattr__('parent',HK),o)[1];TX=.62
    ce=mat('celik','#aeb6ba',.3,Metallic=.85)[0];ta=mat('mermer','#efe6d4',.45)[0]
    for n in range(-12,16):
        y=TY+n*RUN;z=C+EG*F_+n*RIS
        if YUR:
            yol(kutu('bs',(-.46,.46),(y-RUN/2,y+RUN/2),(z-.32,z),ce,.004,2));yol(kutu('sr',(-.46,.46),(y-RUN/2-.001,y-RUN/2+.012),(z-.012,z+.0012),PL['sari'],.001,1))
            for q in range(17):yol(kutu('ol',(-.44+q*.055-.006,-.44+q*.055+.006),(y-RUN/2+.016,y+RUN/2-.004),(z,z+.004),mat('olk','#6f787d',.4,Metallic=.6)[0] if q==0 and n==-12 else bpy.data.materials['olk'],.0005,1))
        else:yol(kutu('bs',(-.40,TX),(y-RUN/2-.02,y+RUN/2+.6),(z-.045,z),ta,.008));yol(kutu('rh',(-.38,TX),(y-RUN/2,y+RUN/2+.6),(z-RIS-.01,z-.04),PL['yesil'],.002,1));yol(kutu('bt',(-.36,TX-.03),(y-RUN/2+.0,y-RUN/2+.028),(z,z+.0025),PL['turuncu'],.0008,1))
    a,b=-3.2,4.2;zz=lambda y:RB+EG*y
    if YUR:
        cam_=mat('camp','#cfe6ea',.05,Transmission_Weight=1.,IOR=1.05)[0];lst=mat('lst','#22282d',.45)[0]
        for e in(-1,1):cubuk('hr',(e*RX,a,zz(a)),(e*RX,b,zz(b)),.030,lst) if e<0 else cubuk('hr',(.56,a,zz(a)),(.56,b,zz(b)),.030,lst)
        for x in(.56,):nesne('cp',[(x,a,zz(a)-.75),(x,b,zz(b)-.75),(x,b,zz(b)-.03),(x,a,zz(a)-.03)],[(0,1,2,3)],cam_)
        for x in(-.50,.50):o=nesne('yn',[(x-.05,a,zz(a)-1.35),(x-.05,b,zz(b)-1.35),(x-.05,b,zz(b)-.80),(x-.05,a,zz(a)-.80),(x+.05,a,zz(a)-1.35),(x+.05,b,zz(b)-1.35),(x+.05,b,zz(b)-.80),(x+.05,a,zz(a)-.80)],[(0,1,2,3),(4,5,6,7),(3,2,6,7)],ce)
        # AVM: karsi kat, vitrinler (yazisiz)
        kutu('zm',(-8,9),(-9,9),(-3.2,-3.1),ta,.01);kutu('kt',(3.4,9),(-9,9),(1.55,1.80),PL['krem'],.01);kutu('krk',(3.42,3.46),(-9,9),(2.62,2.68),ce,.004);nesne('dv',[(6,-12,-4),(6,12,-4),(6,12,8),(6,-12,8)],[(0,1,2,3)],mat('avm','#e9efe4',.8)[0])
        for i,y in enumerate((-4.6,-2.3,0,2.3,4.6)):
            for z0 in(-3.1,1.80):kutu('vt',(5.85,5.98),(y-.95,y+.95),(z0+.05,z0+2.3),mat('vt%d%d'%(i,z0>0),'#fff0cf',.3,Emission_Color=lin('#ffe2a8'),Emission_Strength=1.1)[0],.02);kutu('tn',(5.5,5.98),(y-1.02,y+1.02),(z0+2.3,z0+2.62),PL[('turuncu','sari','mavi','pembe','yesil')[(i+(z0>0)*2)%5]],.03)
    else:
        cubuk('hr',(-RX,a,zz(a)),(-RX,b,zz(b)),.024,tah);[yol(cubuk('dk',(-RX,TY+n*RUN,C+EG*F_+n*RIS),(-RX,TY+n*RUN,RB+EG*(TY+n*RUN)),.009,cer)) for n in range(-12,16,2)]
        nesne('dv',[(TX,-8,-6),(TX,8,-6),(TX,8,8),(TX,-8,8)],[(0,1,2,3)],mat('duvar','#e6ecdf',.85)[0]);o=nesne('sb',[(TX-.012,a-2,zz(a-2)-.80),(TX-.012,b+2,zz(b+2)-.80),(TX-.012,b+2,zz(b+2)-.05),(TX-.012,a-2,zz(a-2)-.05)],[(0,1,2,3)],PL['yesil'])
    gunes((.80,.30,-.52),2.8);alan((-2.6,-1.4,2.8),(0,.1,.9),2,2,75,(1,.95,.88));alan((-1.6,2.2,1.6),(0,.1,.6),1.4,1.4,24,(1,.88,.76))
    yer,hed,lens,od,fs={'cik':((-3.35,-.55,1.35),(0,.08,.98),44,3.4,3.6),'yuruyen':((-3.1,-1.35,1.30),(0,.08,1.0),42,3.4,2.8),'ayak':((-1.45,-.40,.52),(0,.06,.17),52,1.5,2.8),'trabzan':((-1.75,-.35,1.62),(-.14,.20,1.12),50,1.75,2.8)}[SAH]
exec(_h[_h.index("c=bpy.data.cameras.new('k')"):])
