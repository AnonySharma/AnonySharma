import textwrap, sys, os, base64, math
from xml.sax.saxutils import escape
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
FONT = "Inter, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

# Palette taken from the avatar: aubergine purples + warm orange
ACC   = "#f59e42"   # orange
ACC2  = "#8b949e"   # neutral
BG0, BG1 = "#0d1117", "#0d1117"
PANEL0, PANEL1 = "#161b22", "#161b22"
MUTED, TEXT = "#8b949e", "#e6edf3"


ICONS = {
 "briefcase": '<path d="M16 20V4a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/><rect width="20" height="14" x="2" y="6" rx="2"/>',
 "cap": '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
 "trophy": '<path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>',
 "code": '<path d="m18 16 4-4-4-4"/><path d="m6 8-4 4 4 4"/><path d="m14.5 4-5 16"/>',
 "bulb": '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
 "music": '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
 "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 "terminal": '<path d="m7 11 2-2-2-2"/><path d="M11 13h4"/><rect width="18" height="18" x="3" y="3" rx="2" ry="2"/>',
}
ICONS.update({
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 "linkedin": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/>',
 "instagram": '<rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/>',
})

def icon(name, cx, cy, size, color, sw=1.8):
    k = size/24
    return (f'<g transform="translate({cx-size/2},{cy-size/2}) scale({k})" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')

_AV = os.path.join(HERE, "..", "assets", "avatar.png")  # reference raster of the avatar; only the retired raster hero embedded it
AVATAR = "data:image/png;base64," + base64.b64encode(open(_AV,"rb").read()).decode() if os.path.exists(_AV) else ""

def hero():
    w, h = 1200, 320
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<defs><clipPath id="r"><rect width="{w}" height="{h}" rx="20"/></clipPath><clipPath id="av"><circle cx="1030" cy="160" r="90"/></clipPath></defs>
<g clip-path="url(#r)">
  <rect width="{w}" height="{h}" fill="{BG0}"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" fill="none" stroke="#30363d"/>
  <text x="80" y="118" font-size="16" font-weight="600" fill="{ACC}" letter-spacing="3">HELLO, I'M</text>
  <text x="80" y="188" font-size="62" font-weight="700" fill="{TEXT}" letter-spacing="-1.2">Ankit Kumar Sharma</text>
  <text x="82" y="236" font-size="23" font-weight="500" fill="{TEXT}">Member of Technical Staff <tspan fill="{MUTED}">at Salesforce</tspan></text>
  <text x="82" y="274" font-size="17" fill="{MUTED}">I build things people actually use. Sometimes before lunch.</text>
  <circle cx="1030" cy="160" r="98" fill="none" stroke="#30363d" stroke-width="2"/>
  <circle cx="1030" cy="160" r="90" fill="#ffffff"/>
  <image href="{AVATAR}" xlink:href="{AVATAR}" x="940" y="70" width="180" height="180" clip-path="url(#av)"/>
</g>
</svg>'''

def facts():
    items = [("Rank 61","ICPC '21 Regionalist"),("50","freshers mentored at COPS"),("2.5s → 300ms","page load cut at Sogage"),("IIT (BHU)","B.Tech CSE, class of '23")]
    w, h, gap = 1200, 124, 16
    tw = (w - gap*3)/4
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">']
    for i,(big,cap) in enumerate(items):
        x = i*(tw+gap)
        s.append(f'<g transform="translate({x},0)"><rect x="0.5" y="0.5" width="{tw-1}" height="{h-1}" rx="16" fill="{PANEL0}" stroke="#30363d"/>'
                 f'<rect x="26" y="26" width="26" height="3" rx="1.5" fill="{ACC}"/>'
                 f'<text x="26" y="72" font-size="32" font-weight="700" fill="{TEXT}" letter-spacing="-0.6">{escape(big)}</text>'
                 f'<text x="26" y="98" font-size="15" fill="{MUTED}">{escape(cap)}</text></g>')
    s.append('</svg>')
    return "".join(s)

def now():
    items=[("Shipping","Glow"),("Polishing","WhatTheFret"),("Growing","Virasat"),("Exploring","agent workflows")]
    w,h=1200,64
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
         f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="{PANEL0}" stroke="#30363d"/>',
         f'<text x="28" y="39" font-size="13" font-weight="700" letter-spacing="2.5" fill="{ACC}">NOW</text><rect x="86" y="20" width="1" height="24" fill="#30363d"/>']
    x=116
    for k,(verb,what) in enumerate(items):
        out.append(f'<text x="{x}" y="39" font-size="17" fill="{MUTED}">{escape(verb)} <tspan font-weight="700" fill="{TEXT}">{escape(what)}</tspan></text>')
        x += (len(verb)+len(what)+1)*9.6 + 30
        if k < len(items)-1:
            out.append(f'<rect x="{x-15}" y="20" width="1" height="24" fill="#30363d"/>')
    out.append('</svg>')
    return "".join(out)

# ---------- card illustrations (region x 385-555, y 30-175) ----------
def art_bulb(a):
    rays = "".join(f'<line x1="{470+66*math.cos(t):.1f}" y1="{100+66*math.sin(t):.1f}" x2="{470+80*math.cos(t):.1f}" y2="{100+80*math.sin(t):.1f}"/>' for t in [i*0.5236-3.1416 for i in range(7)])
    return f"""<g>
  <circle cx="470" cy="100" r="62" fill="{a}" fill-opacity="0.12"></circle>
  <g stroke="{a}" stroke-width="3" stroke-linecap="round" opacity="0.7">{rays}</g>
  <path d="M470 62c-20 0-34 15-34 33 0 12 6 20 13 28 4 5 6 9 6 14h30c0-5 2-9 6-14 7-8 13-16 13-28 0-18-14-33-34-33z" fill="{a}" fill-opacity="0.28" stroke="{a}" stroke-width="3" stroke-linejoin="round"/>
  <path d="M455 143h30M458 153h24" stroke="{a}" stroke-width="3.5" stroke-linecap="round"/>
  <path d="M462 112c0-8 4-14 8-14s8 6 8 14" fill="none" stroke="{a}" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="522" cy="56" r="7" fill="#8b949e"/><circle cx="426" cy="64" r="6" fill="#6e7681"/><circle cx="530" cy="140" r="5" fill="#6e7681"/>
</g>"""

def art_fretboard(a):
    # horizontal guitar neck: nut, fret wires, 6 strings, inlay dot, G-chord finger dots
    x0,y0,dx,dy = 402,44,34,20
    nx1 = x0+4*dx
    g=[f'<rect x="{x0-4}" y="{y0-14}" width="{4*dx+20}" height="{5*dy+28}" rx="8" fill="#ffffff" fill-opacity="0.05" stroke="#ffffff" stroke-opacity="0.18"/>']
    # fret wires
    for j in range(1,5): g.append(f'<line x1="{x0+j*dx}" y1="{y0-8}" x2="{x0+j*dx}" y2="{y0+5*dy+8}" stroke="#ffffff" stroke-opacity="0.32" stroke-width="2"/>')
    # nut
    g.append(f'<rect x="{x0-3}" y="{y0-10}" width="6" height="{5*dy+20}" rx="2" fill="#ffffff" fill-opacity="0.75"/>')
    # inlay marker at fret 3, between strings 3 and 4
    g.append(f'<circle cx="{x0+2.5*dx}" cy="{y0+2.5*dy}" r="5" fill="#ffffff" fill-opacity="0.14"/>')
    # strings, thick (low E) to thin (high e)
    for i in range(6): g.append(f'<line x1="{x0}" y1="{y0+i*dy}" x2="{nx1}" y2="{y0+i*dy}" stroke="#ffffff" stroke-opacity="{0.62-i*0.05:.2f}" stroke-width="{2.6-i*0.38:.2f}" stroke-linecap="round"/>')
    # open-string rings left of the nut (strings 3,4,5 open)
    for i in (2,3,4): g.append(f'<circle cx="{x0-14}" cy="{y0+i*dy}" r="4.5" fill="none" stroke="#ffffff" stroke-opacity="0.55" stroke-width="1.6"/>')
    # fingered notes: (fret, string row, finger)
    for f,i,fn in [(3,0,"3"),(2,1,"2"),(3,5,"4")]:
        cx,cy = x0+(f-0.5)*dx, y0+i*dy
        g.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{a}"/><text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="11" font-weight="800" fill="#1b1224">{fn}</text>')
    # fret numbers
    for f in (1,2,3,4): g.append(f'<text x="{x0+(f-0.5)*dx}" y="{y0+5*dy+26}" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff" fill-opacity="0.4">{f}</text>')
    return "<g>"+"".join(g)+"</g>"

def art_tree(a):
    nodes={"r":(470,52),"a":(425,100),"b":(515,100),"c":(400,150),"d":(448,150),"e":(515,150)}
    edges=[("r","a"),("r","b"),("a","c"),("a","d"),("b","e")]
    g=[]
    for u,v in edges:
        (x1,y1),(x2,y2)=nodes[u],nodes[v]
        g.append(f'<path d="M{x1} {y1}C{x1} {(y1+y2)/2} {x2} {(y1+y2)/2} {x2} {y2}" fill="none" stroke="{a}" stroke-opacity="0.55" stroke-width="2.5"/>')
    cols={"r":a,"a":"#8b949e","b":"#8b949e","c":"#c9d1d9","d":"#c9d1d9","e":"#c9d1d9"}
    for n,(x,y) in nodes.items():
        r=16 if n=="r" else 13
        g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{BG0}" stroke="{cols[n]}" stroke-width="3"/><circle cx="{x}" cy="{y-3}" r="4" fill="{cols[n]}"/><path d="M{x-7} {y+7}a7 6 0 0 1 14 0" fill="{cols[n]}"/>')
    g.append(f'<circle cx="470" cy="52" r="16" fill="none" stroke="{a}" stroke-width="2"></circle>')
    return "<g>"+"".join(g)+"</g>"

def art_window(a):
    return f"""<g>
  <rect x="385" y="48" width="170" height="112" rx="12" fill="#0f0813" stroke="#ffffff" stroke-opacity="0.2"/>
  <path d="M385 60a12 12 0 0 1 12-12h146a12 12 0 0 1 12 12v12H385z" fill="#ffffff" fill-opacity="0.07"/>
  <circle cx="400" cy="60" r="3.5" fill="#8b949e"/><circle cx="412" cy="60" r="3.5" fill="#c9d1d9"/><circle cx="424" cy="60" r="3.5" fill="#6e7681"/>
  <path d="M398 90l8 6-8 6" fill="none" stroke="{a}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="414" y="93" width="70" height="6" rx="3" fill="#ffffff" fill-opacity="0.7"/>
  <rect x="398" y="114" width="110" height="5" rx="2.5" fill="{a}" fill-opacity="0.6"/>
  <rect x="398" y="127" width="80" height="5" rx="2.5" fill="#ffffff" fill-opacity="0.25"/>
  <rect x="398" y="140" width="96" height="5" rx="2.5" fill="#ffffff" fill-opacity="0.25"/>
  <rect x="490" y="89" width="9" height="15" rx="2" fill="{a}"></rect>
</g>"""

def art_receipt(a):
    M = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"
    x0, x1 = 392, 548
    # wallet strips peeking out under the receipt
    wallet = ""
    for k,(nm,amt,c0,c1) in enumerate([("HDFC","83,546","#2a5aa8","#1b3c75"),("ICICI","7,065","#a85a1c","#6e3a12"),("SBI","55,925","#2a7f9c","#1b566b"),("AXIS","0","#a3236b","#6b1546")]):
        y = 152 + k*9
        wallet += (f'<rect x="{x0+4}" y="{y}" width="{x1-x0-8}" height="26" rx="5" fill="{c0}"/>'
                   f'<text x="{x0+12}" y="{y+7}" font-family="{M}" font-size="5.6" font-weight="700" fill="#fff" fill-opacity="0.92">{nm}</text>'
                   f'<text x="{x1-12}" y="{y+7}" font-family="{M}" font-size="5.6" fill="#fff" fill-opacity="0.85" text-anchor="end">\u20b9{amt}</text>')
    # torn bottom edge
    n = (x1-x0)//5
    zig = "".join(f"L{x1-i*5-2.5} 151L{x1-i*5-5} 147" for i in range(n))
    paper = f"M{x0} 46H{x1}V147{zig}Z"
    # barcode
    import random
    rnd = random.Random(7); bx = x0+10; bars = ""
    while bx < x1-10:
        w = rnd.choice([0.8,0.8,1.4,2.2]); bars += f'<rect x="{bx:.1f}" y="130" width="{w}" height="9" fill="#d9d3c2" fill-opacity="0.85"/>'; bx += w + rnd.choice([0.9,1.3,1.8])
    def leader(y, name, amt):
        return (f'<text x="{x0+10}" y="{y}" font-family="{M}" font-size="6.4" fill="#e6dfcf">{name}</text>'
                f'<line x1="{x0+52}" y1="{y-1.5}" x2="{x1-40}" y2="{y-1.5}" stroke="#d9d3c2" stroke-opacity="0.35" stroke-width="0.8" stroke-dasharray="0.1 3" stroke-linecap="round"/>'
                f'<text x="{x1-10}" y="{y}" font-family="{M}" font-size="6.4" fill="#e6dfcf" text-anchor="end">\u20b9{amt}</text>')
    mark = "".join(f'<path d="M{x0+11+k*3.4} 55v9"/>' for k in range(4)) + f'<path d="M{x0+8} 65L{x0+23} 54"/>'
    return f"""<g>
  <g>{wallet}</g>
  <path d="{paper}" fill="#1c1b17" stroke="#ffffff" stroke-opacity="0.14" stroke-width="0.8"/>
  <g stroke="{a}" stroke-width="1.3" stroke-linecap="round" fill="none">{mark}</g>
  <text x="{x0+30}" y="63" font-family="{M}" font-size="8" font-weight="700" fill="#e6dfcf" letter-spacing="2.2">TALLY</text>
  <text x="{x1-10}" y="63" font-family="{M}" font-size="5.2" fill="#e6dfcf" fill-opacity="0.55" text-anchor="end" letter-spacing="0.6">FRI, 25 DEC</text>
  <line x1="{x0+10}" y1="72" x2="{x1-10}" y2="72" stroke="#d9d3c2" stroke-opacity="0.3" stroke-width="0.8" stroke-dasharray="0.1 3" stroke-linecap="round"/>
  {leader(86,"Blue Tokai","240")}
  {leader(99,"Zepto","612")}
  <text x="{x0+10}" y="113" font-family="{M}" font-size="7" font-weight="700" fill="#f4eede" letter-spacing="1">TOTAL</text>
  <text x="{x1-10}" y="113" font-family="{M}" font-size="7" font-weight="700" fill="#f4eede" text-anchor="end">\u20b9852</text>
  <g transform="rotate(-5 {x0+84} 110)"><rect x="{x0+58}" y="104.5" width="52" height="11" rx="1.6" fill="#1c1b17" stroke="{a}" stroke-width="0.9"/><text x="{x0+84}" y="112.1" font-family="{M}" font-size="4.6" font-weight="700" fill="{a}" text-anchor="middle" letter-spacing="0.8">ALL TAGGED</text></g>
  {bars}
</g>"""

def card(emoji, title, desc, chips, accent, cta, art=""):
    w, h = 580, 250
    lines = textwrap.wrap(desc, 40)
    assert len(lines) <= 3 and " ".join(lines) == desc, (title, lines)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<defs>
  <linearGradient id="c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL0}"/><stop offset="1" stop-color="{BG0}"/></linearGradient>
  <radialGradient id="glow" cx="1" cy="0" r="1"><stop offset="0" stop-color="{accent}" stop-opacity="0.55"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
  <clipPath id="r"><rect width="{w}" height="{h}" rx="22"/></clipPath>
</defs>
<g clip-path="url(#r)">
  <rect width="{w}" height="{h}" fill="url(#c)"/>
  
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="22" fill="none" stroke="#30363d"/>
  <rect x="32" y="32" width="58" height="58" rx="16" fill="#21262d" stroke="#30363d"/>
  {icon(emoji,61,61,28,accent)}
  <text x="108" y="70" font-size="30" font-weight="800" fill="#ffffff" letter-spacing="-0.5">{escape(title)}</text>''']
    for i,l in enumerate(lines):
        parts.append(f'<text x="32" y="{124+i*24}" font-size="16" fill="#d6cbe0">{escape(l)}</text>')
    x = 32
    for c in chips:
        cw = len(c)*7.6 + 26
        parts.append(f'<g transform="translate({x},190)"><rect width="{cw}" height="30" rx="15" fill="#ffffff" fill-opacity="0.07" stroke="#ffffff" stroke-opacity="0.15"/><text x="{cw/2}" y="20" font-size="13" font-weight="600" fill="{TEXT}" text-anchor="middle">{escape(c)}</text></g>')
        x += cw + 10
    cw = len(cta)*8.2 + 34
    parts.append(f'<g transform="translate({w-32-cw},190)"><rect width="{cw}" height="30" rx="15" fill="{accent}"/><text x="{cw/2}" y="20" font-size="13" font-weight="700" fill="#1a0d00" text-anchor="middle">{escape(cta)}</text></g>')
    parts.append(art)
    parts.append('</g></svg>')
    return "".join(parts)

def timeline():
    W = 1200
    WORK, EDU, COMM = ACC, ACC2, "#8b949e"
    E = [
     ("Aug 2025 – Now","Member of Technical Staff","Salesforce",WORK,[
        "Owns customer-facing scale work and AI-agent products across Manufacturing Cloud.",
        "Built a RAG-grounded Guided AI Case Assistant on Agentforce, featured on the Dreamforce 2026 mainstage.",
        "Re-architected a 2,000-row-capped data grid to cursor pagination; large saves went from minutes to under two."]),
     ("Jun 2023 – Aug 2025","Associate Member of Technical Staff","Salesforce",WORK,[
        "Delivered Manufacturing Cloud features, including Sales Agreements and rebate management.",
        "Built a production Agentforce agent that explains complex rebate structures to program managers."]),
     ("Dec 2022 – Apr 2023","Full Stack Developer","Scapia",WORK,[
        "Worked on the travel-now-pay-later vertical with Spring Boot and Flutter."]),
     ("Jun – Jul 2022","Software Developer (Summer)","Salesforce",WORK,[
        "Designed an Energy & Utilities Cloud platform from scratch, from data model to APIs to frontend."]),
     ("Nov 2021 – Oct 2022","Full-stack Developer","Sogage Software",WORK,[
        "Integrated Facebook and Instagram APIs; cut page-load time from 2.5s to 300ms."]),
     ("Nov 2021 – Nov 2022","Technical Content Curator","HackerRank",COMM,[
        "Wrote coding questions that went on to be used in interviews at companies like Amazon."]),
     ("2021","ICPC Regionalist","Rank 61",EDU,[]),
     ("Dec 2019 – Mar 2023","Core Member","Club of Programmers, IIT (BHU)",COMM,[
        "Mentored 50 freshers in competitive programming; taught DSA on the COPS YouTube channel."]),
     ("2019 – 2023","B.Tech, Computer Science & Engineering","IIT (BHU) Varanasi",EDU,[]),
    ]
    top, gapy = 48, 26
    ys=[]; y=top
    for e in E:
        ys.append(y); y += 30 + 24*len(e[4]) + (0 if e[4] else 0) + gapy
    H = y - gapy + 40
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">',
       f'<defs><linearGradient id="p" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL0}"/><stop offset="1" stop-color="{PANEL1}"/></linearGradient>',
       f'<linearGradient id="spine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACC}"/><stop offset="1" stop-color="{ACC2}"/></linearGradient></defs>',
       f'<rect width="{W}" height="{H}" rx="24" fill="url(#p)" stroke="#30363d"/>']
    s.append(f'<rect x="268" y="{top-6}" width="3" height="{H-top-26}" rx="1.5" fill="url(#spine)" fill-opacity="0.55"/>')
    for (date,role,org,col,lines),y in zip(E,ys):
        s.append(f'<text x="240" y="{y+7}" font-size="15" font-weight="600" fill="{MUTED}" text-anchor="end">{escape(date)}</text>')
        s.append(f'<circle cx="269.5" cy="{y+11}" r="8" fill="{ACC if date.startswith("Aug 2025") else "#484f58"}"></circle><circle cx="269.5" cy="{y+11}" r="3.5" fill="{BG0}"/>')
        s.append(f'<text x="304" y="{y+17}" font-size="19" font-weight="700" fill="#ffffff">{escape(role)} <tspan font-weight="500" fill="{MUTED}">· {escape(org)}</tspan></text>')
        for i,l in enumerate(lines):
            s.append(f'<text x="304" y="{y+43+i*24}" font-size="15.5" fill="#d6cbe0">{escape(l)}</text>')
    s.append('</svg>')
    return "".join(s)

# Only the images the README references are written; older experiments in this file are skipped.
USED = {'avatar.svg', 'id.svg', 'hero.svg', 'now.svg', 'poster-virasat.svg', 'link-portfolio.svg', 'link-linkedin.svg', 'poster-whatthefret.svg', 'poster-tally.svg', 'timeline.svg', 'stack.svg', 'poster-glow.svg', 'poster-portfolio.svg'}

def wr(name, data):
    if name in USED:
        open(os.path.join(OUT,name),"w").write(data)

wr("card-glow.svg", card("bulb","Glow","Control Philips WiZ bulbs from your phone, straight over your local network. Includes a CLI and web UI.",["React Native","TypeScript"],"#f59e42","View project →",art_bulb("#f59e42")))
wr("card-whatthefret.svg", card("music","WhatTheFret","Music theory, finally visual. Triad logic mapped straight onto the guitar neck so it actually clicks.",["TypeScript","Web"],"#f59e42","View project →",art_fretboard("#f59e42")))
wr("card-virasat.svg", card("users","Virasat","A family heritage platform for preserving stories, memories, photos and lineage for the next generation.",["JavaScript","Web"],"#f59e42","Live demo →",art_tree("#f59e42")))
wr("card-portfolio.svg", card("terminal","Portfolio","My personal site, built around an interactive terminal. Poke around, there's more to it than it looks.",["React","TypeScript","Tailwind"],"#f59e42","Visit site →",art_window("#f59e42")))

# ---------- buttons ----------
def button(fn, label, color, ico=None, primary=False):
    tw = len(label)*8.3
    lead = 22 if ico else 0
    w = int(22 + lead + tw + 22); h = 42
    if primary:
        bg = f'<rect width="{w}" height="{h}" rx="21" fill="{ACC}"/>'; fg = "#1a0d00"; mark = "#1a0d00"
    else:
        bg = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20.5" fill="#161b22" stroke="#30363d"/>'; fg = TEXT; mark = MUTED
    m = icon(ico, 33, h/2, 18, mark, 2) if ico else ''
    wr(fn, f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">{bg}{m}<text x="{22+lead}" y="{h/2+5}" font-size="14.5" font-weight="700" fill="{fg}">{escape(label)}</text></svg>""")

BUTTONS = [
 ("btn-portfolio.svg","Portfolio",ACC,"globe",True),
 ("btn-linkedin.svg","LinkedIn","#4aa3ff","linkedin",False),
 ("btn-instagram.svg","Instagram","#ff6b8b","instagram",False),
 ("btn-codeforces.svg","Codeforces","#4aa8e0",None,False),
 ("btn-stackoverflow.svg","Stack Overflow","#f58025",None,False),
 ("btn-leetcode.svg","LeetCode","#ffa116",None,False),
 ("btn-codechef.svg","CodeChef","#c9a27e",None,False),
 ("btn-hackerrank.svg","HackerRank","#2ee66f",None,False),
 ("btn-geeksforgeeks.svg","GeeksforGeeks","#3fb866",None,False),
]

# ---------- divider ----------
def divider():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="24" viewBox="0 0 1200 24"><rect x="0" y="11" width="1200" height="1" fill="#30363d"/></svg>"""

# ---------- toolbox ----------
def toolbox():
    W = 1200
    groups = [
     ("Languages", [("TypeScript","#3178c6"),("JavaScript","#f7df1e"),("Java","#f89820"),("Python","#4b8bbe"),("C++","#659ad2"),("C","#a8b9cc"),("Dart","#00b4ab"),("Bash","#4eaa25")]),
     ("Frontend & Mobile", [("React","#61dafb"),("React Native","#61dafb"),("Flutter","#54c5f8"),("Tailwind CSS","#38bdf8"),("Android","#3ddc84")]),
     ("Backend & Data", [("Spring Boot","#6db33f"),("Django","#44b78b"),("GraphQL","#e535ab"),("PostgreSQL","#4f8fc0"),("MySQL","#4479a1"),("Firebase","#ffca28")]),
     ("Platform & Tools", [("Salesforce","#00a1e0"),("Agentforce","#8b949e"),("AWS","#ff9900"),("Git","#f05032"),("Linux","#fcc624"),("Heroku","#9b7bd8"),("Postman","#ff6c37")]),
    ]
    X0, XMAX, CH, GAP = 270, 1150, 36, 10
    out = []
    # header strip
    out.append(f'<text x="40" y="52" font-size="13" font-weight="700" letter-spacing="2" fill="{MUTED}">STRONGEST AT</text>')
    x = 270
    for t in ["System design & scalability","GraphQL","Accessibility"]:
        cw = len(t)*8.4+34
        out.append(f'<g transform="translate({x},30)"><rect width="{cw}" height="34" rx="17" fill="{ACC}" fill-opacity="0.14" stroke="{ACC}" stroke-opacity="0.7"/><text x="{cw/2}" y="22" font-size="14.5" font-weight="700" fill="{ACC}" text-anchor="middle">{escape(t)}</text></g>')
        x += cw + 12
    y = 100
    out.append(f'<rect x="40" y="{y-14}" width="{W-80}" height="1" fill="#ffffff" fill-opacity="0.10"/>')
    y += 8
    for gi,(label,items) in enumerate(groups):
        out.append(f'<text x="40" y="{y+23}" font-size="13" font-weight="700" letter-spacing="1.5" fill="{MUTED}">{escape(label.upper())}</text>')
        cx = X0; cy = y
        for name,col in items:
            cw = len(name)*8.9 + 34
            if cx + cw > XMAX: cx = X0; cy += CH + GAP
            out.append(f'<g transform="translate({cx:.1f},{cy})"><rect width="{cw:.1f}" height="{CH}" rx="18" fill="#ffffff" fill-opacity="0.06" stroke="#30363d"/><text x="{cw/2:.1f}" y="{CH/2+5}" font-size="15" font-weight="600" fill="{TEXT}" text-anchor="middle">{escape(name)}</text></g>')
            cx += cw + GAP
            assert cx - GAP <= XMAX + 1, name
        y = cy + CH + 22
        if gi < len(groups)-1: out.append(f'<rect x="40" y="{y-11}" width="{W-80}" height="1" fill="#ffffff" fill-opacity="0.07"/>')
    H = y + 6
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL0}"/><stop offset="1" stop-color="{BG0}"/></linearGradient>
<radialGradient id="g" cx="1" cy="0" r="1"><stop offset="0" stop-color="{ACC2}" stop-opacity="0.35"/><stop offset="1" stop-color="{ACC2}" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="24"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="url(#b)"/>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="#30363d"/>
{"".join(out)}</g></svg>"""

# ---------- closing card ----------
def closing():
    W,H = 1200,230
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG0}"/></linearGradient>
<radialGradient id="o" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{ACC}" stop-opacity="0.45"/><stop offset="1" stop-color="{ACC}" stop-opacity="0"/></radialGradient>
<radialGradient id="v" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{ACC2}" stop-opacity="0.45"/><stop offset="1" stop-color="{ACC2}" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect width="{W}" height="{H}" rx="26"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="url(#b)"/>


<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="26" fill="none" stroke="#30363d"/>
<text x="600" y="72" font-size="14" font-weight="700" letter-spacing="3.5" fill="{ACC}" text-anchor="middle">LET'S BUILD SOMETHING</text>
<text x="600" y="132" font-size="46" font-weight="800" fill="#ffffff" letter-spacing="-1" text-anchor="middle">Got an interesting problem?</text>
<text x="600" y="176" font-size="19" fill="{MUTED}" text-anchor="middle">I like turning ideas into things people actually use. Say hi.</text>
</g></svg>"""

for b in BUTTONS: button(*b)
wr("divider.svg", divider()); wr("toolbox.svg", toolbox()); wr("closing.svg", closing())
def artsvg(inner):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="190" height="164" viewBox="375 14 190 164"><rect x="375" y="14" width="190" height="164" rx="16" fill="{BG0}" stroke="#30363d"/>{inner}</svg>"""
wr("art-glow.svg", artsvg(art_bulb(ACC))); wr("art-whatthefret.svg", artsvg(art_fretboard(ACC)))
wr("art-virasat.svg", artsvg(art_tree(ACC))); wr("art-portfolio.svg", artsvg(art_window(ACC)))
# ================= v3: calm, work-first =================
ICONS.update({
 "layout": '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/>',
 "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
})
ICONS["sparkles"]='<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/>'
ICONS["sun"]='<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>'
ICONS["moon"]='<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/>'
def _smooth(pts):
    """Catmull-Rom through pts -> cubic bezier path segments (no leading M)."""
    out=[]
    for i in range(len(pts)-1):
        p0=pts[max(i-1,0)]; p1=pts[i]; p2=pts[i+1]; p3=pts[min(i+2,len(pts)-1)]
        c1=(p1[0]+(p2[0]-p0[0])/6, p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6, p2[1]-(p3[1]-p1[1])/6)
        out.append(f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return "".join(out)

def avatar_vec(cx, cy, r, uid="a", full=False):
    """Vector hooded avatar built from clean geometry measured off the original (egg-shaped hood, rounded face, flat shoulders, two laces), on a warm orange ripple background."""
    k = 2*r/320
    shoulders = "M39 330V271A46 46 0 0 1 85 225H235A46 46 0 0 1 281 271V330Z"
    if full: shoulders = "M39 310V271A46 46 0 0 1 85 225H235A46 46 0 0 1 281 271V310A10 10 0 0 1 271 320H49A10 10 0 0 1 39 310Z"
    hood = "M57 143A103 143 0 0 1 263 143C263 178 255 200 237 217Q215 233 187 238H133Q105 233 83 217C65 200 57 178 57 143Z"
    face = "M94 151A66 66 0 0 1 226 151V172C226 206 208 225 187 236V247A27 27 0 0 1 133 247V236C112 225 94 206 94 172Z"
    lace_l = "M113 227L132 240V272.5A9.5 9.5 0 0 1 113 272.5Z"
    lace_r = "M207 227L188 240V272.5A9.5 9.5 0 0 0 207 272.5Z"
    def two(path, left, right):
        return (f'<path d="{path}" fill="{left}"/><path d="{path}" fill="{right}" clip-path="url(#{uid}rh)"/>')
    if full:
        return (f'<defs><clipPath id="{uid}rh"><rect x="160" y="0" width="160" height="330"/></clipPath></defs>'
            f'<g transform="translate({cx-r},{cy-r}) scale({k:.5f})">'
            + two(shoulders,"#613d5c","#4b2746") + two(hood,"#613d5c","#4b2746") + two(face,"#4b2746","#351b33")
            + f'<path d="{lace_l}" fill="#edf5ff"/><path d="{lace_r}" fill="#d0e4e7"/>' + '</g>')
    return (f'<defs><clipPath id="{uid}c"><circle cx="160" cy="160" r="160"/></clipPath><clipPath id="{uid}rh"><rect x="160" y="0" width="160" height="330"/></clipPath></defs>'
        f'<g transform="translate({cx-r},{cy-r}) scale({k:.5f})"><g clip-path="url(#{uid}c)">'
        '<rect width="320" height="320" fill="#ffffff"/>'
        '<circle cx="14" cy="26" r="58" fill="#e69a53"/>'
        '<circle cx="268" cy="216" r="20" fill="#e69a53"/><circle cx="262" cy="52" r="8" fill="#e69a53"/><circle cx="46" cy="262" r="7" fill="#e69a53"/>'
        + two(shoulders,"#613d5c","#4b2746")
        + two(hood,"#613d5c","#4b2746") 
        + two(face,"#4b2746","#351b33") + f'<path d="{lace_l}" fill="#edf5ff"/><path d="{lace_r}" fill="#d0e4e7"/>' +
        '</g></g>')

def hero3():
    w,h = 1200,360
    def pill(x,ic,lab,val,wd):
        return (f'<g transform="translate({x},276)"><rect width="{wd}" height="44" rx="22" fill="#ffffff" fill-opacity="0.07" stroke="#ffffff" stroke-opacity="0.14"/>'
                +icon(ic,26,22,20,ACC,2)+
                f'<text x="48" y="27" font-size="12" font-weight="800" letter-spacing="2" fill="{ACC}">{lab}</text>'
                f'<text x="{48+len(lab)*9.2+12:.0f}" y="28" font-size="16" fill="#e6dcf0">{escape(val)}</text></g>')
    import math
    flow=""
    for k in range(9):
        y0=10+k*40; amp=34+k*3; ph=k*0.5
        d=f"M-20 {y0+18:.0f} C 260 {y0-amp:.0f}, 520 {y0+amp+30:.0f}, 800 {y0+8:.0f} S 1100 {y0-amp:.0f}, 1220 {y0+14:.0f}"
        hot = k in (2,6)
        flow+=f'<path d="{d}" fill="none" stroke="{"#f59e42" if hot else "#ffffff"}" stroke-opacity="{0.16 if hot else 0.055}" stroke-width="{1.6 if hot else 1.2}"/>'
    def tile(deg,rad,size,ic,rot):
        x=965+rad*math.cos(math.radians(deg)); y=190+rad*math.sin(math.radians(deg)); hs=size/2
        return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot})"><rect x="{-hs}" y="{-hs+4}" width="{size}" height="{size}" rx="{size*0.28:.0f}" fill="#000000" fill-opacity="0.22"/>'
                f'<rect x="{-hs}" y="{-hs}" width="{size}" height="{size}" rx="{size*0.28:.0f}" fill="#1b1224" stroke="{ACC}" stroke-opacity="0.5" stroke-width="1.4"/>'
                +icon(ic,0,0,size*0.5,ACC,1.8)+'</g>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
<defs><clipPath id="r"><rect width="{w}" height="{h}" rx="24"/></clipPath></defs>
<g clip-path="url(#r)">
  <rect width="{w}" height="{h}" fill="#1b1224"/>
  {flow}
  <circle cx="965" cy="190" r="250" fill="#251a31"/>
  <circle cx="965" cy="190" r="178" fill="#2f2040"/>
  <circle cx="965" cy="190" r="178" fill="none" stroke="#ffffff" stroke-opacity="0.10" stroke-width="1.5"/>
  <text x="84" y="104" font-size="22" font-weight="600" fill="{ACC}">Hi, I'm Ankit.</text>
  <text x="82" y="176" font-size="58" font-weight="800" fill="#ffffff" letter-spacing="-1.4">I build things</text>
  <text x="82" y="242" font-size="58" font-weight="800" fill="#ffffff" letter-spacing="-1.4">people actually use.</text>
  {pill(84,"sun","BY DAY","Salesforce engineer",272)}
  {pill(372,"moon","BY NIGHT","Build the app I couldn't find",368)}
  {avatar_vec(965,190,116)}
  <circle cx="965" cy="190" r="118.5" fill="none" stroke="#2f2040" stroke-width="3"/>
  {tile(215,178,60,"bulb",-8)}{tile(325,178,56,"sparkles",7)}{tile(150,178,50,"music",-6)}{tile(35,178,56,"users",6)}{tile(181,176,44,"code",-5)}{tile(357,176,44,"layout",8)}
  {tile(200,232,38,"terminal",-9)}{tile(30,232,38,"wrench",9)}{tile(322,232,36,"trophy",-6)}
</g></svg>"""

def poster(title, desc, tech, cta, tint, art, arrow=True):
    w,h = 580,290
    lines = textwrap.wrap(desc, 33)
    assert len(lines) <= 3 and " ".join(lines) == desc, (title, lines)
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">',
         f'<defs><clipPath id="r"><rect width="{w}" height="{h}" rx="22"/></clipPath></defs><g clip-path="url(#r)">',
         f'<rect width="{w}" height="{h}" fill="{tint}"/>',
         f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="22" fill="none" stroke="#ffffff" stroke-opacity="0.08"/>',
         f'<g transform="translate(-137,6) scale(1.25)">{art}</g>',
         f'<text x="36" y="78" font-size="32" font-weight="800" fill="#ffffff" letter-spacing="-0.6">{escape(title)}</text>']
    for i,l in enumerate(lines): out.append(f'<text x="36" y="{118+i*26}" font-size="17" fill="#d8cde4">{escape(l)}</text>')
    out.append(f'<text x="36" y="236" font-size="14" fill="#9d8fad">{escape(tech)}</text>')
    out.append(f'<text x="36" y="262" font-size="15" font-weight="700" fill="{ACC}">{escape(cta)}{" →" if arrow else ""}</text>')
    out.append('</g></svg>')
    return "".join(out)

wr("hero.svg", hero3())
wr("poster-glow.svg", poster("Glow","Control Philips WiZ bulbs from your phone, straight over your local network.","React Native · TypeScript","View project","#2a1b36",art_bulb(ACC)))
wr("poster-whatthefret.svg", poster("WhatTheFret","Music theory, finally visual. Triads mapped onto the guitar neck so it clicks.","React · TypeScript · Web Audio","Try the live app","#2b1e1c",art_fretboard(ACC)))
wr("poster-tally.svg", poster("Tally","Every UPI payment, tagged. All on your phone, with no internet permission.","Android · Kotlin · Expo","Private project","#2b1e1c",art_receipt(ACC),arrow=False))
wr("poster-virasat.svg", poster("Virasat","A family heritage platform for keeping stories, photos and lineage alive.","JavaScript · Web","Try the live demo","#2b1e1c",art_tree(ACC)))
wr("poster-portfolio.svg", poster("Portfolio","An interactive terminal, a 3D starfield and 38 hidden achievements. Poke around.","React · Three.js · Tailwind","Visit the site","#2a1b36",art_window(ACC)))
# ================= v3 visual sections =================
ICONS.update({
 "layout": '<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/>',
 "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
 "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
})
PAN = "#1b1224"; T1 = "#2a1b36"; T2 = "#2b1e1c"

def idstrip():
    w,h = 1200,72
    parts = [("name","Ankit Kumar Sharma"),("briefcase","Member of Technical Staff · Salesforce"),("cap","IIT (BHU) Varanasi")]
    widths = [len(parts[0][1])*12.4+4, 30+len(parts[1][1])*8.0, 30+len(parts[2][1])*8.0]
    gap = 56
    x = (w - (sum(widths)+gap*2))/2
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}"><rect width="{w}" height="{h}" rx="20" fill="{T2}"/><rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" fill="none" stroke="#ffffff" stroke-opacity="0.08"/>']
    for k,((ic,t),wd) in enumerate(zip(parts,widths)):
        if ic=="name":
            out.append(f'<text x="{x:.1f}" y="46" font-size="24" font-weight="800" fill="#ffffff" letter-spacing="-0.4">{escape(t)}</text>')
        else:
            out.append(icon(ic, x+10, 36, 20, ACC, 2)+f'<text x="{x+28:.1f}" y="42" font-size="18" fill="#d8cde4">{escape(t)}</text>')
        x += wd
        if k < 2:
            out.append(f'<rect x="{x+gap/2:.1f}" y="22" width="1" height="28" fill="#ffffff" fill-opacity="0.14"/>')
            x += gap
    out.append('</svg>')
    return "".join(out)

def now3():
    w,h = 1200,104
    items=[("SHIPPING","Glow"),("POLISHING","WhatTheFret"),("GROWING","Virasat"),("EXPLORING","Agent workflows")]
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}"><rect width="{w}" height="{h}" rx="22" fill="{T1}"/><rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="22" fill="none" stroke="#ffffff" stroke-opacity="0.08"/>',
         f'<text x="44" y="46" font-size="13" font-weight="800" letter-spacing="3" fill="{ACC}">RIGHT</text><text x="44" y="68" font-size="13" font-weight="800" letter-spacing="3" fill="{ACC}">NOW</text>']
    cw = (w-210-30)/4
    for k,(a,b) in enumerate(items):
        x = 210 + k*cw
        out.append(f'<rect x="{x-24:.1f}" y="26" width="1" height="52" fill="#ffffff" fill-opacity="0.14"/>')
        out.append(f'<text x="{x:.1f}" y="46" font-size="12.5" font-weight="700" letter-spacing="2" fill="#a898b8">{a}</text><text x="{x:.1f}" y="74" font-size="22" font-weight="700" fill="#ffffff">{escape(b)}</text>')
    out.append('</svg>')
    return "".join(out)

def timeline3():
    W = 1200
    E = [
     ("2025 – now","Member of Technical Staff","Salesforce",True,["Own scale and AI-agent work across Manufacturing Cloud.","Built a RAG-grounded Guided AI Case Assistant on Agentforce.","Re-architected a 2,000-row-capped data grid to cursor pagination, taking large saves from minutes to under two."]),
     ("2023 – 2025","Associate Member of Technical Staff","Salesforce",False,["Shipped Manufacturing Cloud features, including Sales Agreements and rebate management.","Built a production Agentforce agent that explains complex rebate structures to program managers."]),
     ("2022 – 2023","Full Stack Developer","Scapia",False,["Worked on the travel-now-pay-later vertical with Spring Boot and Flutter."]),
     ("Summer 2022","Software Developer (Intern)","Salesforce",False,["Designed an Energy & Utilities Cloud platform from scratch, from data model to APIs to frontend."]),
     ("2021 – 2022","Full-stack Developer","Sogage Software",False,["Integrated the Facebook and Instagram APIs and cut page-load time from 2.5s to 300ms."]),
     ("2021 – 2022","Technical Content Curator","HackerRank",False,["Wrote coding questions that went on to be used in interviews at companies like Amazon."]),
     ("2019 – 2023","B.Tech, Computer Science & Engineering","IIT (BHU) Varanasi",False,["Core member of the Club of Programmers: mentored 50 freshers in competitive programming and taught DSA on the COPS YouTube channel.","ICPC 2021 regionalist."]),
    ]
    top, gap, LH = 56, 34, 23
    wrapped = [[textwrap.wrap(b, 106) for b in e[4]] for e in E]
    hs = [34 + sum(len(x) for x in wb)*LH + (len(wb)-1)*4 for wb in wrapped]
    ys=[]; y=top
    for hh in hs: ys.append(y); y += hh + gap
    H = y - gap + 48
    SX = 300
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}"><rect width="{W}" height="{H}" rx="24" fill="{PAN}"/><rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="24" fill="none" stroke="#ffffff" stroke-opacity="0.08"/>',
         f'<rect x="{SX-1}" y="{top+6}" width="2" height="{H-top-48}" fill="#ffffff" fill-opacity="0.14"/>']
    for (date,role,org,cur,_),wb,y in zip(E,wrapped,ys):
        out.append(f'<text x="{SX-30}" y="{y+17}" font-size="15" font-weight="600" fill="#a898b8" text-anchor="end">{escape(date)}</text>')
        if cur: out.append(f'<circle cx="{SX}" cy="{y+11}" r="13" fill="{ACC}" fill-opacity="0.2"/><circle cx="{SX}" cy="{y+11}" r="7" fill="{ACC}"/>')
        else: out.append(f'<circle cx="{SX}" cy="{y+11}" r="6" fill="{PAN}" stroke="#7d6c90" stroke-width="2.5"/>')
        out.append(f'<text x="{SX+36}" y="{y+17}" font-size="20" font-weight="700" fill="#ffffff">{escape(role)} <tspan font-weight="500" fill="{ACC if cur else "#a898b8"}">· {escape(org)}</tspan></text>')
        yy = y+46
        for lines in wb:
            for j,l in enumerate(lines):
                if j==0: out.append(f'<text x="{SX+36}" y="{yy}" font-size="15.5" fill="#7d6c90">–</text>')
                out.append(f'<text x="{SX+54}" y="{yy}" font-size="15.5" fill="#d8cde4">{escape(l)}</text>')
                yy += LH
            yy += 4
    out.append('</svg>')
    return "".join(out)

def stack3():
    W = 1200; PW = 584; PG = 32; PADX = 28
    groups = [
     ("code","Languages",T1,["TypeScript","JavaScript","Java","Python","C++","C","Dart","Bash"]),
     ("layout","Frontend & mobile",T2,["React","React Native","Flutter","Tailwind CSS","Android"]),
     ("database","Backend & data",T2,["Spring Boot","Django","GraphQL","PostgreSQL","MySQL","Firebase"]),
     ("wrench","Platform & tools",T1,["Salesforce","Agentforce","AWS","Git","Linux","Heroku","Postman"]),
    ]
    CH, CG = 36, 10
    layout=[]
    for ic,lab,tint,items in groups:
        x=0; row=0; pos=[]
        for it in items:
            cw = len(it)*8.8 + 34
            if x+cw > PW-2*PADX: x=0; row+=1
            pos.append((it,x,row,cw)); x += cw+CG
        layout.append((ic,lab,tint,pos,(row+1)*CH+row*CG))
    hrow = [max(layout[0][4],layout[1][4])+86, max(layout[2][4],layout[3][4])+86]
    BAN = 84
    H = hrow[0]+PG+hrow[1]+PG+BAN
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">']
    for k,(ic,lab,tint,pos,_) in enumerate(layout):
        r,c = divmod(k,2)
        px = c*(PW+PG); py = 0 if r==0 else hrow[0]+PG; ph = hrow[r]
        out.append(f'<g transform="translate({px},{py})"><rect width="{PW}" height="{ph}" rx="22" fill="{tint}"/><rect x="0.5" y="0.5" width="{PW-1}" height="{ph-1}" rx="22" fill="none" stroke="#ffffff" stroke-opacity="0.08"/>')
        out.append(icon(ic, PADX+11, 42, 22, ACC, 2)+f'<text x="{PADX+34}" y="49" font-size="20" font-weight="700" fill="#ffffff">{escape(lab)}</text>')
        for it,x,row,cw in pos:
            out.append(f'<g transform="translate({PADX+x:.1f},{74+row*(CH+CG)})"><rect width="{cw:.1f}" height="{CH}" rx="18" fill="#ffffff" fill-opacity="0.08" stroke="#ffffff" stroke-opacity="0.12"/><text x="{cw/2:.1f}" y="{CH/2+5.5}" font-size="15" font-weight="600" fill="#f1e9f8" text-anchor="middle">{escape(it)}</text></g>')
        out.append('</g>')
    by = hrow[0]+PG+hrow[1]+PG
    out.append(f'<g transform="translate(0,{by})"><rect width="{W}" height="{BAN}" rx="22" fill="{PAN}"/><rect x="0.5" y="0.5" width="{W-1}" height="{BAN-1}" rx="22" fill="none" stroke="{ACC}" stroke-opacity="0.35"/>')
    out.append(f'<text x="44" y="{BAN/2+5}" font-size="13" font-weight="800" letter-spacing="3" fill="{ACC}">HAPPIEST AT</text>')
    x=230
    for t in ["System design & scalability","GraphQL","Accessibility"]:
        cw=len(t)*9.6+40
        out.append(f'<g transform="translate({x},{BAN/2-19})"><rect width="{cw:.1f}" height="38" rx="19" fill="{ACC}" fill-opacity="0.14" stroke="{ACC}" stroke-opacity="0.6"/><text x="{cw/2:.1f}" y="25" font-size="16" font-weight="700" fill="{ACC}" text-anchor="middle">{escape(t)}</text></g>')
        x += cw+14
    out.append('</g></svg>')
    return "".join(out)

wr("id.svg", idstrip()); wr("now.svg", now3()); wr("timeline.svg", timeline3())
ICONS["sparkles"]='<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"/>'
def stack4():
    W = 1200; LBLW = 300; CX0 = LBLW + 24; CXMAX = W - 36; CH, CG = 36, 10; GAP = 14
    layers = [
     ("layout","Interface","what people touch",T1,True,["React","React Native","Flutter","Android","Tailwind CSS","Vite","PWA"]),
     ("code","Logic","what makes it work",T2,False,["TypeScript","JavaScript","Java","Python","Dart","C++","C","Spring Boot","Django","Node / Express","GraphQL"]),
     ("sparkles","AI & agents","what makes it smart",T1,False,["Agentforce","RAG","LLM agents","Claude Code","Agent workflows","TensorFlow","Keras","LSTM","NLP"]),
     ("database","Data & platform","where it lives",T2,False,["PostgreSQL","MySQL","Firebase","Supabase","Salesforce","AWS","Heroku"]),
     ("wrench","Workflow","how it ships",T1,False,["Git","Linux","Bash","Postman"]),
    ]
    built=[]
    for ic,ttl,sub,tint,hot,items in layers:
        x=CX0; row=0; pos=[]
        for it in items:
            cw=len(it)*8.8+34
            if x+cw>CXMAX: x=CX0; row+=1
            pos.append((it,x,row,cw)); x+=cw+CG
        bh = max(96, 2*28 + (row+1)*CH + row*CG)
        built.append((ic,ttl,sub,tint,hot,pos,bh))
    BAN = 150
    H = sum(b[6] for b in built) + GAP*len(built) + BAN
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">']
    y=0
    for k,(ic,ttl,sub,tint,hot,pos,bh) in enumerate(built):
        out.append(f'<g transform="translate(0,{y})"><rect width="{W}" height="{bh}" rx="22" fill="{tint}"/><rect x="0.5" y="0.5" width="{W-1}" height="{bh-1}" rx="22" fill="none" stroke="#ffffff" stroke-opacity="0.08"/>')
        out.append(f'<rect x="{LBLW}" y="22" width="1" height="{bh-44}" fill="#ffffff" fill-opacity="0.12"/>')
        out.append(f'<rect x="32" y="{bh/2-27}" width="54" height="54" rx="16" fill="{ACC}" fill-opacity="0.14" stroke="{ACC}" stroke-opacity="0.35"/>'+icon(ic,59,bh/2,26,ACC,1.9))
        out.append(f'<text x="104" y="{bh/2-2}" font-size="21" font-weight="800" fill="#ffffff">{escape(ttl)}</text><text x="104" y="{bh/2+22}" font-size="15" fill="#a898b8">{escape(sub)}</text>')
        for it,x,row,cw in pos:
            fill,stroke,tc = ((f'{ACC}',f'{ACC}','#ffd9ae') if hot else ('#ffffff','#ffffff','#f1e9f8'))
            fo,so = (0.14,0.55) if hot else (0.08,0.12)
            out.append(f'<g transform="translate({x:.1f},{(bh-((max(p[2] for p in pos)+1)*CH+max(p[2] for p in pos)*CG))/2+row*(CH+CG):.1f})"><rect width="{cw:.1f}" height="{CH}" rx="18" fill="{fill}" fill-opacity="{fo}" stroke="{stroke}" stroke-opacity="{so}"/><text x="{cw/2:.1f}" y="{CH/2+5.5}" font-size="15" font-weight="600" fill="{tc}" text-anchor="middle">{escape(it)}</text></g>')
        out.append('</g>')
        y += bh + GAP
    out.append(f'<g transform="translate(0,{y})"><rect width="{W}" height="{BAN}" rx="22" fill="{PAN}"/><rect x="0.5" y="0.5" width="{W-1}" height="{BAN-1}" rx="22" fill="none" stroke="{ACC}" stroke-opacity="0.4"/>')
    out.append(f'<text x="48" y="46" font-size="13" font-weight="800" letter-spacing="3" fill="{ACC}">HAPPIEST WHEN BUILDING</text>')
    out.append(f'<text x="48" y="88" font-size="28" font-weight="800" fill="#ffffff" letter-spacing="-0.4">The thing you didn\'t know you needed, until you tried it.</text>')
    out.append(f'<text x="48" y="124" font-size="19" fill="#b9acc7">Visually clean apps, with nothing in the way.</text></g></svg>')
    return "".join(out)

wr("stack.svg", stack4())

ICONS["arrow"]='<path d="M7 7h10v10"/><path d="M7 17 17 7"/>'
def linkcard(ic, title, sub):
    w,h=590,84
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">'
      f'<rect width="{w}" height="{h}" rx="20" fill="{T1}"/><rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" fill="none" stroke="{ACC}" stroke-opacity="0.28"/>'
      f'<circle cx="52" cy="42" r="26" fill="{ACC}" fill-opacity="0.14"/>'+icon(ic,52,42,26,ACC,1.9)+
      f'<text x="100" y="40" font-size="23" font-weight="800" fill="#ffffff" letter-spacing="-0.3">{escape(title)}</text>'
      f'<text x="100" y="62" font-size="15" fill="#a898b8">{escape(sub)}</text>'
      f'<circle cx="{w-48}" cy="42" r="19" fill="none" stroke="{ACC}" stroke-opacity="0.55" stroke-width="1.5"/>'+icon("arrow",w-48,42,18,ACC,2.2)+'</svg>')
wr("link-portfolio.svg", linkcard("globe","Portfolio","anonysharma.github.io"))
wr("link-linkedin.svg", linkcard("linkedin","LinkedIn","in/cgankitsharma"))
print("ok")

wr("avatar.svg", '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320" viewBox="0 0 320 320" role="img" aria-label="Avatar: a hooded figure">' + avatar_vec(160,160,160,full=True) + '</svg>')
