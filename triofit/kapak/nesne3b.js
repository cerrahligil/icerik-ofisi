// Zeminle ayni renkte 3B nesneler (kendi modellerimiz). Derleme: esbuild nesne3b.js --bundle --outfile=<klasor>/nesne3b.out.js (NODE_PATH: three)
import * as T from 'three';import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
const V=(a)=>a.map(p=>new T.Vector2(...p));
window.ciz=(ad,renk,B,rot)=>{const r=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true});r.setSize(B,B);r.toneMapping=T.NoToneMapping;
 const s=new T.Scene();s.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;s.environmentIntensity=.55;
 const c=new T.PerspectiveCamera(26,1,.1,50);c.position.set(0,0,10.2);
 const k=new T.DirectionalLight(0xffffff,2.6);k.position.set(-4,6,5);k.castShadow=true;k.shadow.mapSize.set(2048,2048);k.shadow.bias=-.0006;k.shadow.normalBias=.03;k.shadow.radius=6;s.add(k);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;
 const f=new T.DirectionalLight(0xffffff,.7);f.position.set(5,1,3);s.add(f);
 const m=new T.MeshPhysicalMaterial({color:renk,roughness:.38,clearcoat:.5,clearcoatRoughness:.25,side:T.DoubleSide}),met=new T.MeshStandardMaterial({color:0xdadada,metalness:1,roughness:.22}),kah=new T.MeshPhysicalMaterial({color:0x3a1404,roughness:.8,clearcoat:.0,envMapIntensity:.35}),bey=new T.MeshStandardMaterial({color:0xffffff,roughness:.6});
 const g=new T.Group(),e=(geo,mat=m,p=[0,0,0],q=[0,0,0])=>{const x=new T.Mesh(geo,mat);x.position.set(...p);x.rotation.set(...q);x.castShadow=x.receiveShadow=true;g.add(x);return x},H=Math.PI/2;
 const plaka=(R,w)=>{const b=.07,a=[[.0,-w/2],[R*.55,-w/2],[R*.6,-w/2+.05],[R*.78,-w/2+.05],[R*.83,-w/2]];for(let i=0;i<=8;i++)a.push([R-b+b*Math.sin(i/8*H),-w/2+b-b*Math.cos(i/8*H)]);const z=a.map(([x,y])=>[x,-y]).reverse();return new T.LatheGeometry(V([...a,...z]),96)};
 if(ad=='dambil'){e(new T.CylinderGeometry(.13,.13,4,48),met,[0,0,0],[0,0,H]);for(const y of[-1,1]){[[1.05,.32,.82],[1.05,.3,1.16],[.78,.26,1.47]].forEach(([R,w,x])=>e(plaka(R,w),m,[y*x,0,0],[0,0,H]));e(new T.CylinderGeometry(.24,.24,.14,48),met,[y*1.68,0,0],[0,0,H])}}
 if(ad=='girya'){const a=[[0,-1.18],[.62,-1.18]];for(let i=0;i<=40;i++){const t=-1.0+i/40*2.35;a.push([1.12*Math.cos(t)*(t>1?1:1),-.2+1.12*Math.sin(t)])}e(new T.LatheGeometry(V(a.filter(p=>p[0]>=0)),96));
  const y=new T.CatmullRomCurve3([[-.62,.55],[-.8,1.15],[-.62,1.68],[0,1.82],[.62,1.68],[.8,1.15],[.62,.55]].map(([x,z])=>new T.Vector3(x,z,0)));e(new T.TubeGeometry(y,100,.17,32),met)}
 if(ad=='elma'){const a=[];for(let i=0;i<=80;i++){const t=i/80*Math.PI;a.push([1.35*Math.sin(t)*(1+.12*Math.cos(t))*(1-.0*t),-1.18*Math.cos(t)-.0+ (t>2.2?-.55*Math.pow((t-2.2)/.94,2):0)+(t<.7?.22*Math.pow((.7-t)/.7,2):0)])}e(new T.LatheGeometry(V(a),96));
  e(new T.TubeGeometry(new T.CatmullRomCurve3([new T.Vector3(0,.55,0),new T.Vector3(.05,1.1,0),new T.Vector3(.22,1.6,0)]),30,.07,16));const l=e(new T.SphereGeometry(.5,40,30),m,[.68,1.5,0],[0,0,.45]);l.scale.set(1,.42,.16)}
 if(ad=='fincan'){e(new T.LatheGeometry(V([[0,-1.1],[.62,-1.1],[.8,-1.0],[.95,-.7],[1.08,.2],[1.14,.95],[1.13,1.02],[1.07,1.04],[1.02,1.0],[.97,.3],[.85,-.6],[0,-.75]]),128));e(new T.CylinderGeometry(1.0,1.0,.02,96),kah,[0,.72,0]);
  e(new T.TubeGeometry(new T.CatmullRomCurve3([[1.05,.62],[1.55,.66],[1.78,.2],[1.5,-.36],[.95,-.5]].map(([x,z])=>new T.Vector3(x,z,0))),80,.14,32));
  e(new T.LatheGeometry(V([[0,-1.2],[.8,-1.2],[1.7,-.98],[1.74,-.93],[1.68,-.9],[.8,-1.08],[0,-1.08]]),128))}
 if(ad=='firca'){e(new T.CapsuleGeometry(.17,2.6,16,40),m,[0,-.75,0]);e(new T.CapsuleGeometry(.1,1.2,16,40),m,[0,.95,0]);e(new RoundedBoxGeometry(.42,1,.18,6,.09),m,[0,1.75,0]);for(let i=0;i<4;i++)for(let j=0;j<9;j++)e(new T.CylinderGeometry(.045,.05,.42,14),(j%3==1)?m:bey,[-.15+i*.1,1.36+j*.097,.27],[H,0,0])}
 if(ad=='tava'){e(new T.LatheGeometry(V([[0,-.3],[1.2,-.3],[1.35,-.2],[1.55,.22],[1.5,.27],[1.44,.24],[1.26,-.12],[1.15,-.18],[0,-.18]]),128));e(new T.CapsuleGeometry(.15,1.7,16,40),m,[2.45,.25,0],[0,0,-H+.12]).scale.set(1,1,1.3)}
 g.rotation.set(...rot);s.add(g);const bb=new T.Box3().setFromObject(g),z=bb.getCenter(new T.Vector3()),q=bb.getSize(new T.Vector3());g.position.sub(z);g.position.multiplyScalar(1);const o=new T.Group();s.remove(g);o.add(g);o.scale.setScalar(4.0/Math.max(q.x,q.y));s.add(o);
 r.render(s,c);return r.domElement.toDataURL('image/png')};
