"""Profil afişini çizer: kış gecesi (koyu tema) ve karlı sabah (açık tema).

Çıktı: assets/afis-*.svg (afiş) ve assets/ayrac-*.svg (bölüm ayracı), koyu ve açık tema için
Her gece çalışmaz; afişi değiştirmek istersen elle çalıştır: python .github/scripts/afis.py
"""
import os
import random

G, Y = 1200, 400
BASLIK = "Winterdeveloper"
ALT = "Hikâyeli oyunlar, Android uygulamaları ve Windows araçları"

SATIRLAR = ["3D hikâye oyunları yapıyorum", "Kotlin ile Android uygulamaları yazıyorum",
            "C# ve WPF ile Windows araçları yapıyorum", "Türk efsanelerinden Minecraft modu yaptım",
            "İlhamım: kış, masallar ve Nardugan"]

TEMALAR = {
    "koyu": {
        "gok": ["#0b1626", "#16304a", "#31566f"], "isik": "#dcecf5", "isik_op": ".9",
        "dag": ["#274a63", "#1a3850", "#10283c"], "zirve": "#b9d3e2", "zirve_op": ".35",
        "zemin": "#d5e5ee", "zemin2": "#a9c4d4", "cam": "#0a1b2a",
        "kulube": "#2a1d1a", "cati": "#eef6fa", "pencere": "#ffb35c", "hare_op": ".55",
        "baslik": "#f3f9fc", "alt": "#bcd3e0", "kar": "#ffffff", "yildiz": True,
        "hap": "#0b1626", "hap_yazi": "#ffcf94", "duman": "#c9dbe6", "cizgi": "#4f86a6", "kor": "#ffb35c",
    },
    "acik": {
        "gok": ["#cfe3ef", "#e6f0f5", "#fbeee0"], "isik": "#fff6e6", "isik_op": "1",
        "dag": ["#b3cddd", "#8fb2c8", "#6b95b0"], "zirve": "#ffffff", "zirve_op": ".75",
        "zemin": "#ffffff", "zemin2": "#e2eef5", "cam": "#2d5568",
        "kulube": "#6a4636", "cati": "#ffffff", "pencere": "#ffb35c", "hare_op": ".3",
        "baslik": "#12344a", "alt": "#3b6079", "kar": "#ffffff", "yildiz": False,
        "hap": "#ffffff", "hap_yazi": "#8a4300", "duman": "#ffffff", "cizgi": "#6b95b0", "kor": "#d97a1e",
    },
}

# (tepe noktaları: x, y) — arkadan öne üç sıra dağ
DAGLAR = [
    [(0, 250), (120, 200), (230, 240), (380, 170), (500, 235), (640, 180), (760, 225), (905, 105), (1040, 205), (1130, 160), (1200, 200)],
    [(0, 285), (150, 250), (300, 290), (450, 245), (610, 290), (740, 235), (860, 275), (1010, 190), (1120, 255), (1200, 225)],
    [(0, 315), (200, 290), (380, 322), (560, 292), (760, 318), (930, 285), (1080, 312), (1200, 280)],
]


def cam(x, y, boy, renk, kar):
    """Tabanı (x, y) olan üç katlı çam ağacı."""
    p = [f'<rect x="{x - 2}" y="{y - 6}" width="4" height="8" fill="{renk}"/>']
    for i in range(3):
        tepe = y - boy + i * boy * .24
        taban = y - 4 - (2 - i) * boy * .25
        en = boy * (.17 + i * .07)
        p.append(f'<path d="M{x} {tepe:.1f}L{x + en:.1f} {taban:.1f}H{x - en:.1f}Z" fill="{renk}"/>')
    p.append(f'<path d="M{x} {y - boy:.1f}l{boy * .07:.1f} {boy * .16:.1f}l{-boy * .07:.1f} {-boy * .03:.1f}'
             f'l{-boy * .07:.1f} {boy * .03:.1f}Z" fill="{kar}" opacity=".85"/>')
    return "".join(p)


def ciz(t):
    r = random.Random(21)  # aynı afiş her seferinde aynı çıksın
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {G} {Y}" width="{G}" height="{Y}" role="img" '
         f'aria-label="{BASLIK}: {ALT}">']
    p.append(f"""<defs>
<linearGradient id="gok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['gok'][0]}"/><stop offset=".55" stop-color="{t['gok'][1]}"/><stop offset="1" stop-color="{t['gok'][2]}"/></linearGradient>
<linearGradient id="zemin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t['zemin']}"/><stop offset="1" stop-color="{t['zemin2']}"/></linearGradient>
<radialGradient id="hare"><stop offset="0" stop-color="{t['pencere']}" stop-opacity="{t['hare_op']}"/><stop offset="1" stop-color="{t['pencere']}" stop-opacity="0"/></radialGradient>
<linearGradient id="kuzey1" gradientUnits="userSpaceOnUse" x1="380" y1="0" x2="1240" y2="0"><stop offset="0" stop-color="#3df5b0" stop-opacity="0"/><stop offset=".3" stop-color="#3df5b0"/><stop offset=".7" stop-color="#4cc9f0"/><stop offset="1" stop-color="#4cc9f0" stop-opacity="0"/></linearGradient>
<linearGradient id="kuzey2" gradientUnits="userSpaceOnUse" x1="300" y1="0" x2="1220" y2="0"><stop offset="0" stop-color="#4cc9f0" stop-opacity="0"/><stop offset=".5" stop-color="#a98bff"/><stop offset="1" stop-color="#ff8fc7" stop-opacity="0"/></linearGradient>
<linearGradient id="iz" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<radialGradient id="ayhare"><stop offset="0" stop-color="{t['isik']}" stop-opacity=".55"/><stop offset="1" stop-color="{t['isik']}" stop-opacity="0"/></radialGradient>
<filter id="bulanik" filterUnits="userSpaceOnUse" x="0" y="-100" width="1200" height="400"><feGaussianBlur stdDeviation="16"/></filter>
<clipPath id="kirp"><rect width="{G}" height="{Y}" rx="14"/></clipPath>
</defs>
<style>
text{{font-family:'Segoe UI',-apple-system,BlinkMacSystemFont,Roboto,Helvetica,Arial,sans-serif}}
.kar{{fill:{t['kar']};animation:dus linear infinite}}
@keyframes dus{{from{{transform:translate(0,-12px)}}to{{transform:translate(var(--k),{Y + 12}px)}}}}
.hare{{animation:titre 5s ease-in-out infinite}}
@keyframes titre{{0%,100%{{opacity:1}}50%{{opacity:.7}}}}
.kuzey{{animation:dalga 12s ease-in-out infinite alternate}}
.kuzey.iki{{animation-duration:17s;animation-direction:alternate-reverse}}
@keyframes dalga{{from{{transform:translate(-50px,6px);opacity:.4}}to{{transform:translate(60px,-8px);opacity:.85}}}}
.yildiz{{animation:parla 4s ease-in-out infinite}}
@keyframes parla{{50%{{opacity:.15}}}}
.kayan{{opacity:0;animation:kay 11s ease-in 2s infinite}}
@keyframes kay{{0%{{transform:translate(0,0);opacity:0}}1%{{opacity:1}}9%,100%{{transform:translate(-330px,120px);opacity:0}}}}
.duman{{opacity:0;animation:tut 7s ease-out infinite}}
@keyframes tut{{0%{{transform:translate(0,0);opacity:0}}15%{{opacity:.6}}100%{{transform:translate(34px,-95px);opacity:0}}}}
.satir{{opacity:0;animation:degis {len(SATIRLAR) * 4}s linear infinite}}
@keyframes degis{{0%{{opacity:0}}2%,18%{{opacity:1}}20%,100%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.hare,.kuzey,.yildiz,.kayan,.duman,.satir{{animation:none}}.kuzey{{opacity:.6}}.satir:first-of-type{{opacity:1}}.kar{{animation:none;transform:translateY(var(--d))}}}}
</style>
<g clip-path="url(#kirp)"><rect width="{G}" height="{Y}" fill="url(#gok)"/>""")
    if t["yildiz"]:
        for _ in range(60):
            p.append(f'<circle class="yildiz" style="animation-delay:-{r.uniform(0, 4):.1f}s" cx="{r.uniform(0, G):.0f}" cy="{r.uniform(8, 190):.0f}" r="{r.choice([.8, 1.1, 1.6])}" '
                     f'fill="#fff" opacity="{r.uniform(.3, .85):.2f}"/>')
        # Kuzey ışıkları ve kayan yıldız
        p.append('<g filter="url(#bulanik)" fill="none" stroke-linecap="round">'
                 '<path class="kuzey" d="M380 120C520 30 660 150 800 70S1060 40 1240 110" stroke="url(#kuzey1)" stroke-width="46"/>'
                 '<path class="kuzey iki" d="M300 70C480 130 620 10 790 50S1050 120 1220 30" stroke="url(#kuzey2)" stroke-width="34"/></g>'
                 '<path class="kayan" d="M960 54l80 -29" stroke="url(#iz)" stroke-width="2.5" stroke-linecap="round"/>')
    else:
        for x, y in [(660, 70), (850, 105)]:  # bulutlar
            p.append(f'<g class="kuzey" fill="#fff"><ellipse cx="{x}" cy="{y}" rx="62" ry="13"/>'
                     f'<circle cx="{x - 18}" cy="{y - 9}" r="17"/><circle cx="{x + 14}" cy="{y - 13}" r="22"/></g>')
    p.append('<circle cx="1070" cy="78" r="90" fill="url(#ayhare)"/>')
    p.append(f'<circle cx="1070" cy="78" r="30" fill="{t["isik"]}" opacity="{t["isik_op"]}"/>')

    for i, tepeler in enumerate(DAGLAR):
        yol = " ".join(f"L{x} {y}" for x, y in tepeler)
        p.append(f'<path d="M0 {Y} {yol} L{G} {Y}Z" fill="{t["dag"][i]}"/>')
        if i == 0:  # en arkadaki yüksek zirvelerin karı
            for (x0, y0), (x, y), (x1, y1) in zip(tepeler, tepeler[1:], tepeler[2:]):
                if y < y0 and y < y1:
                    a = .38
                    lx, ly = x + (x0 - x) * a, y + (y0 - y) * a
                    rx, ry = x + (x1 - x) * a, y + (y1 - y) * a
                    p.append(f'<path d="M{x} {y}L{rx:.0f} {ry:.0f}L{x + 9} {(y + ry) / 2 + 5:.0f}'
                             f'L{x - 4} {ry + 2:.0f}L{x - 14} {(y + ly) / 2 + 7:.0f}L{lx:.0f} {ly:.0f}Z" '
                             f'fill="{t["zirve"]}" opacity="{t["zirve_op"]}"/>')

    p.append(f'<path d="M0 345C180 318 360 352 560 340S900 312 1200 336V{Y}H0Z" fill="url(#zemin)"/>')
    for i in range(46):  # uzaktaki orman
        x = i * 27 + r.uniform(-8, 8)
        if not 830 < x < 955:
            p.append(f'<g opacity=".55">{cam(round(x), 346, r.uniform(20, 38), t["cam"], t["cati"])}</g>')
    for x, y, boy in [(40, 352, 66), (84, 350, 48), (128, 354, 58), (610, 344, 40), (648, 346, 56), (690, 342, 44),
                      (770, 342, 72), (1010, 340, 84), (1052, 343, 60), (1100, 344, 94), (1150, 348, 70)]:
        p.append(cam(x, y, boy, t["cam"], t["cati"]))

    # Penceresi yanan kulübe
    p.append('<circle class="hare" cx="890" cy="318" r="95" fill="url(#hare)"/>'
             f'<rect x="850" y="300" width="84" height="42" fill="{t["kulube"]}"/>'
             f'<rect x="912" y="262" width="10" height="26" fill="{t["kulube"]}"/><rect x="910" y="259" width="14" height="5" rx="2.5" fill="{t["cati"]}"/>'
             f'<path d="M840 303L892 266L944 303Q892 297 840 303Z" fill="{t["cati"]}" stroke="{t["cati"]}" stroke-width="5" stroke-linejoin="round"/>')
    for x in (861, 907):
        p.append(f'<rect x="{x}" y="310" width="16" height="15" rx="1" fill="{t["pencere"]}"/>'
                 f'<path d="M{x + 8} 310v15M{x} 317.5h16" stroke="{t["kulube"]}" stroke-width="1.5"/>')
    p.append(f'<rect x="884" y="315" width="15" height="27" rx="1" fill="{t["pencere"]}" opacity=".45"/>')

    # Bacadan çıkan duman
    for i in range(4):
        p.append(f'<circle class="duman" style="animation-delay:{i * 1.75}s" cx="917" cy="252" r="{6 + i % 2 * 2}" fill="{t["duman"]}"/>')
    # Kardan adam
    p.append('<g stroke="#8fb2c8" fill="#fff"><circle cx="980" cy="345" r="15"/><circle cx="980" cy="323" r="10"/></g>'
             '<path d="M966 341l-14 -11M994 341l14 -11" stroke="#6a4636" stroke-width="2" stroke-linecap="round"/>'
             '<path d="M970 330q10 5 20 0l-1 5q-3 2 -5 1l1 10h-5v-9q-6 0 -9 -2Z" fill="#d94f3d"/>'
             '<path d="M970 316h20v-3h-4v-10h-12v10h-4Z" fill="#c0432f"/>'
             '<circle cx="976" cy="321" r="1.3" fill="#20323f"/><circle cx="983" cy="321" r="1.3" fill="#20323f"/>'
             '<path d="M979 324l-9 2 9 1Z" fill="#ff8a3d"/>')
    # Öndeki büyük çamlar
    for x, y, boy in [(8, 404, 120), (196, 408, 74), (236, 412, 100), (1184, 410, 128)]:
        p.append(cam(x, y, boy, t["cam"], t["cati"]))

    # Sırayla değişen yazılar
    p.append(f'<rect x="64" y="186" width="440" height="40" rx="20" fill="{t["hap"]}" opacity=".82"/>'
             f'<circle cx="86" cy="206" r="5" fill="{t["kor"]}"/><g>')
    for i, satir in enumerate(SATIRLAR):
        p.append(f'<text class="satir" style="animation-delay:{i * 4}s" x="102" y="212.5" font-size="18.5" '
                 f'font-weight="600" fill="{t["hap_yazi"]}">{satir}</text>')
    p.append("</g>")

    p.append(f'<text x="64" y="122" font-size="66" font-weight="700" letter-spacing="-1.5" fill="{t["baslik"]}">{BASLIK}</text>'
             f'<text x="67" y="164" font-size="25" fill="{t["alt"]}">{ALT}</text>')

    for _ in range(70):
        sure = r.uniform(11, 24)
        p.append(f'<circle class="kar" cx="{r.uniform(0, G):.0f}" cy="0" r="{r.choice([1.2, 1.6, 2.1, 2.8])}" opacity="{r.uniform(.5, .95):.2f}" '
                 f'style="--k:{r.uniform(-50, 50):.0f}px;--d:{r.uniform(0, Y):.0f}px;animation-duration:{sure:.1f}s;animation-delay:-{r.uniform(0, sure):.1f}s"/>')
    p.append("</g></svg>")
    return "\n".join(p)


def ayrac(t):
    """Bölümler arasına giren, ortasında dönen kar tanesi olan çamlı çizgi."""
    p = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 56" width="1200" height="56">'
         f'<defs><linearGradient id="c" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["cizgi"]}" stop-opacity="0"/>'
         f'<stop offset=".5" stop-color="{t["cizgi"]}"/><stop offset="1" stop-color="{t["cizgi"]}" stop-opacity="0"/></linearGradient></defs>'
         '<style>.t{transform-box:fill-box;transform-origin:center;animation:don 18s linear infinite}@keyframes don{to{transform:rotate(360deg)}}'
         '@media (prefers-reduced-motion:reduce){.t{animation:none}}</style>'
         '<rect x="0" y="43" width="1200" height="2" fill="url(#c)"/>']
    for x, boy in [(430, 22), (456, 32), (484, 26), (510, 36), (690, 36), (716, 26), (744, 32), (770, 22)]:
        p.append(cam(x, 44, boy, t["cizgi"], "#fff"))
    kol = "".join(f'<path transform="rotate({a})" d="M0 0V-17M0 -10l-5 -5M0 -10l5 -5"/>' for a in range(0, 360, 60))
    p.append(f'<g transform="translate(600 22)"><g class="t" stroke="{t["kor"]}" stroke-width="2.2" '
             f'stroke-linecap="round" fill="none">{kol}</g></g></svg>')
    return "\n".join(p)


if __name__ == "__main__":
    os.makedirs("assets", exist_ok=True)
    for ad, tema in TEMALAR.items():
        with open(f"assets/afis-{ad}.svg", "w", encoding="utf-8", newline="\n") as f:
            f.write(ciz(tema))
        with open(f"assets/ayrac-{ad}.svg", "w", encoding="utf-8", newline="\n") as f:
            f.write(ayrac(tema))
    print("Afişler yazıldı")
