"""Helper used once to generate the hand-made SVG ornaments (not part of the site)."""
import math
def bez(p0,p1,p2,p3,t):
    x=(1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0]
    y=(1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]
    return x,y
def tang(p0,p1,p2,p3,t):
    a,b=bez(p0,p1,p2,p3,max(0,t-.01)),bez(p0,p1,p2,p3,min(1,t+.01))
    return math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
LEAF="M0 0 C 9 -9 26 -11 38 0 C 26 11 9 9 0 0Z"
def sprig(p0,p1,p2,p3,n,color,stem,scale=1.0,start=.12):
    out=[f'<path d="M{p0[0]} {p0[1]} C{p1[0]} {p1[1]} {p2[0]} {p2[1]} {p3[0]} {p3[1]}" fill="none" stroke="{stem}" stroke-width="2.2" stroke-linecap="round"/>']
    for i in range(n):
        t=start+(1-start)*i/(n-1) if n>1 else .5
        x,y=bez(p0,p1,p2,p3,t); a=tang(p0,p1,p2,p3,t)
        side=40 if i%2 else -40
        s=scale*(1-.35*t)
        out.append(f'<path d="{LEAF}" fill="{color}" transform="translate({x:.1f} {y:.1f}) rotate({a+side:.1f}) scale({s:.2f})"/>')
    x,y=p3;a=tang(p0,p1,p2,p3,1)
    out.append(f'<path d="{LEAF}" fill="{color}" transform="translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({scale*.7:.2f})"/>')
    return "\n".join(out)
def blossom(cx,cy,r,petal,center):
    ps=[f'<ellipse cx="0" cy="{-r*.62:.1f}" rx="{r*.42:.1f}" ry="{r*.62:.1f}" fill="{petal}" transform="translate({cx} {cy}) rotate({k*72})"/>' for k in range(5)]
    return "\n".join(ps)+f'<circle cx="{cx}" cy="{cy}" r="{r*.3:.1f}" fill="{center}"/>'
def berries(pts,c):
    return "\n".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x,y,r in pts)

hero=f'''<svg class="hero-art" viewBox="0 0 520 520" aria-hidden="true" focusable="false">
<circle cx="300" cy="230" r="170" fill="#C99A45" opacity=".18"/>
<circle cx="300" cy="230" r="128" fill="none" stroke="#E9CD8F" stroke-width="1.2" opacity=".6"/>
<circle cx="300" cy="230" r="200" fill="none" stroke="#E9CD8F" stroke-width="1" stroke-dasharray="2 9" opacity=".7"/>
<path d="M300 102 A128 128 0 0 1 428 230" fill="none" stroke="#B65A3C" stroke-width="10" stroke-linecap="round" opacity=".9"/>
{sprig((120,470),(170,360),(230,280),(330,150),11,"#8FA383","#B7C6AA",1.35)}
{sprig((190,480),(260,400),(330,360),(450,330),9,"#E7B9A0","#E7B9A0",1.1)}
{sprig((160,470),(150,380),(170,300),(215,220),8,"#C9D5BE","#C9D5BE",.95)}
{blossom(333,148,30,"#E7B9A0","#C99A45")}
{blossom(452,330,22,"#F5E8D7","#B65A3C")}
{blossom(218,216,18,"#E9CD8F","#56294F")}
{berries([(380,260,6),(395,250,4.5),(372,245,4),(250,330,5),(262,342,3.5),(410,190,4)],"#E9CD8F")}
</svg>'''
open("_hero_art.svg","w").write(hero)

small=f'''<svg viewBox="0 0 520 520">
{sprig((60,470),(120,360),(200,260),(330,150),9,"currentColor","currentColor",1.6)}
</svg>'''
open("_sprig.svg","w").write(small)
