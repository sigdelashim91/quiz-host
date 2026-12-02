# Pictures for the CDC question pack, drawn as SVG so they stay sharp on a projector.
# Every picture is 640 x 400 on a white card. Nothing in a picture gives the answer away.

INK = "#1B2A4A"; MUTE = "#6B7894"; LINE = "#C9D1E3"
BLUE = "#3D6DF2"; RED = "#D63B3B"; GREEN = "#2E9D4F"; YEL = "#F2B705"; ORANGE = "#E0761C"; BROWN = "#8A5A2B"

def card(body, w=640, h=400):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="Arial, Helvetica, sans-serif">'
            f'<rect width="{w}" height="{h}" rx="20" fill="#fff"/>{body}</svg>')

def text(x, y, s, size=26, fill=INK, anchor="middle", weight="700"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'

def arrow(x1, y1, x2, y2, color=RED, w=8):
    import math
    a = math.atan2(y2 - y1, x2 - x1); L = 26
    p1 = (x2 - L * math.cos(a - 0.45), y2 - L * math.sin(a - 0.45))
    p2 = (x2 - L * math.cos(a + 0.45), y2 - L * math.sin(a + 0.45))
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2 - 14*math.cos(a):.1f}" y2="{y2 - 14*math.sin(a):.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{color}"/>')

S = {}

S["pentagon"] = card('<polygon points="320,50 461,152 407,318 233,318 179,152" fill="#FFC93C" stroke="#1B2A4A" stroke-width="8" stroke-linejoin="round"/>')

S["triangle345"] = card(
    '<polygon points="170,320 170,80 490,320" fill="#E8F0FF" stroke="#1B2A4A" stroke-width="6" stroke-linejoin="round"/>'
    '<polyline points="170,290 200,290 200,320" fill="none" stroke="#1B2A4A" stroke-width="4"/>'
    + text(130, 208, "3 cm", 28) + text(330, 362, "4 cm", 28) + text(370, 182, "?", 52, RED))

S["plant"] = card(
    '<rect x="0" y="235" width="640" height="165" fill="#C89A6B"/><rect x="0" y="228" width="640" height="10" fill="#6BAF3A"/>'
    '<path d="M320 235 V95" stroke="#3E8E2F" stroke-width="10" fill="none"/>'
    '<ellipse cx="270" cy="150" rx="52" ry="22" fill="#5DBB46" transform="rotate(-25 270 150)"/>'
    '<ellipse cx="372" cy="125" rx="52" ry="22" fill="#5DBB46" transform="rotate(25 372 125)"/>'
    '<circle cx="320" cy="78" r="26" fill="#F2B705"/><circle cx="320" cy="78" r="11" fill="#E0761C"/>'
    '<g stroke="#F4EBDD" stroke-width="6" fill="none" stroke-linecap="round"><path d="M320 238 V330"/><path d="M320 262 L270 310"/><path d="M320 262 L372 306"/><path d="M320 290 L285 350"/><path d="M320 290 L360 352"/></g>'
    + arrow(520, 340, 380, 305))

S["circuit"] = card(
    '<g fill="none" stroke="#1B2A4A" stroke-width="6" stroke-linejoin="round"><polyline points="150,260 150,330 490,330 490,260"/><polyline points="150,200 150,90 270,90"/><polyline points="370,90 490,90 490,200"/></g>'
    '<rect x="112" y="200" width="76" height="60" rx="8" fill="#F2B705" stroke="#1B2A4A" stroke-width="5"/>' + text(150, 240, "+ −", 22)
    + '<circle cx="270" cy="90" r="8" fill="#1B2A4A"/><circle cx="370" cy="90" r="8" fill="#1B2A4A"/><line x1="270" y1="90" x2="350" y2="40" stroke="#1B2A4A" stroke-width="6" stroke-linecap="round"/>'
    + '<circle cx="490" cy="230" r="32" fill="#F4F6FB" stroke="#1B2A4A" stroke-width="5"/><path d="M476 230 q7 -14 14 0 q7 14 14 0" stroke="#1B2A4A" stroke-width="3" fill="none"/>'
    + text(150, 300, "cell", 20, MUTE, weight="400") + text(320, 30, "switch", 20, MUTE, weight="400") + text(560, 236, "bulb", 20, MUTE, weight="400"))

# Nepal's flag: two stacked pennants, crimson with a blue border, a white moon above and a white sun below
S["flag"] = card(
    '<path d="M200 30 L470 190 L285 190 L470 370 L200 370 Z" fill="#DC143C" stroke="#003893" stroke-width="16" stroke-linejoin="miter"/>'
    '<path d="M232 128 a50 50 0 0 0 96 0 a48 40 0 0 1 -96 0 Z" fill="#fff"/>'
    '<circle cx="280" cy="112" r="20" fill="#fff"/>'
    '<g transform="translate(275 295)" fill="#fff"><circle r="30"/>'
    + "".join(f'<polygon points="0,-48 7,-30 -7,-30" transform="rotate({i*30})"/>' for i in range(12)) + '</g>')

S["neighbours"] = card(
    '<rect x="40" y="30" width="560" height="110" rx="14" fill="#FDE7C7"/>' + text(320, 95, "?", 56, ORANGE)
    + '<path d="M140 165 L470 205 L500 240 L170 230 Z" fill="#DC143C" opacity=".85"/>' + text(318, 216, "NEPAL", 24, "#fff")
    + '<rect x="40" y="265" width="560" height="110" rx="14" fill="#D6F0DA"/>' + text(320, 330, "India", 34, GREEN)
    + text(590, 220, "India", 22, GREEN, anchor="end") + text(50, 220, "India", 22, GREEN, anchor="start")
    + text(605, 70, "N ↑", 24, INK, anchor="end"))

def bar(x, h, color, label):
    return f'<rect x="{x}" y="{330-h}" width="110" height="{h}" rx="8" fill="{color}"/>' + text(x + 55, 365, label, 24)
S["regions"] = card('<line x1="80" y1="330" x2="580" y2="330" stroke="#1B2A4A" stroke-width="3"/>'
    + bar(120, 35*6, "#8EB8F2", "Mountain") + bar(265, 42*6, "#6BAF3A", "Hill") + bar(410, 23*6, "#E0B04A", "Terai")
    + text(320, 50, "Share of Nepal's land", 24, MUTE, weight="400"))

def clockface(cx, cy, hour, minute, label):
    import math
    ha = math.radians((hour % 12 + minute / 60) * 30 - 90); ma = math.radians(minute * 6 - 90)
    ticks = "".join(f'<line x1="{cx+math.cos(math.radians(i*30))*100:.1f}" y1="{cy+math.sin(math.radians(i*30))*100:.1f}" x2="{cx+math.cos(math.radians(i*30))*88:.1f}" y2="{cy+math.sin(math.radians(i*30))*88:.1f}" stroke="#1B2A4A" stroke-width="5"/>' for i in range(12))
    return (f'<circle cx="{cx}" cy="{cy}" r="110" fill="#F4F6FB" stroke="#1B2A4A" stroke-width="6"/>{ticks}'
            f'<line x1="{cx}" y1="{cy}" x2="{cx+math.cos(ha)*55:.1f}" y2="{cy+math.sin(ha)*55:.1f}" stroke="#1B2A4A" stroke-width="10" stroke-linecap="round"/>'
            f'<line x1="{cx}" y1="{cy}" x2="{cx+math.cos(ma)*85:.1f}" y2="{cy+math.sin(ma)*85:.1f}" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="8" fill="#1B2A4A"/>' + text(cx, cy + 150, label, 26))
S["timezone"] = card(clockface(170, 180, 12, 0, "Greenwich") + clockface(470, 180, 5, 45, "Nepal"))

S["stupa"] = card(
    '<rect x="0" y="330" width="640" height="70" fill="#7FB55A"/>'
    '<path d="M200 330 a120 95 0 0 1 240 0 Z" fill="#F7F4EC" stroke="#C9BFA6" stroke-width="4"/>'
    '<rect x="270" y="190" width="100" height="52" fill="#E9C46A" stroke="#B08B2E" stroke-width="3"/>'
    '<g fill="#1B2A4A"><path d="M285 214 q12 -10 24 0 q-12 8 -24 0Z"/><path d="M331 214 q12 -10 24 0 q-12 8 -24 0Z"/></g><path d="M318 222 q2 8 -4 12" stroke="#1B2A4A" stroke-width="3" fill="none"/>'
    '<polygon points="280,190 360,190 335,70 305,70" fill="#E9B949" stroke="#B08B2E" stroke-width="3"/>'
    + "".join(f'<line x1="{288+i*2.2:.1f}" y1="{180-i*11}" x2="{352-i*2.2:.1f}" y2="{180-i*11}" stroke="#B08B2E" stroke-width="2"/>' for i in range(1, 10))
    + '<path d="M300 70 h40 l-20 -30z" fill="#D4A017"/>'
    )

S["pillar"] = card(
    '<rect x="0" y="330" width="640" height="70" fill="#9CC26A"/><rect x="200" y="300" width="240" height="34" fill="#C9BFA6"/>'
    '<rect x="290" y="60" width="60" height="245" rx="10" fill="#B9A58A" stroke="#7C6A52" stroke-width="4"/>'
    '<rect x="280" y="300" width="80" height="12" fill="#7C6A52"/>'
    '<g fill="#7C6A52">' + "".join(f'<rect x="300" y="{110+i*22}" width="{40-(i%3)*8}" height="5"/>' for i in range(6)) + '</g>'
    + text(320, 382, "Lumbini", 26))

S["dharahara"] = card(
    '<rect x="0" y="350" width="640" height="50" fill="#C9D1E3"/>'
    '<polygon points="290,350 350,350 338,110 302,110" fill="#F4F1EA" stroke="#8C7E66" stroke-width="4"/>'
    '<rect x="294" y="96" width="52" height="16" fill="#E9E4D8" stroke="#8C7E66" stroke-width="3"/>'
    '<path d="M298 96 Q320 40 342 96 Z" fill="#F4F1EA" stroke="#8C7E66" stroke-width="3"/><line x1="320" y1="58" x2="320" y2="26" stroke="#D4A017" stroke-width="5"/>'
    + "".join(f'<rect x="{313}" y="{140+i*44}" width="14" height="22" rx="7" fill="#8C7E66"/>' for i in range(5))
    + text(320, 388, "Kathmandu", 22, MUTE, weight="400"))

def tl(items):
    out = '<line x1="50" y1="200" x2="590" y2="200" stroke="#1B2A4A" stroke-width="6" stroke-linecap="round"/>'
    for i, (yr, lab, col) in enumerate(items):
        x = 90 + i * 230
        out += f'<circle cx="{x}" cy="200" r="16" fill="{col}"/>' + text(x, 160, yr, 34, col) + text(x, 250, lab, 20, MUTE, weight="400")
    return out
S["timeline"] = card(tl([("1825 BS", "Kathmandu joins unified Nepal", BLUE), ("1903 BS", "Kot Parva, Rana rule starts", ORANGE), ("? BS", "Rana rule ends", RED)]))

S["compass"] = card(
    '<circle cx="320" cy="200" r="150" fill="#F4F6FB" stroke="#1B2A4A" stroke-width="6"/>'
    + text(320, 86, "N", 40) + text(320, 344, "S", 40, MUTE) + text(445, 214, "E", 40, MUTE)     + '<polygon points="320,186 320,214 205,200" fill="#D63B3B"/><polygon points="320,186 320,214 360,200" fill="#9AA6C4"/><circle cx="320" cy="200" r="10" fill="#1B2A4A"/>')

S["peak"] = card(
    '<rect width="640" height="400" rx="20" fill="#DCEBFF"/>'
    '<polygon points="60,360 250,150 330,220 420,70 590,360" fill="#7C8BA8"/>'
    '<polygon points="420,70 470,160 445,150 420,175 395,150 370,165" fill="#fff"/><polygon points="250,150 285,190 262,185 240,198 222,182" fill="#fff"/>'
    '<rect x="0" y="360" width="640" height="40" fill="#5C8A4A"/>'
    + '<rect x="440" y="30" width="180" height="56" rx="12" fill="#1B2A4A"/>' + text(530, 68, "8848.86 m", 28, "#fff"))

S["ramayana"] = card(
    '<rect x="210" y="40" width="220" height="320" rx="10" fill="#B83A2E"/><rect x="210" y="40" width="26" height="320" fill="#8C2A21"/>'
    '<rect x="252" y="80" width="160" height="70" rx="6" fill="#F2D47A"/>' + text(332, 128, "?", 48, "#8C2A21")
    + '<g fill="none" stroke="#F2D47A" stroke-width="5" stroke-linecap="round"><path d="M290 270 q30 -60 60 0"/><line x1="320" y1="210" x2="320" y2="300"/></g>'
    + text(332, 340, "Bhanubhakta Acharya", 15, "#F7E7B8", weight="400"))

S["ball"] = card(
    '<rect x="0" y="350" width="640" height="50" fill="#E6DCCB"/>'
    '<rect x="130" y="140" width="380" height="28" rx="6" fill="#A0673A"/>'
    '<rect x="160" y="168" width="22" height="182" fill="#8A5A2B"/><rect x="458" y="168" width="22" height="182" fill="#8A5A2B"/>'
    '<circle cx="320" cy="310" r="40" fill="#E5484D"/><path d="M284 296 q36 22 72 0" stroke="#fff" stroke-width="6" fill="none"/>')

S["munamadan"] = card(
    '<rect x="210" y="40" width="220" height="320" rx="10" fill="#1F5C8C"/><rect x="210" y="40" width="26" height="320" fill="#174669"/>'
    + text(332, 120, "Muna", 40, "#F2D47A") + text(332, 165, "Madan", 40, "#F2D47A")
    + '<path d="M270 290 q60 -70 120 0" stroke="#F2D47A" stroke-width="5" fill="none"/><circle cx="300" cy="250" r="8" fill="#F2D47A"/><circle cx="360" cy="250" r="8" fill="#F2D47A"/>')

def court(players=6):
    s = '<rect x="80" y="60" width="480" height="280" fill="#F2A65A" stroke="#fff" stroke-width="6"/><line x1="320" y1="40" x2="320" y2="360" stroke="#1B2A4A" stroke-width="8"/>'
    s += '<line x1="240" y1="60" x2="240" y2="340" stroke="#fff" stroke-width="4"/><line x1="400" y1="60" x2="400" y2="340" stroke="#fff" stroke-width="4"/>'
    for side, col in ((0, BLUE), (1, RED)):
        for c in range(2):
            for r in range(3):
                x = (150 + c * 60) if side == 0 else (430 + c * 60); y = 110 + r * 90
                s += f'<circle cx="{x}" cy="{y}" r="18" fill="{col}" stroke="#fff" stroke-width="4"/>'
    return s
S["court"] = card(court())

S["stumps"] = card(
    '<rect x="0" y="330" width="640" height="70" fill="#8DBF5A"/>'
    + "".join(f'<rect x="{x}" y="110" width="20" height="230" rx="6" fill="#E9D2A6" stroke="#A88452" stroke-width="3"/>' for x in (262, 310, 358))
    + '<rect x="264" y="98" width="56" height="12" rx="6" fill="#C79A57"/><rect x="320" y="98" width="56" height="12" rx="6" fill="#C79A57"/>')

S["penalty"] = card(
    '<rect width="640" height="400" rx="20" fill="#3E9D4A"/>'
    '<g fill="none" stroke="#fff" stroke-width="5"><line x1="20" y1="60" x2="620" y2="60"/><rect x="120" y="60" width="400" height="230"/><rect x="230" y="60" width="180" height="80"/><path d="M250 290 a80 60 0 0 0 140 0"/></g>'
    '<rect x="270" y="30" width="100" height="30" fill="none" stroke="#fff" stroke-width="5"/>'
    '<circle cx="320" cy="220" r="8" fill="#fff"/>'
    '<g stroke="#F2D47A" stroke-width="4"><line x1="470" y1="64" x2="470" y2="216"/><line x1="460" y1="64" x2="480" y2="64"/><line x1="460" y1="220" x2="480" y2="220"/><line x1="330" y1="220" x2="470" y2="220" stroke-dasharray="8 8"/></g>'
    + text(540, 150, "? m", 34, "#F2D47A"))

S["computer"] = card(
    '<rect x="150" y="40" width="300" height="190" rx="12" fill="#1B2A4A"/><rect x="166" y="56" width="268" height="158" rx="4" fill="#8EB8F2"/>'
    '<rect x="280" y="230" width="40" height="40" fill="#5A6B8C"/><rect x="240" y="268" width="120" height="12" rx="6" fill="#5A6B8C"/>'
    '<rect x="110" y="300" width="330" height="70" rx="10" fill="#C9D1E3"/>'
    + "".join(f'<rect x="{122+c*31}" y="{310+r*19}" width="25" height="14" rx="3" fill="#fff"/>' for r in range(3) for c in range(10))
    + '<rect x="480" y="300" width="56" height="80" rx="28" fill="#C9D1E3" stroke="#5A6B8C" stroke-width="3"/><line x1="508" y1="300" x2="508" y2="330" stroke="#5A6B8C" stroke-width="3"/>'
    + arrow(600, 200, 525, 292))

S["binary"] = card("".join(
    f'<rect x="{110+i*110}" y="120" width="90" height="140" rx="14" fill="{BLUE if b=="1" else "#E8EDF8"}"/>' + text(155 + i * 110, 222, b, 80, "#fff" if b == "1" else INK)
    for i, b in enumerate("1010")) + text(320, 320, "base 2", 26, MUTE, weight="400"))

S["mixcolor"] = card(
    '<circle cx="140" cy="200" r="90" fill="#E53935"/>' + text(250, 215, "+", 60) + '<circle cx="360" cy="200" r="90" fill="#FDD835"/>'
    + text(472, 215, "=", 60) + '<circle cx="560" cy="200" r="62" fill="#fff" stroke="#9AA6C4" stroke-width="5" stroke-dasharray="12 10"/>' + text(560, 222, "?", 56, MUTE))

def wheel():
    import math
    cols = ["#E53935", "#FB8C00", "#FDD835", "#7CB342", "#1E88E5", "#8E24AA"]
    s = ""
    for i, c in enumerate(cols):
        a0 = math.radians(i * 60 - 120); a1 = math.radians(i * 60 - 60)
        x0, y0 = 320 + 160 * math.cos(a0), 200 + 160 * math.sin(a0); x1, y1 = 320 + 160 * math.cos(a1), 200 + 160 * math.sin(a1)
        s += f'<path d="M320 200 L{x0:.1f} {y0:.1f} A160 160 0 0 1 {x1:.1f} {y1:.1f} Z" fill="{c}" stroke="#fff" stroke-width="6"/>'
    return s + '<circle cx="320" cy="200" r="48" fill="#fff"/>'
S["wheel"] = card(wheel())

def provinces():
    names = ["?", "Karnali", "Lumbini", "Gandaki", "Bagmati", "Madhesh", "Koshi"]
    cols = ["#E0761C", "#12A39A", "#3D6DF2", "#8A5CF6", "#C2417A", "#2E9D4F", "#B7632B"]
    s = text(320, 60, "West  →  East", 24, MUTE, weight="400")
    for i, (n, c) in enumerate(zip(names, cols)):
        x = 24 + i * 85; y = 110 + i * 22
        s += f'<rect x="{x}" y="{y}" width="80" height="150" rx="10" fill="{c}"/>'
        s += f'<text x="{x+40}" y="{y+82}" font-size="{40 if n=="?" else 15}" fill="#fff" text-anchor="middle" font-weight="700">{n}</text>'
    return s
S["provinces"] = card(provinces())

S["ballot"] = card(
    '<rect x="200" y="150" width="240" height="200" rx="12" fill="#3D6DF2"/><rect x="270" y="150" width="100" height="12" fill="#1B2A4A"/>'
    '<g transform="rotate(-8 320 110)"><rect x="270" y="50" width="100" height="120" rx="6" fill="#fff" stroke="#9AA6C4" stroke-width="4"/>'
    '<g stroke="#9AA6C4" stroke-width="3"><line x1="285" y1="80" x2="355" y2="80"/><line x1="285" y1="105" x2="355" y2="105"/><line x1="285" y1="130" x2="355" y2="130"/></g>'
    '<path d="M330 95 l8 10 l16 -22" stroke="#D63B3B" stroke-width="6" fill="none"/></g>'
    + text(320, 270, "VOTE", 44, "#fff"))

S["constitution"] = card(
    '<rect x="200" y="30" width="240" height="340" rx="10" fill="#9E1B32"/><rect x="200" y="30" width="26" height="340" fill="#7A1426"/>'
    + text(333, 110, "Constitution", 28, "#F2D47A") + text(333, 145, "of Nepal", 28, "#F2D47A")
    + '<circle cx="333" cy="230" r="48" fill="none" stroke="#F2D47A" stroke-width="5"/>' + text(333, 245, "2072", 32, "#F2D47A")
    + text(333, 330, "Parts: ?", 26, "#fff"))

if __name__ == "__main__":
    import os, sys
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for k, v in S.items():
        open(os.path.join(out, k + ".svg"), "w").write(v)
    print(len(S), "pictures")
