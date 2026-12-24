
import xml.dom.minidom as md
from html import escape
INK,MUTE,LINE="#F8FAFC","#94A3B8","#22304F"
C=[("#67E8F9","#0891B2","#155E75"),("#93C5FD","#2563EB","#1E3A8A"),("#C4B5FD","#7C3AED","#4C1D95"),("#FCD34D","#D97706","#92400E")]
F="font-family='Segoe UI,Helvetica,Arial,sans-serif'"

def T(x,y,s,size=14,fill=INK,w=400,a="start",extra=""):
    return f"<text x='{x}' y='{y}' {F} font-size='{size}' font-weight='{w}' fill='{fill}' text-anchor='{a}' {extra}>{escape(s)}</text>"
def P(pts,fill,extra=""):
    return f"<polygon points='{' '.join(f'{x},{y}' for x,y in pts)}' fill='{fill}' {extra}/>"
def iso(x,y,w,d,h,c):
    """top diamond centred at (x,y-h): half width w, half depth d, height h"""
    y0=y-h
    return (P([(x-w,y0),(x,y0+d),(x,y+d),(x-w,y)],f"url(#l{c})")+P([(x+w,y0),(x,y0+d),(x,y+d),(x+w,y)],C[c][2])
      +P([(x,y0-d),(x+w,y0),(x,y0+d),(x-w,y0)],f"url(#t{c})","stroke='#ffffff' stroke-opacity='.35'"))
def panel(x,y,w,h,c):
    return (f"<rect x='{x}' y='{y+h}' width='{w}' height='14' rx='7' fill='#000' opacity='.45' filter='url(#blur)'/>"
      +"".join(f"<rect x='{x+i}' y='{y+i}' width='{w}' height='{h}' rx='14' fill='{C[c][2]}'/>" for i in range(8,0,-1))
      +f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='14' fill='url(#panel)' stroke='{C[c][1]}' stroke-opacity='.7'/>"
      +f"<rect x='{x+18}' y='{y}' width='56' height='4' rx='2' fill='{C[c][0]}'/>")

def save(name,w,h,body):
    g=lambda i,a,b,v="x2='0' y2='1'":f"<linearGradient id='{i}' x1='0' y1='0' {v}><stop stop-color='{a}'/><stop offset='1' stop-color='{b}'/></linearGradient>"
    defs=g("bg","#0B1228","#050816")+g("panel","#17223F","#0D1530")+"".join(g(f"t{i}",a,b,"x2='1' y2='1'")+g(f"l{i}",b,cc) for i,(a,b,cc) in enumerate(C))
    defs+="<filter id='blur' x='-50%' y='-200%' width='200%' height='500%'><feGaussianBlur stdDeviation='7'/></filter>"
    defs+=f"<radialGradient id='glow'><stop stop-color='#2563EB' stop-opacity='.45'/><stop offset='1' stop-color='#2563EB' stop-opacity='0'/></radialGradient>"
    css="<style>.f{animation:f 5s ease-in-out infinite}@keyframes f{50%{transform:translateY(-7px)}}.d{stroke-dasharray:6 10;animation:d 2s linear infinite}@keyframes d{to{stroke-dashoffset:-32}}@media(prefers-reduced-motion:reduce){.f,.d{animation:none}}</style>"
    s=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{css}<rect width='{w}' height='{h}' rx='22' fill='url(#bg)' stroke='{LINE}'/>{body}</svg>"
    md.parseString(s); open(f"{name}.svg","w").write(s)

# hero
b="".join(f"<path d='M{450+i*40} 250L{450+i*190} 400' stroke='{LINE}'/>" for i in range(-11,12))
b+="".join(f"<path d='M0 {y}H900' stroke='{LINE}' opacity='.7'/>" for y in (262,280,306,344,394))
b+="<ellipse cx='660' cy='230' rx='260' ry='180' fill='url(#glow)'/>"
b+="".join(T(52+i,148+i,"SABIT",88,"#1D4ED8",900,extra="letter-spacing='3'") for i in range(10,0,-1))
b+=T(52,148,"SABIT",88,INK,900,extra="letter-spacing='3'")
b+=T(56,202,"Data Science Undergraduate",23,"#67E8F9",700)+T(56,234,"Analytics, engineering and applied machine learning",15,MUTE)
b+=T(56,284,"Turning data into insight. Building solutions with purpose.",15,INK,600)
b+=iso(660,285,200,85,18,1)
bars=[(600,262,55,0),(660,237,95,1),(720,262,75,2),(600,304,35,2),(660,283,60,3),(720,306,130,0)]
for x,y,h,c in sorted(bars,key=lambda v:v[1]): b+=iso(x,y,27,13,h,c)
pts=[(540,170),(600,128),(660,100),(720,120),(790,55)]
b+="<path class='d' d='M"+" L".join(f"{x} {y}" for x,y in pts)+"' fill='none' stroke='#FCD34D' stroke-width='2.5'/>"
b+="".join(f"<g class='f' style='animation-delay:-{i}s'><circle cx='{x}' cy='{y}' r='12' fill='#FCD34D' opacity='.18'/><circle cx='{x}' cy='{y}' r='5' fill='#FCD34D'/></g>" for i,(x,y) in enumerate(pts))
save("hero",900,400,b)

# toolkit
tools=[("Programming",["Python","SQL"]),("Data analysis",["Pandas","NumPy"]),("Visualization",["Matplotlib","Seaborn"]),
 ("Machine learning",["Scikit-learn","Core ML"]),("Databases",["Relational DBs","SQL querying"]),("Workflow",["Git","GitHub","Jupyter","VS Code"])]
b=T(32,48,"Technical toolkit",26,INK,800)
for i,(n,items) in enumerate(tools):
    x=32+(i%3)*284; y=78+(i//3)*164; c=i%4
    b+=panel(x,y,260,132,c)+T(x+18,y+38,n,17,INK,700)
    cx,cy=x+18,y+56
    for t in items:
        wd=len(t)*8+22
        if cx+wd>x+248: cx,cy=x+18,cy+34
        b+=f"<rect x='{cx}' y='{cy}' width='{wd}' height='26' rx='13' fill='{C[c][2]}' fill-opacity='.55' stroke='{C[c][0]}' stroke-opacity='.6'/>"+T(cx+wd/2,cy+18,t,13,INK,600,"middle"); cx+=wd+8
save("toolkit",900,420,b)

# roadmap: layered 3D stack
steps=[("Python and data analysis","Cleaning and exploring data"),("SQL and databases","Querying relational data"),("Statistics and visualization","Reading patterns, showing them clearly"),("Data engineering and ETL","Moving and shaping data"),("Applied machine learning","Practical modelling")]
b=T(32,48,"Current focus",26,INK,800)+T(32,72,"Built from the foundation up",14,MUTE)+"<ellipse cx='250' cy='330' rx='250' ry='250' fill='url(#glow)'/>"
for i,(n,d) in enumerate(steps):
    y=470-i*78; c=i%4
    b+=iso(250,y,155,58,24,c)+f"<path class='d' d='M405 {y-24}H470' stroke='{C[c][0]}' stroke-width='2'/>"
    b+=panel(478,y-52,380,56,c)+T(498,y-28,n,16,INK,700)+T(498,y-8,d,13,MUTE)
    b+=T(176,y+9,str(i+1),18,INK,800,"middle")
save("roadmap",900,560,b)

# about
cards=[("Explore",["Data analytics, statistical","thinking, applied ML"]),("Build",["A foundation in Python, SQL","and data engineering"]),
 ("Research",["Business and market intelligence,","Bangladesh-focused data"]),("Document",["Learning through practical","projects, step by step"])]
b=T(32,48,"About me",26,INK,800)+T(32,82,"I use data to understand real-world problems and build practical solutions.",16,MUTE)
for i,(n,l) in enumerate(cards):
    x=32+(i%2)*426; y=108+(i//2)*140
    b+=panel(x,y,402,108,i)+T(x+22,y+40,n,19,C[i][0],800)+T(x+22,y+66,l[0],14)+T(x+22,y+88,l[1],14)
    b+="<g class='f'>"+iso(x+352,y+66,28,14,22,i)+"</g>"
save("about",900,400,b)
