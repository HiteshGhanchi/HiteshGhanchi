import html,os,json
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
try: ST=json.load(open(os.path.join(ROOT,'stats.json')))
except Exception: ST=None
W,H=940,690
BG="#0d1117"; FG="#c9d1d9"; GRN="#3fb950"; CYN="#79c0ff"; YEL="#e3b341"; MUT="#6e7681"; PINK="#ff7b72"
CW=8.1; FS=13.5; LH=22; X0=30; Y0=88
PERIOD=14  # lamp cycle seconds
# (segments: list of (text,color)) per line
def P(cmd): return [("hitesh@github",GRN),(":",FG),("~",CYN),("$ ",FG),(cmd,YEL)]
def K(k,dots,v): return [("  ├ ",MUT),(k,PINK),(dots,MUT),(v,FG)]
L=[
 P("neofetch"),
 [("",FG)],
 [("  ┌ ",MUT),("OS",PINK),(" ......... ",MUT),("B.Tech CS @ SPIT Mumbai '27 · IoT minor",FG)],
 K("Intern"," ...... ","HERE Technologies (Jun–Dec 2026)"),
 K("Wins"," ........ ","HERE Hackathon — regional + global (Frankfurt)"),
 K("Compete"," ..... ","ICPC Chennai Regionals 2026"),
 K("Stack"," ....... ","Flutter · TypeScript · Node · React · Firebase"),
 K("Shipped"," ..... ","TechRace 2k26 (2 apps + API + live dashboard)"),
 [("  └ ",MUT),("Exploring",PINK),(" ... ",MUT),("AI from scratch · GPU quantum sim · sys design",FG)],
 [("",FG)],
 P("git log --oneline -4 techrace"),
 [("  aef0d29 ",YEL),("Added 3D Map; Changed Leaderboard logic",FG)],
 [("  69b98ca ",YEL),("Added Monitoring Dashboard",FG)],
 [("  4694d0b ",YEL),("Added the correct powerup and card logic",FG)],
 [("  13e36b5 ",YEL),("mail feature added",FG)],
 [("",FG)],
 P("ls ~/projects"),
 [("  techrace_2k26/",CYN),("   dns-blockchain/",CYN),("   icpc-prep/",CYN)],
 [("",FG)],
 P("lamp --study"),
]
def esc(s): return html.escape(s,quote=False)
def width(segs): return sum(len(t) for t,_ in segs)

out=[]
a=out.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,\'DejaVu Sans Mono\',monospace" font-size="{FS}">')
a('<title>Hitesh Ghanchi — terminal</title>')
a(f'''<defs>
<linearGradient id="cone" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd76a" stop-opacity=".55"/><stop offset="1" stop-color="#ffd76a" stop-opacity=".04"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="#ffe9a0" stop-opacity=".9"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient>
<radialGradient id="pool"><stop offset="0" stop-color="#ffd76a" stop-opacity=".5"/><stop offset="1" stop-color="#ffd76a" stop-opacity="0"/></radialGradient>
<style>
text{{white-space:pre}}
.cover{{fill:{BG};transform-box:fill-box;transform-origin:100% 50%;animation-timing-function:steps(var(--n),end);animation-fill-mode:forwards;animation-name:type}}
@keyframes type{{from{{transform:scaleX(1)}}to{{transform:scaleX(0)}}}}
.dim{{animation:dim {PERIOD}s infinite}}
@keyframes dim{{0%,56%{{opacity:1}}58%,80%{{opacity:.28}}82%,100%{{opacity:1}}}}
.glow{{animation:glow {PERIOD}s infinite}}
@keyframes glow{{0%{{opacity:0}}4%{{opacity:1}}56%{{opacity:1}}58%,80%{{opacity:0}}81%{{opacity:.7}}82%{{opacity:.1}}83%,100%{{opacity:1}}}}
.knob{{animation:knob {PERIOD}s infinite}}
@keyframes knob{{0%,56%{{transform:translateX(18px)}}58%,80%{{transform:translateX(0)}}82%,100%{{transform:translateX(18px)}}}}
.pill{{animation:pill {PERIOD}s infinite}}
@keyframes pill{{0%,56%{{fill:#1f6f3a}}58%,80%{{fill:#30363d}}82%,100%{{fill:#1f6f3a}}}}
.on{{animation:on {PERIOD}s infinite}}
@keyframes on{{0%,56%{{opacity:1}}57%,81%{{opacity:0}}82%,100%{{opacity:1}}}}
.off{{animation:off {PERIOD}s infinite}}
@keyframes off{{0%,56%{{opacity:0}}57%,81%{{opacity:1}}82%,100%{{opacity:0}}}}
.steam{{animation:steam 2.4s ease-in infinite}}.s2{{animation-delay:1.2s}}
@keyframes steam{{0%{{opacity:0;transform:translateY(4px)}}40%{{opacity:.9}}100%{{opacity:0;transform:translateY(-12px)}}}}
.blink{{animation:blink 1.1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
.bulb{{animation:bulb {PERIOD}s infinite}}
@keyframes bulb{{0%,56%{{fill:#ffe9a0}}58%,80%{{fill:#484f58}}82%,100%{{fill:#ffe9a0}}}}
.flt{{animation:flt 3s ease-in-out infinite}}
@keyframes flt{{50%{{opacity:.8}}}}
</style></defs>''')
# window
a(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="{BG}" stroke="#30363d" stroke-width="2"/>')
a(f'<path d="M1 13a12 12 0 0 1 12-12h{W-26}a12 12 0 0 1 12 12v24H1z" fill="#161b22"/>')
for i,c in enumerate(["#ff5f56","#ffbd2e","#27c93f"]): a(f'<circle cx="{26+i*22}" cy="20" r="6" fill="{c}"/>')
a(f'<text x="{W/2}" y="25" text-anchor="middle" fill="{MUT}" font-size="12.5">hitesh@github: ~/study</text>')
a(f'<line x1="1" y1="38" x2="{W-1}" y2="38" stroke="#30363d"/>')

# ---- lamp (behind text, right side)
LX=584; LCW=7.9
lamp=[
"            _.-\"\"\"\"\"\"-._                  ",
"          .'    .--.    '.                ",
"         /    .'    '.    \\               ",
"        /____/________\\____\\=====(o)      ",
"             \\  (  )  /         ||      ",
"              '-.____.-'          ||      ",
"              /        \\         ||      ",
"             /          \\        ||      ",
"            /            \\       ||      ",
"           /              \\      ||      ",
"          /                \\    (o)      ",
"         /                  \\    ||      ",
"                                  ||      ",
"                                  ||      ",
"   _______________________________||___   ",
"  |================================||==|  ",
"  |__________________________________[_|  ",
]
LY=84; LLH=16
cx=LX+18*LCW; shy=LY+5*LLH+4; dy=LY+14*LLH-2
a('<g class="glow">')
a(f'<polygon points="{cx-42},{shy} {cx+42},{shy} {cx+112},{dy} {cx-112},{dy}" fill="url(#cone)"/>')
a(f'<ellipse cx="{cx}" cy="{dy+2}" rx="130" ry="14" fill="url(#pool)"/>')
a(f'<circle cx="{cx}" cy="{LY+4*LLH-2}" r="48" fill="url(#halo)" opacity=".5"/>')
# ascii light rays
for r in range(7):
    hw=3+r*1.3
    txt=("· "*int(hw*2))[:int(hw*2)*2]
    a(f'<text x="{cx}" y="{shy+14+r*20}" text-anchor="middle" fill="#ffd76a" fill-opacity="{0.55-r*0.05:.2f}" font-size="11" xml:space="preserve">{" ".join(["·"]*int(hw))}</text>')
a('</g>')
a(f'<g fill="{MUT}">')
for i,s_ in enumerate(lamp):
    a(f'<text x="{LX}" y="{LY+i*LLH}" textLength="{len(s_)*LCW:.1f}" lengthAdjust="spacing" xml:space="preserve">{esc(s_)}</text>')
a('</g>')
a(f'<circle class="bulb" cx="{cx}" cy="{LY+4*LLH-4}" r="6" fill="#ffe9a0"/>')
# book
bx=cx-62; by=dy-18
a(f'<g class="dim" fill="none" stroke="{CYN}" stroke-width="1.2">')
a(f'<path d="M{bx} {by+6} q31 -9 62 0 q31 -9 62 0 v12 q-31 -8 -62 0 q-31 -8 -62 0z"/><line x1="{bx+62}" y1="{by+4}" x2="{bx+62}" y2="{by+18}"/>')
for k in range(3):
    a(f'<line x1="{bx+9}" y1="{by+8+k*3}" x2="{bx+54}" y2="{by+8+k*3}" stroke-width=".7"/><line x1="{bx+70}" y1="{by+8+k*3}" x2="{bx+115}" y2="{by+8+k*3}" stroke-width=".7"/>')
a('</g>')
# mug + steam
mx=LX+3*LCW; my=dy-2
a(f'<g class="dim"><rect x="{mx}" y="{my-18}" width="22" height="18" rx="3" fill="none" stroke="{YEL}" stroke-width="1.3"/><path d="M{mx+22} {my-14} h5 a4 4 0 0 1 0 9 h-5" fill="none" stroke="{YEL}" stroke-width="1.3"/>')
a(f'<text class="steam" x="{mx+5}" y="{my-22}" fill="{MUT}" font-size="12">~</text><text class="steam s2" x="{mx+13}" y="{my-22}" fill="{MUT}" font-size="12">~</text></g>')
# switch
sx=LX+8*LCW; sy=LY+17*LLH+6
a(f'<text x="{sx-32}" y="{sy+13}" fill="{MUT}" font-size="11">SW1</text>')
a(f'<rect class="pill" x="{sx}" y="{sy}" width="44" height="18" rx="9" fill="#1f6f3a" stroke="#30363d"/>')
a(f'<circle class="knob" cx="{sx+9}" cy="{sy+9}" r="7" fill="#e6edf3"/>')
a(f'<text class="on" x="{sx+54}" y="{sy+13}" fill="{GRN}" font-size="11.5">ON</text><text class="off" x="{sx+54}" y="{sy+13}" fill="{PINK}" font-size="11.5">OFF</text>')
# live github stats panel (from stats.json, refreshed by the Action)
py=sy+40; BW=250
a(f'<g class="dim" font-size="12.5" xml:space="preserve">')
a(f'<rect x="{LX}" y="{py}" width="{BW+20}" height="168" rx="6" fill="none" stroke="#30363d"/>')
a(f'<text x="{LX+12}" y="{py}" fill="{MUT}" font-size="11.5" style="paint-order:stroke" stroke="{BG}" stroke-width="8"> github stats </text>')
st=ST or {"repos":"–","stars":"–","followers":"–","commits":"–","langs":[]}
kv=[("repos",st["repos"]),("stars",st["stars"]),("followers",st["followers"]),("commits / yr",st["commits"])]
for i,(k,v) in enumerate(kv):
    yy=py+24+i*19
    a(f'<text x="{LX+12}" y="{yy}" fill="{MUT}">{k}</text><text x="{LX+BW+8}" y="{yy}" text-anchor="end" fill="{FG}">{v}</text>')
cols=[CYN,YEL,GRN,PINK]
for i,(n,pc) in enumerate(st["langs"][:4]):
    yy=py+24+4*19+8+i*17
    a(f'<text x="{LX+12}" y="{yy}" fill="{FG}" font-size="11.5">{esc(n)}</text><rect x="{LX+88}" y="{yy-9}" width="120" height="8" rx="2" fill="#21262d"/><rect x="{LX+88}" y="{yy-9}" width="{120*pc/100:.0f}" height="8" rx="2" fill="{cols[i]}"/><text x="{LX+BW+8}" y="{yy}" text-anchor="end" fill="{FG}" font-size="11.5">{pc}%</text>')
a('</g>')

# ---- terminal text
a('<g class="dim">')
for i,segs in enumerate(L):
    y=Y0+i*LH; x=X0
    for t,c in segs:
        if not t: continue
        a(f'<text x="{x:.1f}" y="{y}" fill="{c}" textLength="{len(t)*CW:.1f}" lengthAdjust="spacing" xml:space="preserve">{esc(t)}</text>')
        x+=len(t)*CW
a('</g>')
# covers (typing reveal)
t=0.4; ends=[]
a('<g>')
for i,segs in enumerate(L):
    w=width(segs)
    if w==0: continue
    dur=max(0.2,w*0.012)
    a(f'<rect class="cover" x="{X0-2}" y="{Y0+i*LH-16}" width="{w*CW+6:.1f}" height="{LH}" style="--n:{w};animation-duration:{dur:.2f}s;animation-delay:{t:.2f}s"/>')
    t+=dur+0.06
a('</g>')
T=t
y=Y0+len(L)*LH
a(f'<g style="opacity:0;animation:show .01s {T:.2f}s forwards"><style>@keyframes show{{to{{opacity:1}}}}</style>')
a(f'<g class="on"><text x="{X0}" y="{y}" fill="{GRN}" xml:space="preserve">  ● study mode: ON  · focus 25:00 · commits flowing</text></g>')
a(f'<g class="off"><text x="{X0}" y="{y}" fill="{PINK}" xml:space="preserve">  ○ lamp off · deploying while you sleep (zzz)</text></g>')
a(f'<text x="{X0}" y="{y+LH*1.6}" fill="{MUT}" font-size="12" xml:space="preserve">  # github strips JS, so the lamp flips itself every few seconds ;)</text>')
a(f'<g class="dim"><text x="{X0}" y="{y+LH*2.8}" fill="{GRN}" xml:space="preserve">hitesh@github</text><text x="{X0+13*CW}" y="{y+LH*2.8}" fill="{FG}">:</text><text x="{X0+14*CW}" y="{y+LH*2.8}" fill="{CYN}">~</text><text x="{X0+15*CW}" y="{y+LH*2.8}" fill="{FG}">$ </text><rect class="blink" x="{X0+17*CW}" y="{y+LH*2.8-12}" width="8" height="15" fill="{FG}"/></g>')
a('</g>')
a('</svg>')
open(os.path.join(ROOT,'assets','terminal.svg'),'w').write("\n".join(out))
print(T)
