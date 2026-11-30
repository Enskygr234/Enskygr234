"""Profil için sade özet kartını çizer (dış servis gerektirmez).

Çıktı: dist/ozet-koyu.svg ve dist/ozet-acik.svg
       (açık repo, son bir yıldaki katkı, dil sayısı ve dillerin kod baytına göre oranı)

Kullanım: python istatistik.py
  REPOLAR="a,b,c" ortam değişkeni verilirse kullanıcı listesi yerine bu repolar okunur.
Veri alınamazsa eski kartlar olduğu gibi bırakılır.
"""
import json
import os
import re
import urllib.request

KULLANICI = "Enskygr234"
CIKTI = "dist"

DIL_RENK = {
    "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "HTML": "#e34c26", "CSS": "#663399",
    "Python": "#3572A5", "Java": "#b07219", "Kotlin": "#A97BFF", "C#": "#178600",
    "C++": "#f34b7d", "C": "#555555", "Shell": "#89e051", "PowerShell": "#012456",
    "GDScript": "#355570", "Dart": "#00B4AB", "Vue": "#41b883", "Batchfile": "#C1F12E",
    "ShaderLab": "#222c37", "HLSL": "#aace60", "GLSL": "#5686a5", "Lua": "#000080",
}
GIZLE = {"Batchfile", "Procfile", "Dockerfile", "Makefile"}

TEMALAR = {
    "koyu": {"zemin": "#0f2033", "kenar": "#24405a", "yazi": "#eef6fa", "soluk": "#9db8c9", "diger": "#5f7f95",
             "kutu": "#162d45", "vurgu": ["#ffb35c", "#5fd0f5", "#5ee6b0"]},
    "acik": {"zemin": "#f5fafd", "kenar": "#cfe0eb", "yazi": "#12344a", "soluk": "#4a6b80", "diger": "#9db4c3",
             "kutu": "#ffffff", "vurgu": ["#b35900", "#14709b", "#0f7a55"]},
}


def api(yol):
    basliklar = {"Accept": "application/vnd.github+json", "User-Agent": "profil-istatistik"}
    if os.environ.get("GITHUB_TOKEN"):
        basliklar["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    url = yol if yol.startswith("http") else "https://api.github.com/" + yol
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=basliklar), timeout=30) as c:
            return json.load(c)
    except Exception as hata:
        print("API olmadı:", yol, hata)
        return None


def graphql(sorgu, degiskenler):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return None
    istek = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": sorgu, "variables": degiskenler}).encode(),
        headers={"Authorization": "Bearer " + token, "User-Agent": "profil-istatistik",
                 "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(istek, timeout=30) as c:
            return json.load(c).get("data")
    except Exception as hata:
        print("GraphQL olmadı:", hata)
        return None


def repolari_al():
    adlar = [a.strip() for a in os.environ.get("REPOLAR", "").split(",") if a.strip()]
    if adlar:
        return [r for r in (api(f"repos/{KULLANICI}/{a}") for a in adlar) if r]
    repolar, sayfa = [], 1
    while True:
        parca = api(f"users/{KULLANICI}/repos?per_page=100&type=owner&page={sayfa}")
        if not parca:
            break
        repolar += parca
        if len(parca) < 100:
            break
        sayfa += 1
    return repolar


def katki_al():
    veri = graphql("""query($u:String!){user(login:$u){contributionsCollection{
        contributionCalendar{totalContributions}}}}""", {"u": KULLANICI})
    if veri and veri.get("user"):
        return veri["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    # Yedek: karlı katkı grafiğindeki toplamı oku
    try:
        with open(os.path.join(CIKTI, "kar-koyu.svg"), encoding="utf-8") as f:
            m = re.search(r"Son bir yılda ([\d.,]+) katkı", f.read())
            if m:
                return int(re.sub(r"\D", "", m.group(1)))
    except OSError:
        pass
    return None


def diller(repolar):
    toplam = {}
    for r in repolar:
        if r.get("fork") or r.get("archived"):
            continue
        for dil, bayt in (api(f"repos/{KULLANICI}/{r['name']}/languages") or {}).items():
            if dil not in GIZLE:
                toplam[dil] = toplam.get(dil, 0) + bayt
    hepsi = sum(toplam.values())
    if not hepsi:
        return [], None
    sirali = sorted(toplam.items(), key=lambda x: -x[1])
    ilk = [(d, b / hepsi) for d, b in sirali[:6]]
    kalan = 1 - sum(o for _, o in ilk)
    if kalan > 0.005:
        ilk.append(("Diğer", kalan))
    return ilk, len(toplam)


def sayi(n):
    return "—" if n is None else f"{n:,}".replace(",", ".")


def svg_ozet(veri, t):
    G, Y = 800, 262
    etiket = (f"{sayi(veri['repo'])} açık repo, son bir yılda {sayi(veri['katki'])} katkı, {sayi(veri['dil_sayisi'])} dil. "
              + ", ".join(f"{d} %{o * 100:.1f}" for d, o in veri["diller"]))
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {G} {Y}" width="{G}" height="{Y}" role="img" aria-label="{etiket}">',
         f"""<style>
text{{font-family:'Segoe UI',-apple-system,BlinkMacSystemFont,Roboto,Helvetica,Arial,sans-serif;fill:{t['soluk']};font-size:15px}}
.d{{fill:{t['yazi']};font-weight:600}}
.gir{{opacity:0;animation:gir .8s ease-out forwards}}
@keyframes gir{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.serit{{transform-origin:32px 0;animation:ac 1.6s cubic-bezier(.2,.8,.2,1) both}}
@keyframes ac{{from{{transform:scaleX(0)}}to{{transform:none}}}}
.tane{{transform-box:fill-box;transform-origin:center;animation:don 20s linear infinite}}
@keyframes don{{to{{transform:rotate(360deg)}}}}
@media (prefers-reduced-motion:reduce){{.gir,.serit,.tane{{animation:none;opacity:1}}}}
</style>""",
         f'<rect x=".5" y=".5" width="{G - 1}" height="{Y - 1}" rx="12" fill="{t["zemin"]}" stroke="{t["kenar"]}"/>']
    for i, (ad, deger) in enumerate([("açık repo", veri["repo"]), ("son 1 yılda katkı", veri["katki"]),
                                     ("kullanılan dil", veri["dil_sayisi"])]):
        x, renk = 32 + i * 250, t["vurgu"][i]
        kol = "".join(f'<path transform="rotate({k})" d="M0 0V-17M0 -10l-5 -5M0 -10l5 -5"/>' for k in range(0, 360, 60))
        p.append(f'<g class="gir" style="animation-delay:{i * .15:.2f}s">'
                 f'<rect x="{x}" y="28" width="236" height="92" rx="12" fill="{t["kutu"]}" stroke="{t["kenar"]}"/>'
                 f'<text x="{x + 20}" y="74" style="font-size:38px;font-weight:700;fill:{renk}">{sayi(deger)}</text>'
                 f'<text x="{x + 20}" y="102">{ad}</text>'
                 f'<g transform="translate({x + 200} 64)"><g class="tane" stroke="{renk}" stroke-width="2" '
                 f'stroke-linecap="round" fill="none" opacity=".75">{kol}</g></g></g>')

    x0, w = 32, G - 64
    p.append(f'<clipPath id="serit"><rect x="{x0}" y="144" width="{w}" height="16" rx="8"/></clipPath><g clip-path="url(#serit)"><g class="serit">')
    x = x0
    for dil, oran in veri["diller"]:
        p.append(f'<rect x="{x:.1f}" y="144" width="{oran * w:.1f}" height="16" fill="{DIL_RENK.get(dil, t["diger"])}" '
                 f'stroke="{t["zemin"]}" stroke-width="1"/>')
        x += oran * w
    p.append("</g></g>")
    for i, (dil, oran) in enumerate(veri["diller"]):
        x, y = x0 + (i % 4) * 187, 194 + (i // 4) * 34
        p.append(f'<circle cx="{x + 6}" cy="{y - 5}" r="6" fill="{DIL_RENK.get(dil, t["diger"])}" stroke="{t["kenar"]}"/>'
                 f'<text x="{x + 20}" y="{y}"><tspan class="d">{dil}</tspan> %{oran * 100:.1f}</text>')
    p.append("</svg>")
    return "\n".join(p)


if __name__ == "__main__":
    repolar = [r for r in repolari_al() if not r.get("private")]
    if not repolar:
        print("Repo listesi alınamadı, kartlar değişmedi")
        raise SystemExit(0)
    veri = {"repo": len(repolar), "katki": katki_al()}
    veri["diller"], veri["dil_sayisi"] = diller(repolar)
    print(veri)
    if not veri["diller"]:
        print("Dil verisi alınamadı, kartlar değişmedi")
        raise SystemExit(0)
    os.makedirs(CIKTI, exist_ok=True)
    for ad, tema in TEMALAR.items():
        with open(os.path.join(CIKTI, f"ozet-{ad}.svg"), "w", encoding="utf-8") as f:
            f.write(svg_ozet(veri, tema))
    print("Özet kartları yazıldı")
