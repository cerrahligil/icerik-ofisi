"""10. gun: ogle molasi yuruyusu (kendi 3D modelimiz, logo yok). merdiven.py/hata.py yardimcilari + karakteri kullanir. CEK:
 saat (tek kare; ibreler kurguda, kose.json) | masa (0-3 yazar, 4-18 kalkar; yandan) | yemek (0-14: baska masaya oturur, 15-18 yer) | sandalye (bos sandalye, 0-15 gidis-gelis) | yan (yandan yuruyus, dongu 24) | iki (iki arkadas yan yana, dongu 24) | harita (tek kare; yol noktalari yol.json)
KISI=<bl/kis> CEK=yan python mola.py <cikti> <genislik> <ornek> <kareler>"""
import os
_dm=os.path.dirname(os.path.abspath(__file__));_md=open(_dm+'/merdiven.py').read();exec(_md[:_md.index("if SAH=='asansor':")].split('"""',2)[2])
def karele(f):pass
def izdus(P):   # dunya noktalari -> kadraj (0-1), kamera kurulunca
    from bpy_extras.object_utils import world_to_camera_view as wc
    S.render.resolution_x=GEN;S.render.resolution_y=GEN*16//9;bpy.context.view_layer.update();return [[q.x,1-q.y] for q in(wc(S,cam,Vector(p)) for p in P)]
SON_=lambda:None
if SAH=='saat':
    duv=mat('duvar','#e6ecdf',.85)[0];nesne('d',[(-5,0,-3),(5,0,-3),(5,0,5),(-5,0,5)],[(0,1,2,3)],duv);CZ=1.30;R_=.40
    o=torna('cer',[(R_-.02,.0),(R_+.05,0),(R_+.06,.02),(R_+.055,.07),(R_+.03,.08),(R_+.002,.07),(R_-.004,.03),(R_-.02,.0)],PL['turuncu'],1,120);o.rotation_euler=(math.pi/2,0,0);o.location=(0,0,CZ);o=torna('yuz',[(.0001,.037),(R_+.01,.037)],mat('yuz','#fdf9ee',.7)[0],0,96);o.rotation_euler=(math.pi/2,0,0);o.location=(0,0,CZ)
    kutu('raf',(-.62,.62),(-.26,0),(.50,.535),tah,.008);bitki((.38,-.13,.535),.95,'sari')
    b=torna('kup',[(.0001,0),(.045,0),(.052,.006),(.054,.10),(.050,.104),(.047,.098),(.045,.012),(.0001,.012)],PL['yesil'],2,56);b.location=(-.02,-.13,.535);b=torna('klp',[(.024,-.006),(.031,0),(.024,.006),(.017,0),(.024,-.006)],PL['yesil'],1,40);b.location=(.055,-.13,.588);b.rotation_euler=(math.pi/2,0,0)
    for i,(k,h) in enumerate((('mavi',.045),('pembe',.035),('krem',.05))):kutu('ktp',(-.50+.01*i,-.22-.015*i),(-.22,-.06),(.535+.0+(0,.045,.08)[i],.535+(0,.045,.08)[i]+h),PL[k],.006)
    gunes((.55,.62,-.55),2.8);alan((-1.6,-2.2,2.3),(0,0,1.2),1.6,1.6,50,(1,.95,.88));yer,hed,lens,od,fs=(-.12,-3.3,1.22),(0,0,1.10),58,3.3,5.
    SON_=lambda:json.dump(izdus([(-R_,-.038,CZ+R_),(R_,-.038,CZ+R_),(R_,-.038,CZ-R_),(-R_,-.038,CZ-R_)]),open(OUT+'/kose.json','w'))
elif SAH=='harita':
    fon=mat('fon','#f3e8d4',.85)[0];nesne('f',[(-9,-9,-.12),(9,-9,-.12),(9,9,-.12),(-9,9,-.12)],[(0,1,2,3)],fon);ym=kumas('cim','#8cc06c',.95,30.,1.);kutu('ada',(-1.15,1.15),(-1.9,1.75),(-.12,0),ym,.10,6);ys_=mat('agc','#5f9e4e',.7)[0]
    B4=[Vector(q) for q in((-.12,-1.28,0),(1.25,-.85,0),(-1.25,.35,0),(.38,1.02,0))];P=lambda t:(1-t)**3*B4[0]+3*(1-t)**2*t*B4[1]+3*(1-t)*t*t*B4[2]+t**3*B4[3];n=80;v=[];w_=.13
    for i in range(n+1):
        t=i/n;p=P(t);d=(P(min(1,t+.01))-P(max(0,t-.01))).normalized();q=Vector((-d.y,d.x,0))*w_;v+=[p+q+Vector((0,0,.006)),p-q+Vector((0,0,.006))]
    nesne('yol',[tuple(q) for q in v],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],mat('tas','#f4ead6',.85)[0])
    kutu('bn',(-.95,-.22),(-1.72,-1.17),(0,.95),PL['krem'],.02);kutu('ct',(-.99,-.18),(-1.76,-1.13),(.95,1.02),PL['mavi'],.02);cm=mat('cam','#6f97ad',.2)[0]
    for z in(.42,.68):
        for x in(-.80,-.585,-.37):kutu('cm',(x-.07,x+.07),(-1.735,-1.71),(z,z+.17),cm,.004)
        for y in(-1.56,-1.33):kutu('cm',(-.225,-.205),(y-.07,y+.07),(z,z+.17),cm,.004)
    kutu('kp',(-.66,-.51),(-1.735,-1.71),(0,.27),PL['turuncu'],.006);kutu('kp',(-.225,-.200),(-1.36,-1.20),(0,.27),PL['turuncu'],.006)
    def agac(x,y,r):g=torna('gv',[(.0001,0),(.045*r,0),(.03*r,.5*r),(.0001,.5*r)],tah,0,16);g.location=(x,y,0);[kure('yp',q*r,ys_,(x+a*r,y+b*r,z*r)) for q,a,b,z in((.30,0,0,.72),(.22,.17,.05,.58),(.22,-.16,-.04,.60),(.20,.02,.02,.98))]
    agac(.62,1.32,1.35);agac(-.72,.95,.9);agac(.82,.10,.8);agac(-.80,-.45,.62);agac(.72,-1.45,.7)
    for x in(-.02,.22):kutu('ba',(x,x+.03),(1.32,1.42),(0,.12),tah,.004)
    kutu('bo',(-.08,.31),(1.29,1.45),(.12,.145),PL['sari'],.008);kutu('bs',(-.08,.31),(1.43,1.455),(.15,.28),PL['sari'],.008)
    gunes((.62,.45,-.70),3.4);alan((-2.4,-2.4,3.2),(0,0,.2),2,2,80,(1,.95,.88));yer,hed,lens,od,fs=(-.9,-4.9,4.9),(0,-.06,.22),50,6.6,7.
    SON_=lambda:json.dump(izdus([tuple(P(i/60)+Vector((0,0,.02))) for i in range(61)]),open(OUT+'/yol.json','w'))
elif SAH in('yan','iki'):
    a=_h.index("    # gunesli park yolu");b=_h.index("    gunes((.55,.62,-.72)");exec(textwrap.dedent(_h[a:b]));bpy.context.view_layer.update()
    for o in list(S.objects):
        if o.type=='MESH' and o.parent is None and len(o.data.vertices)<200 and min((o.matrix_world@v.co).y for v in o.data.vertices)>30:o.matrix_world=Matrix.Rotation(-math.pi/2,4,'Z')@o.matrix_world   # gok yana
        if o.name.startswith('cali') and o.parent is HK and o.location.x<0:o.hide_render=True
        if o.name.startswith(('sap','cic')) and o.parent is HK and o.location.x<0:o.hide_render=True
    nesne('cim2',[(-60,-60,-.03),(60,-60,-.03),(60,60,-.03),(-60,60,-.03)],[(0,1,2,3)],ym);rn=random.Random(7)
    for i in range(16):
        x=rn.uniform(10,17);y=-9+18*i/15+rn.uniform(-.5,.5);o=cali(x,y,rn.uniform(1.1,1.9),i,i+40);o.location.z=rn.uniform(1.6,2.5);g=torna('gvd',[(.0001,0),(.13,0),(.09,1.8),(.0001,1.8)],tah,0,16);g.location=(x,y,0)
    if SAH=='iki':
        _kr=karele;DOST=[];sr=kumas('kzk2','#f0b429',.85);sk=mat('sac2','#2b1d17',.6)[0];pn=kumas('pnt2','#6b4a5e',.85);AY2=mat('ayk2','#e58a63',.6)[0]
        def karele(f):
            for o in DOST:bpy.data.objects.remove(o,do_unlink=True)
            DOST.clear();_kr(f+12);dg=bpy.context.evaluated_depsgraph_get();L=[vu,sw,pj]+(list(ho.children_recursive) or [ho])+[c for _,k,_,c_,_ in SHO for c in list(k.children)+[c_]]
            for o in L:
                if o.hide_render or o.type=='EMPTY':continue
                
                if o.type!='MESH':   # sac teli egrileri: veri kopyasi, koyu renk
                    d_=o.data.copy();[d_.materials.__setitem__(q,sk) for q in range(len(d_.materials))];q=bpy.data.objects.new('dost',d_);S.collection.objects.link(q);q.matrix_world=Matrix.Translation((.62,.62,0))@o.matrix_world;DOST.append(q);continue
                me_=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg);m_={sw:sr,pj:pn}.get(o,sk if o is ho or o in list(ho.children_recursive) else None)
                if m_:
                    for q in range(max(1,len(me_.materials))):
                        if len(me_.materials):me_.materials[q]=m_
                        else:me_.materials.append(m_)
                q=bpy.data.objects.new('dost',me_);S.collection.objects.link(q);q.matrix_world=Matrix.Translation((.62,.62,0))@o.matrix_world;DOST.append(q)
            _kr(f)
    gunes((.62,.40,-.66),4.0);bg.inputs[0].default_value=(.78,.89,1,1);bg.inputs[1].default_value=.8;yer,hed,lens,od,fs=((-3.35,-.75,1.15),(0,.03,.98),46,3.4,3.4) if SAH=='yan' else ((-3.25,-1.15,1.25),(.25,.32,.98),42,3.8,4.)
else:
    YEM=SAH=='yemek';duv=mat('duvar','#f1dfb4' if YEM else '#e6ecdf',.85)[0];nesne('d',[(1.5,-6,0),(1.5,6,0),(1.5,6,4),(1.5,-6,4)],[(0,1,2,3)],duv);kutu('sup',(1.48,1.5),(-6,6),(0,.10),cer,.006);pk=ahsap('parke',(9,1.2,1))
    for i in range(-14,12):kutu('p',(i*.16-.078,i*.16+.078),(-6,6),(-.03,0),pk,.003,2)
    MZ=.72;Y0,Y1=.34,1.02;kutu('ust',(-.55,.65),(Y0,Y1),(MZ-.035,MZ),PL['krem'] if YEM else tah,.012)
    if YEM:o=torna('ay',[(.0001,0),(.24,0),(.24,.02),(.035,.035),(.035,MZ-.035),(.0001,MZ-.035)],cer,1,48);o.location=(.05,.68,0)
    else:[kutu('ay',(x-.02,x+.02),(y-.02,y+.02),(0,MZ-.03),cer,.004) for x in(-.50,.60) for y in(Y0+.05,Y1-.05)]
    SD=bos('snd');SR=PL['turuncu'] if YEM else PL['yesil'];HZ=.53
    def s(o):o.parent=SD;return o
    s(kutu('otr',(-.21,.21),(-.20,.22),(HZ-.135,HZ-.085),SR,.022,5));s(kutu('srt',(-.19,.19),(-.245,-.205),(HZ+.06,HZ+.44),SR,.018,5));[s(kutu('bg',(x-.012,x+.012),(-.235,-.215),(HZ-.12,HZ+.12),cer,.004)) for x in(-.12,.12)]
    if YEM:[s(cubuk('sa',(x*.85,y*.85,HZ-.13),(x,y,0),.013,tah)) for x in(-.19,.19) for y in(-.18,.18)]
    else:
        s(torna('gv',[(.0001,.06),(.022,.06),(.022,HZ-.13),(.0001,HZ-.13)],cer,0,24))
        for i in range(5):a=i*2*math.pi/5+.3;s(cubuk('kl',(0,0,.075),(.24*math.cos(a),.24*math.sin(a),.055),.012,cer));s(kure('tk',.026,mat('tk','#2c3340',.4)[0],(.24*math.cos(a),.24*math.sin(a),.027)))
    if YEM:   # tepsi + tabak + bardak; karsida bos sandalye, sarkit lamba
        kutu('tp',(-.17,.23),(.42,.70),(MZ,MZ+.012),PL['yesil'],.01);sr_=mat('por','#fbf8f1',.2,Coat_Weight=.5)[0];o=torna('tb',[(.0001,.004),(.07,.004),(.11,.022),(.108,.026),(.07,.010),(.0001,.010)],sr_,2,72);o.location=(.03,.56,MZ+.012)
        for i,(k,x,y) in enumerate((('sari',-.02,0),('yesil',.03,.035),('turuncu',.035,-.03),('yesil',-.01,.04))):kure('ym',.026,PL[k],(.03+x,.56+y,MZ+.036),(1.1,1.1,.7))
        o=torna('br',[(.0001,0),(.028,0),(.033,.11),(.030,.11),(.026,.008),(.0001,.008)],PL['mavi'],2,48);o.location=(.17,.64,MZ+.012);o=torna('lm',[(.22,0),(.20,.03),(.05,.17),(.02,.19),(.0001,.19)],PL['turuncu'],1,64);o.location=(.05,.68,1.62);cubuk('kb',(.05,.68,1.8),(.05,.68,4),.006,cer);kure('amp',.05,mat('amp','#fff0c8',.5,Emission_Color=lin('#ffdf9a'),Emission_Strength=4.)[0],(.05,.68,1.64));kutu('tbl',(1.46,1.49),(-.25,.35),(1.35,1.95),tah,.008);kutu('tb2',(1.45,1.47),(-.21,.31),(1.39,1.91),PL['krem'],.004);o=torna('dm',[(.0001,0),(.13,0)],PL['yesil'],0,48);o.rotation_euler=(0,-math.pi/2,0);o.location=(1.445,.05,1.65)
    else:   # dizustu, kupa, pencere, bitki
        dm=mat('gri','#b9c0c4',.35,Metallic=.6)[0];ek=mat('ekr','#dff0f4',.3,Emission_Color=lin('#d8eef5'),Emission_Strength=.8)[0];kutu('lp',(-.14,.20),(.47,.71),(MZ,MZ+.014),dm,.005);l_=bos('lk',(.03,.71,MZ+.012));l_.rotation_euler=(math.radians(-14),0,0);o=kutu('le',(-.17,.17),(-.006,.004),(0,.23),dm,.004);o.parent=l_;o=kutu('ls',(-.155,.155),(-.009,-.006),(.012,.218),ek,.001,1);o.parent=l_
        o=torna('kp',[(.0001,0),(.036,0),(.040,.09),(.036,.09),(.033,.01),(.0001,.01)],PL['sari'],2,48);o.location=(.36,.52,MZ);kutu('pc',(1.45,1.49),(-.55,.75),(1.05,2.15),cer,.01);kutu('pg',(1.44,1.46),(-.49,.69),(1.11,2.09),mat('gok','#a9d4ec',.4,Emission_Color=lin('#a9d4ec'),Emission_Strength=.7)[0],.002);kutu('pd',(1.43,1.455),(.085,.115),(1.11,2.09),cer,.002);kutu('pd',(1.43,1.455),(-.49,.69),(1.60,1.63),cer,.002);bitki((1.05,1.55,0),2.6,'turuncu')
    if SAH=='sandalye':
        SD.location=(-.02,-.10,0)
        def karele(f):SD.rotation_euler=(0,0,math.radians(18+38*math.cos(math.pi*f/15)))
    else:
        hazirla();H0=kb('upperleg01.L').head_local.copy();K0=kb('lowerleg01.L').head_local.copy();A0=kb('foot.L').head_local.copy();l1=math.hypot(K0.y-H0.y,K0.z-H0.z);l2=math.hypot(A0.y-K0.y,A0.z-K0.z);fT,fS=fi(K0-H0),fi(A0-K0)
        def otur(k,e):   # k 0 oturur - 1 ayakta; e: el salinimi
            FY=.24;hz=HZ+(H0.z-HZ-.004)*yum(k);hy=.02+(FY-.10-.02)*yum(k*1.25)-.03*math.sin(math.pi*k);M=Matrix.Translation((0,hy+H0.y,hz-H0.z))@RZ;inv=M.inverted();sifir();P=rig.pose.bones
            yon(P['spine03'],Quaternion((1,0,0),math.radians(5*(1-k)+30*math.sin(math.pi*min(1,k*1.15)))));yon(P['head'],Quaternion((1,0,0),math.radians((9 if not YEM else 12)*(1-k)+10*math.sin(math.pi*k)+(1.5*math.sin(e*2*math.pi)))));bpy.context.view_layer.update()
            for L in('.L','.R'):
                T=inv@Vector((0,FY+(.03 if L=='.L' else -.03),A0.z));T.x=0;h_=Vector((0,H0.y,H0.z));k_,a_=ik2(h_,T,l1,l2,Vector((0,-1,.25)));th=fi(k_-h_)-fT;sh=fi(a_-k_)-fS
                for n_ in('upperleg01','upperleg02'):yon(P[n_+L],Quaternion((1,0,0),-th))
                for n_ in('lowerleg01','lowerleg02'):yon(P[n_+L],Quaternion((1,0,0),-sh))
                yon(P['foot'+L],Quaternion())
            for s_,L in((1,'.L'),(-1,'.R')):
                q=math.sin(2*math.pi*e+(0 if s_>0 else math.pi));S_=P['upperarm01'+L].matrix.to_translation();as_=S_+Vector((s_*.10,-.05,-.47));ms=inv@Vector((-s_*.13+.02,.41,MZ+.055+.014*max(0,q)))
                if YEM and s_>0:ms=inv@(Vector((-.10,.40,MZ+.09)).lerp(Vector((-.07,.30,HZ+.55)),max(0,e)))
                kol2(s_,L,ms.lerp(as_,yum(k*1.6)),Vector((s_*.45,.5,-1)))
            sonla(M);SD.location.y=.0-.24*yum(k*1.2)
        def karele(f):
            if YEM:otur(1-min(1,f/14),0 if f<15 else (f-14)/4)
            else:otur(max(0,(f-3)/15),(f%4)/4 if f<4 else 0)
    gunes((.80,.32,-.55),2.6);alan((-2.6,-1.4,2.8),(0,.2,.9),2,2,75,(1,.95,.88));alan((-1.6,2.4,1.6),(0,.2,.6),1.4,1.4,24,(1,.88,.76));yer,hed,lens,od,fs=(-3.15,-.62,1.42),(0,.30,.93),43,3.3,3.6
exec(_h[_h.index("c=bpy.data.cameras.new('k')"):_h.index("if SAH=='takvim':\n    from bpy")]);SON_()
exec(_h[_h.index("exec(_y[_y.index(\"S.render.engine"):])
