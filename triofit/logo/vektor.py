"""python3 vektor.py <cikti klasoru> : TrioFit24 vektor logo (SVG). yaprak=beslenme, labirent=zihin, girya=spor"""
import sys,math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
Z='#0b3d26';YE,YE2='#6fd64b','#4fb935';MO,MO2='#b79bff','#9a78f2';SA,SA2='#ffd21f','#f0b400';W='#ffffff'
def yazi(s,cx,y,h,renk,ara=0,f='InterDisplay-ExtraBold'):   # h: buyuk harf boyu; yazi egriye cevrilir
    t=TTFont(f'/usr/share/fonts/opentype/inter/{f}.otf');g=t.getGlyphSet();m=t.getBestCmap();k=h/t['OS/2'].sCapHeight
    w=[g[m[ord(c)]].width*k+ara for c in s];x=cx-(sum(w)-ara)/2;o=''
    for c,q,r in zip(s,w,renk if isinstance(renk,list) else [renk]*len(s)):
        p=SVGPathPen(g,ntos=lambda v:f'{v:.1f}');g[m[ord(c)]].draw(TransformPen(p,(k,0,0,-k,x,y)));x+=q
        if p.getCommands():o+=f'<path d="{p.getCommands()}" fill="{r}"/>'
    return o
def yay(q,a,b):
    P=lambda t:f'{662+q*math.cos(math.radians(t)):.1f} {351+q*math.sin(math.radians(t)):.1f}'
    return f'M{P(a)}A{q} {q} 0 {int(b-a>180)} 1 {P(b)}'
YP='M192 205H312A172 172 0 0 1 484 377V497H364A172 172 0 0 1 192 325Z'
def isaret(zemin,tek=None):
    c=lambda a:tek or a;cz=f'fill="none" stroke="{zemin}" stroke-linecap="round" stroke-linejoin="round"'
    GR='M422 529H578Q592 529 599 541L622 580Q628 590 623 601L606 638A142 142 0 0 1 576 842H424A142 142 0 0 1 394 638L377 601Q372 590 378 580L401 541Q408 529 422 529Z'
    yari=lambda i,d,r,x0:'' if tek else f'<clipPath id="k{i}"><path d="{d}"/></clipPath><g clip-path="url(#k{i})">{x0.replace("R",r)}</g>'
    D='M516 351A146 146 0 1 0 808 351A146 146 0 1 0 516 351Z'
    return (f'<path d="{YP}" fill="{c(YE)}"/>'+yari(1,YP,YE2,'<path d="M192 205L484 497H192Z" fill="R"/>')
      +f'<path d="M484 497L262 275M412 425V318M412 425H305M345 358V268M345 358H255" {cz} stroke-width="17"/>'
      +f'<path d="{D}" fill="{c(MO)}"/>'+yari(2,D,MO2,'<rect x="662" y="200" width="200" height="320" fill="R"/>')
      +f'<path d="{yay(112,-75,255)}{yay(72,105,435)}M662 463V500M662 279V239" {cz} stroke-width="16"/><circle cx="662" cy="351" r="30" fill="{zemin}"/>'
      +f'<path d="{GR}" fill="{c(SA)}"/>'+yari(3,GR,SA2,'<rect x="500" y="500" width="200" height="360" fill="R"/>')
      +f'<path d="M434 571H566L580 592L562 622H438L420 592Z" fill="{zemin}" stroke="{zemin}" stroke-width="10" stroke-linejoin="round"/>'
      +f'<path d="M458 738H542" {cz} stroke-width="18"/><path d="M455 704V772M545 704V772" {cz} stroke-width="20"/><path d="M427 719V757M573 719V757" {cz} stroke-width="16"/>')
def svg(ic,z):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">'+(f'<rect width="1000" height="1000" fill="{z}"/>' if z else '')+ic+'</svg>'
def tam(z,zem,ya,tek=None):return svg(f'<g transform="translate(150 14) scale(.70)">{isaret(zem,tek)}</g>'+yazi('TrioFit24',500,774,92,[ya]*7+[tek or SA]*2,-3)+yazi('BESLENME',346,862,25,tek or YE,5,'Inter-SemiBold')+yazi('SPOR',556,862,25,tek or SA,5,'Inter-SemiBold')+yazi('ZİHİN',710,862,25,tek or MO,5,'Inter-SemiBold'),z)
o=sys.argv[1]
for ad,s in {'Tam':tam(Z,Z,W),'Profil':svg(f'<g transform="translate(-50 -78) scale(1.10)">{isaret(Z)}</g>',Z),'TekRenk':tam('#ffffff','#ffffff',Z,Z)}.items():open(f'{o}/TrioFit24_Logo_Vektor_{ad}_v1.svg','w').write(s)
