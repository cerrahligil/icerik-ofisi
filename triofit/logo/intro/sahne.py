"""python3 sahne.py <out.html> : intro sahnesi. ciz(t) ile kare kare cizilir (t: 0-3.6 sn)"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
a=sys.argv;sys.argv=['x','/tmp/claude-0/s/294400358625/scratchpad/intro'];import vektor as v;sys.argv=a
ic=v.isaret(v.Z);i1=ic.index('<path d="M516 351');i2=ic.index('<path d="M422 529')
L,D,K=ic[:i1],ic[i1:i2],ic[i2:]
# cizilecek cizgiler
dr=lambda s:s.replace('fill="none"','class="c" pathLength="1" fill="none"')
yz=lambda s,*q,c:''.join(f'<g class="{c}">{p}/></g>' for p in v.yazi(s,*q).split('/>')[:-1])
ad=yz('TrioFit24',500,774,92,[v.W]*7+[v.SA]*2,-3,c='h')
alt=''.join(f'<g class="w">{v.yazi(s,x,862,25,r,5,"Inter-SemiBold")}</g>' for s,x,r in(('BESLENME',346,v.YE),('SPOR',556,v.SA),('ZİHİN',710,v.MO)))
open(sys.argv[1],'w').write(f'''<style>*{{margin:0}}body{{width:1080px;height:1920px;background:{v.Z};overflow:hidden}}svg{{display:block}}</style>
<svg width="1080" height="1920" viewBox="0 0 1080 1920"><defs><pattern id="g" width="72" height="72" patternUnits="userSpaceOnUse"><path d="M72 0H0V72" fill="none" stroke="#fff" stroke-opacity=".10" stroke-width="2"/></pattern>
<radialGradient id="r"><stop offset="0" stop-color="#1c6b45"/><stop offset="1" stop-color="{v.Z}" stop-opacity="0"/></radialGradient><radialGradient id="mr" cx=".5" cy=".48" r=".62"><stop offset=".55" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient><mask id="m"><rect width="1080" height="1920" fill="url(#mr)"/></mask>
<clipPath id="ac"><rect x="0" y="670" width="1000" height="118"/></clipPath></defs>
<rect width="1080" height="1920" fill="url(#g)" mask="url(#m)"/>
<g id="all"><g><circle id="ring" cx="500" cy="380" fill="none" stroke="{v.SA}"/>
<g transform="translate(150 14) scale(.70)"><g id="L">{dr(L)}</g><g id="D">{dr(D)}</g><g id="K">{dr(K)}</g></g>
<g clip-path="url(#ac)">{ad}</g>{alt}</g></g></svg>
<script>
const q=s=>[...document.querySelectorAll(s)],$=s=>document.querySelector(s),kl=x=>Math.max(0,Math.min(1,x)),p=(t,a,b)=>kl((t-a)/(b-a)),out=x=>1-Math.pow(1-x,4),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,bk=x=>x<=0?0:x>=1?1:1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2);
const S=(e,cx,cy,sx,sy,r,dx,dy)=>e.setAttribute('transform',`translate(${{cx+dx}} ${{cy+dy}}) rotate(${{r}}) scale(${{Math.max(.0001,sx)}} ${{Math.max(.0001,sy)}}) translate(${{-cx}} ${{-cy}})`);
const C=(s,x,n)=>q(s+' .c').forEach((e,i,a)=>{{if(n){{e.style.opacity=x>0?1:0}}e.style.strokeDasharray='1 2';e.style.strokeDashoffset=1-x;if(x<=0)e.style.opacity=0;else e.style.opacity=1}});
function ciz(t){{
 const vur=1.50,et=t>=vur?Math.exp(-(t-vur)*11)*Math.sin((t-vur)*30):0;        // girya oturunca herkes hafif kipirdar
 let x=bk(p(t,0,.62));S($('#L'),484,497,x,x,(1-x)*38,0,-et*16);C('#L',io(p(t,.32,.85)));
 x=bk(p(t,.52,1.05));S($('#D'),662,351,x,x,(1-x)*-60,0,-et*16);C('#D',io(p(t,.72,1.38)));
 x=p(t,1.16,vur);const y=x>=1?0:(1-Math.pow(x,2.4))*900;const s=t>=vur?Math.exp(-(t-vur)*12)*Math.cos((t-vur)*26):0;
 $('#K').style.opacity=t>1.16?1:0;S($('#K'),500,x>=1?529:842,1+s*.10,1-s*.12,0,0,x>=1?0:y);C('#K',io(p(t,1.52,1.92)));
 const r=p(t,vur,vur+.55),R=$('#ring');R.setAttribute('r',130+out(r)*330);R.setAttribute('stroke-width',14*(1-r));R.style.opacity=r>0&&r<1?.55*(1-r):0;
 q('.h').forEach((e,i)=>{{const k=out(p(t,1.66+i*.035,2.1+i*.035));e.setAttribute('transform',`translate(0 ${{(1-k)*125}})`)}});
 q('.w').forEach((e,i)=>{{const k=out(p(t,2.15+i*.13,2.55+i*.13));e.style.opacity=k;e.setAttribute('transform',`translate(0 ${{(1-k)*22}})`)}});
 const u=io(p(t,.46,.98)),w=io(p(t,1.02,1.56)),k0=[387,260,2.5+.25*p(t,0,1.2)],k1=[613,260,2.5+.25*p(t,0,1.2)],k2=[500,505,1.42+.05*out(p(t,1.5,3.6))];   // kamera: yaprak, labirent, butun
 const F=[0,1,2].map(i=>{{const a=k0[i]+(k1[i]-k0[i])*u;return a+(k2[i]-a)*w}}),sl=et*9;$('#all').setAttribute('transform',`translate(540 ${{930+sl}}) scale(${{F[2]}}) translate(${{-F[0]}} ${{-F[1]}})`)}}
</script>''')
