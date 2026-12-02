"""Gedeelde huisstijl (overgenomen uit WK4/Docentinstructie_intakegesprek_BKN-C01.html) en paginaskelet."""
import pathlib

LOGO = (pathlib.Path(__file__).parent / "logo.svg").read_text().strip()

CSS = r"""
:root{
  /* HAN-huisstijl: één schreeuwende kleur op zwart-wit */
  --han:#E50056; --han2:#FFE1EC; --ink:#000000; --paper:#FFFFFF;
  --grey:#454545; --grey2:#767676; --wash:#F2F2F0; --panel2:#E6E6E3;
  --mens2:#FFE875;
  /* kaartkleuren uit de docenteninstructie: groen, grijs, blauw, geel */
  --vt:#8FDAAB; --dg:#D9D9D5; --at:#A8D0FF; --ob:#FFE875;
  /* houdingen */
  --rood:#D7261E; --oranje:#F08A00; --groen:#23945A;
  --bw:3px; --sh:5px 5px 0 var(--ink);
  --f:"Avenir Next","Avenir","Nunito Sans","Segoe UI",Helvetica,Arial,sans-serif;
  --fm:ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,monospace;
}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--wash);color:var(--ink);font:16px/1.55 var(--f);-webkit-font-smoothing:antialiased}
.wrap{max-width:940px;margin:0 auto;display:grid;gap:44px;padding:32px 16px 64px}
h1,h2,h3{text-wrap:balance;margin:0;overflow-wrap:break-word;hyphens:auto}
h1{font-size:clamp(32px,6vw,56px);line-height:.96;letter-spacing:-.035em;font-weight:800;text-transform:uppercase}
h2{font-size:clamp(24px,3.4vw,32px);line-height:1.05;letter-spacing:-.025em;font-weight:800;
  display:flex;align-items:center;gap:12px;padding-bottom:10px;border-bottom:var(--bw) solid var(--ink)}
h2::before{content:"";flex:none;width:16px;height:16px;background:var(--han)}
h3{font-size:18px;line-height:1.2;font-weight:800;margin-top:4px}
p{margin:0;max-width:68ch}
b,strong{font-weight:700}
section{display:grid;gap:18px}

/* ---------- logobalk en navigatie ---------- */
.topbar,.foot{background:var(--ink);color:var(--paper);display:flex;align-items:center;gap:18px;padding:0 20px 0 max(16px,calc((100% - 908px)/2))}
.topbar{height:56px;border-bottom:4px solid var(--han)}
.foot{min-height:52px;font:700 12px/1.3 var(--fm);letter-spacing:.06em}
.logo{flex:none;display:block;height:26px;width:auto}
.who{font:700 12px/1 var(--fm);letter-spacing:.16em;text-transform:uppercase;opacity:.82}
.sp{flex:1}
.sitenav{background:var(--paper);border-bottom:var(--bw) solid var(--ink)}
.sitenav .rij{max-width:940px;margin:0 auto;padding:10px 16px;display:flex;flex-wrap:wrap;gap:8px 22px;align-items:center}
.sitenav ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:4px;align-items:center}
.sitenav .groep{font:700 11px/1 var(--fm);letter-spacing:.14em;text-transform:uppercase;color:var(--grey2);margin-right:4px}
.sitenav a{display:inline-block;padding:7px 10px;font:700 12.5px/1 var(--fm);letter-spacing:.05em;text-transform:uppercase;text-decoration:none;border:2px solid transparent}
.sitenav a:hover{border-color:var(--ink)}
.sitenav a:focus-visible{outline:3px solid var(--han);outline-offset:2px}
.sitenav a[aria-current=page]{background:var(--han);color:var(--paper);border-color:var(--ink)}

/* ---------- kop ---------- */
header.kop{background:var(--han);color:var(--paper);border:var(--bw) solid var(--ink);box-shadow:10px 10px 0 var(--ink);
  padding:28px clamp(18px,4vw,40px) 30px;display:grid;gap:16px}
.eyebrow{justify-self:start;background:var(--ink);color:var(--paper);padding:6px 12px 5px;
  font:700 12px/1.2 var(--fm);letter-spacing:.14em;text-transform:uppercase}
header.kop .eyebrow{background:var(--paper);color:var(--ink)}
.meta{display:flex;flex-wrap:wrap;gap:10px}
.chip{border:3px solid currentColor;padding:7px 12px;font:700 13px/1.15 var(--fm);letter-spacing:.04em;text-transform:uppercase}
.lede{font-size:19px;line-height:1.45;font-weight:600;max-width:64ch}
header.kop .callout{color:var(--ink)}

/* ---------- blokken ---------- */
.callout{background:var(--mens2);border:var(--bw) solid var(--ink);box-shadow:var(--sh);padding:14px 18px;display:grid;gap:8px}
.callout>strong{justify-self:start;background:var(--ink);color:var(--paper);padding:5px 11px 4px;
  font:700 12px/1.2 var(--fm);letter-spacing:.12em;text-transform:uppercase}
.callout.han{background:var(--han);color:var(--paper)}
.callout.han>strong{background:var(--paper);color:var(--han)}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px}
.box{background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);padding:16px 18px;display:grid;gap:10px;align-content:start}
.box h3{margin:0}
.box.vt{border-top:12px solid var(--vt)} .box.dg{border-top:12px solid var(--dg)}
.box.at{border-top:12px solid var(--at)} .box.ob{border-top:12px solid var(--ob)}
ul,ol{margin:0;padding-left:22px;display:grid;gap:6px}
li{max-width:66ch}
main ul:not(.check):not(.plain){list-style:none;padding-left:24px}
main ul:not(.check):not(.plain)>li{position:relative}
main ul:not(.check):not(.plain)>li::before{content:"";position:absolute;left:-22px;top:.5em;width:10px;height:10px;background:var(--han)}
ol li::marker{font:800 14px var(--fm);color:var(--han)}
.check{list-style:none;padding-left:26px}
.check li{position:relative}
.check li::before{content:"";position:absolute;left:-25px;top:4px;width:14px;height:14px;border:2.5px solid var(--ink);background:var(--paper)}
.plain{list-style:none;padding:0}
.muted{color:var(--grey)}
.small{font-size:14.5px}
.note{background:var(--paper);border:var(--bw) solid var(--ink);border-top:9px solid var(--han);box-shadow:var(--sh);padding:14px 18px;display:grid;gap:8px}
.emo{font-style:normal}

/* ---------- tabellen ---------- */
.tablewrap{overflow-x:auto;background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh)}
.tablewrap:focus-visible{outline:3px solid var(--han);outline-offset:3px}
table{border-collapse:collapse;width:100%;min-width:600px}
th,td{text-align:left;vertical-align:top;padding:12px 14px;border-top:2px solid var(--ink)}
thead th{font:700 12px/1.2 var(--fm);letter-spacing:.1em;text-transform:uppercase;color:var(--paper);background:var(--ink);border-top:0}
tbody th{font-weight:700}
td.t{font:800 14px/1.4 var(--fm);white-space:nowrap;font-variant-numeric:tabular-nums;color:var(--han)}
tr.accent td,tr.accent th{background:var(--han2)}

/* ---------- houdingsbolletjes ---------- */
.dot{display:inline-block;width:.8em;height:.8em;border-radius:50%;border:1.5px solid var(--ink);vertical-align:-.05em;margin:0 .15em}
.dot.rood{background:var(--rood)} .dot.oranje{background:var(--oranje)} .dot.groen{background:var(--groen)}

/* ---------- tijdbalk (proportioneel) ---------- */
.tl{display:flex;border:var(--bw) solid var(--ink);box-shadow:var(--sh);background:var(--paper)}
.tl>div{flex:var(--m) 1 0;min-width:74px;padding:10px 10px 12px;border-right:2px solid var(--ink);display:grid;align-content:space-between;gap:8px}
.tl>div:last-child{border-right:0}
.tl b{font-size:14px;line-height:1.15;hyphens:auto}
.tl .min{font:800 13px/1 var(--fm);color:var(--han)}
.tl .hl{background:var(--han);color:var(--paper)} .tl .hl .min{color:var(--paper)}
.tl .meet{background:var(--han2)}
@media (max-width:700px){.tl{flex-direction:column}.tl>div{border-right:0;border-bottom:2px solid var(--ink);display:flex;justify-content:space-between}.tl>div:last-child{border-bottom:0}}

/* ---------- knoppen ---------- */
.pdfknop{font:700 12px/1 var(--fm);letter-spacing:.1em;text-transform:uppercase;color:var(--paper);background:transparent;
  border:2px solid var(--paper);padding:8px 12px;cursor:pointer;display:inline-flex;align-items:center;gap:8px;text-decoration:none}
.pdfknop:hover,.pdfknop:focus-visible{background:var(--han);border-color:var(--han);outline:none}
.pdfknop svg{width:14px;height:14px}
.knoppen{display:flex;gap:8px}
.knop{font:700 13px/1 var(--fm);letter-spacing:.06em;text-transform:uppercase;background:var(--paper);color:var(--ink);
  border:var(--bw) solid var(--ink);box-shadow:3px 3px 0 var(--ink);padding:10px 14px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:8px}
.knop:hover{background:var(--han2)}
.knop:focus-visible{outline:3px solid var(--han);outline-offset:2px}
.knop.zwart{background:var(--ink);color:var(--paper)} .knop.zwart:hover{background:var(--han)}
.knop[aria-pressed=true]{background:var(--han);color:var(--paper)}
a{color:inherit;text-decoration-color:var(--han);text-decoration-thickness:2px;text-underline-offset:3px}
footer.bron{font-size:13.5px;color:var(--grey);border-top:var(--bw) solid var(--ink);padding-top:16px;display:grid;gap:6px}
@media (max-width:640px){.topbar .who{display:none}.pdfknop{padding:8px 9px;letter-spacing:.04em}}
@media (max-width:440px){.pdfknop .lbl{display:none}.pdfknop svg{width:16px;height:16px}}

@page{size:A4;margin:14mm 12mm}
@media print{
  .sitenav,.pdfknop,.knoppen,.noprint{display:none!important}
  body{background:#fff;font-size:13.5px}
  .wrap{display:block;padding:12px 0 0;max-width:none}
  .wrap>section,.wrap>header{margin-top:24px}
  .wrap>header:first-child{margin-top:0}
  section>*+*{margin-top:12px}
  header.kop,.box,.tablewrap,.callout,.note,.tl,.stat{box-shadow:none!important}
  .box,.note,.callout,tr,h3,.tl,.stat,figure{break-inside:avoid}
  h2,h3{break-after:avoid}
  .tablewrap{overflow:visible}
  table{min-width:0}
  th,td{padding:8px 10px}
  .topbar{padding-left:16px}
  .lede{font-size:16px}
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
"""

NAV = [
    (None, [("index.html", "Start")]),
    ("Docent", [("docent.html", "Docentinstructie"), ("kaarten.html", "Spelkaarten"), ("bord.html", "Bord")]),
    ("Student", [("student.html", "Spelinstructie"), ("werkblad.html", "Werkblad")]),
]
# Studentversie (GitHub Pages): geen links naar de startpagina en het docentdeel, want die staan daar niet.
NAV_STUDENT = [(None, [("student.html", "Spelinstructie"), ("werkblad.html", "Werkblad")])]

DL_ICON = '<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 1v9M4 6l4 4 4-4M2 14h12"/></svg>'


def pdfknop(href, label="Download PDF", attrs=""):
    return (f'<a class="pdfknop" href="{href}" download {attrs}>{DL_ICON}'
            f'<span class="lbl">{label}</span></a>')


def nav(current):
    parts = []
    for groep, links in NAV:
        cur = ' aria-current="page"'
        items = "".join(
            f'<li><a href="{h}"{cur if h == current else ""}>{t}</a></li>' for h, t in links)
        label = f'<span class="groep" id="nav-{groep.lower()}">{groep}</span>' if groep else ""
        lab = f' aria-labelledby="nav-{groep.lower()}"' if groep else ""
        parts.append(f'<div style="display:flex;align-items:center;gap:6px">{label}<ul{lab}>{items}</ul></div>')
    return f'<nav class="sitenav" aria-label="Simulatiespel"><div class="rij">{"".join(parts)}</div></nav>'


def page(*, title, current, body, knoppen="", css="", script="", bodycls=""):
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{CSS}{css}</style>
</head>
<body class="{bodycls}">
<div class="topbar">{LOGO}<span class="who">Praktijkopdracht 5 · C-cluster</span><span class="sp"></span><span class="knoppen">{knoppen}</span></div>
{nav(current)}
<main class="wrap">
{body}
</main>
<div class="foot"><span>Simulatiespel veranderrollen · casus SoundWave BV</span><span class="sp"></span><span>Week 13 · projectdag 2 · blok 1</span></div>
{f"<script>{script}</script>" if script else ""}
</body>
</html>
"""
