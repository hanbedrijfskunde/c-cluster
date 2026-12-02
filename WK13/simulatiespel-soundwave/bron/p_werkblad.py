"""Pagina Werkblad 'Van simulatie naar je eigen implementatieplan' en de A3-poster houding x invloed."""
from shell import page, pdfknop, LOGO
from p_kaarten import dot


def cellen(kolommen, rijen, sleutel, eerste=None):
    """Lege invulrijen. eerste: vaste tekst in de eerste kolom per rij (of None)."""
    uit = []
    for r in range(rijen):
        tds = []
        for c, kol in enumerate(kolommen):
            if eerste and c == 0:
                tds.append(f'<th scope="row">{eerste[r]}</th>')
                continue
            label = f"{kol}, rij {r + 1}" if not eerste else f"{eerste[r]}: {kol}"
            label = label.replace("<", "").replace(">", "")
            tds.append(f'<td contenteditable="plaintext-only" data-k="{sleutel}-{r}-{c}" aria-label="{label}"></td>')
        uit.append("<tr>" + "".join(tds) + "</tr>")
    return "".join(uit)


def tabel(kop, sleutel, rijen, eerste=None, label=""):
    th = "".join(f"<th>{k}</th>" for k in kop)
    return (f'<div class="tablewrap" tabindex="0" role="region" aria-label="{label}"><table class="invul">'
            f'<thead><tr>{th}</tr></thead><tbody>{cellen(kop, rijen, sleutel, eerste)}</tbody></table></div>')


CSS = r"""
.invul td{height:58px;background:#fff;cursor:text}
.invul td:focus{outline:3px solid var(--han);outline-offset:-3px;background:var(--han2)}
.invul td:empty::after{content:"";}
.invul th[scope=row]{white-space:nowrap;background:var(--wash)}
.groepnaam{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font:700 13px/1 var(--fm);letter-spacing:.08em;text-transform:uppercase}
.groepnaam span[contenteditable]{min-width:280px;border-bottom:var(--bw) solid var(--ink);padding:6px 4px;font:700 18px/1.2 var(--f);text-transform:none;letter-spacing:0}
.groepnaam span[contenteditable]:focus{outline:3px solid var(--han);outline-offset:2px}
.opslag{font-size:13.5px;color:var(--grey)}
.vragen{counter-reset:v;list-style:none;padding:0;display:grid;gap:10px}
.vragen li{counter-increment:v;max-width:none;background:var(--paper);border:2px solid var(--ink);padding:10px 12px 10px 50px;position:relative}
.vragen li::before{content:counter(v);position:absolute;left:0;top:0;bottom:0;width:38px;display:grid;place-content:center;background:var(--han);color:var(--paper);font:800 15px/1 var(--fm)}
@media print{
  .invul td{height:12mm}
  .opslag{display:none}
  .tablewrap,.vragen,.wrap>section{break-inside:avoid}
}
"""


def pagina():
    rollen = ["🎯 Sponsor", "🌟 Champion", "🧭 Regisseur", "🚀 Trekker", "🔧 Change agent(s)"]
    body = f"""
<header class="kop">
  <div class="eyebrow">Werkblad · per projectgroep</div>
  <h1>Van simulatie naar je eigen implementatieplan</h1>
  <div class="meta"><span class="chip">Transfer · 45 min</span><span class="chip">Eén werkblad per projectgroep</span></div>
  <p class="lede">De uitkomst verwerk je in de communicatieparagraaf van je implementatieplan.</p>
  <p class="groepnaam">Projectgroep <span contenteditable="plaintext-only" data-k="groep" aria-label="Naam projectgroep"></span></p>
</header>

<section class="noprint">
  <p class="opslag">Je kunt op het scherm typen in de vakken. Wat je typt, blijft bewaard in deze browser. Klaar? Kies <b>Opslaan als pdf</b> rechtsboven. <button type="button" class="knop" id="wis" style="margin-left:6px">Werkblad leegmaken</button></p>
</section>

<section>
  <h2>Onze drie lessen uit de simulatie</h2>
  {tabel(["Les", "Wat betekent dit voor ons implementatieplan?"], "les", 3, eerste=["1", "2", "3"], label="Drie lessen")}
</section>

<section>
  <h2>Stap 1: veranderrollen bij onze opdrachtgever (10 min)</h2>
  {tabel(["Rol", "Wie is dat bij onze opdrachtgever?", "Zeker of aanname?", "Wat als deze rol leeg of onzichtbaar is?"], "rol", 5, eerste=rollen, label="Veranderrollen")}
</section>

<section>
  <h2>Stap 2: de doelgroep (10 min)</h2>
  <p>Zet de betrokkenen eerst op een A3 met de assen houding (tegen → voor) en invloed (weinig → veel), net als in ronde 4 (<a href="pdf/Poster_houding-invloed_A3.pdf" download>poster A3</a>). Vul daarna de tabel in.</p>
  {tabel(["Betrokkene", "Houding", "Feit of aanname?", "Invloed", "Wat zit erachter?*", "Wat heeft diegene nodig?"], "dg", 6, label="Doelgroep")}
  <p class="small">*Nut, gebruiksgemak, sociale invloed, faciliterende condities, of macht en belangen (Davis, Venkatesh, Markus). Is de houding een aanname? Noteer hoe je die controleert bij je opdrachtgever.</p>
</section>

<section>
  <h2>Stap 3: communicatiematrix (15 min)</h2>
  {tabel(["Doelgroep", "Boodschap", "Afzender (via wie?)", "Middel", "Moment", "Wat willen we bereiken?"], "cm", 5, label="Communicatiematrix")}
</section>

<section>
  <h2>Stap 4: peercheck (10 min)</h2>
  <p>Wissel van werkblad met een andere projectgroep en beantwoord samen:</p>
  <ol class="vragen">
    <li>Is er een sponsor die zichtbaar is en de verandering uitdraagt? Zo niet: wat doen jullie daaraan?</li>
    <li>Worden de tegenstanders met veel invloed vroeg en persoonlijk benaderd, en door de juiste afzender?</li>
    <li>Welke houdingen zijn nog een aanname, en hoe controleren jullie die bij de opdrachtgever?</li>
  </ol>
  {tabel(["Vraag", "Antwoord van de andere groep"], "peer", 3, eerste=["1", "2", "3"], label="Peercheck")}
</section>

<section>
  <h2>Handvaten per rol en houding</h2>
  <div class="tablewrap" tabindex="0" role="region" aria-label="Handvaten per rol en houding">
    <table><thead><tr><th>Rol of houding</th><th>Heeft vaak nodig</th><th>Valkuil</th><th>Passende interventie</th></tr></thead><tbody>
      <tr><th scope="row">⛔ Tegenstander</th><td>Gehoord worden, erkenning, invloed op het eigen werk, zekerheid</td><td>In discussie gaan of overtuigen met argumenten</td><td>Erkennen, betrekken</td></tr>
      <tr><th scope="row">❓ Twijfelaar</th><td>Duidelijkheid, wat betekent het voor mij, voorbeelden, oefenen</td><td>Vaag blijven: „dat komt wel goed”</td><td>Informeren, ondersteunen</td></tr>
      <tr><th scope="row">🤝 Medestander</th><td>Betrokken blijven, een rol krijgen, eerlijke informatie</td><td>Vergeten, omdat ze toch al voor zijn</td><td>Betrekken, informeren</td></tr>
      <tr><th scope="row">🔧 Change agent</th><td>Ruimte, erkenning, middelen om anderen te helpen</td><td>Overvragen of niet erkennen</td><td>Erkennen, ondersteunen</td></tr>
      <tr><th scope="row">Informele leider</th><td>Vroeg betrokken worden</td><td>Pas laat benaderen</td><td>Betrekken, onderhandelen</td></tr>
      <tr><th scope="row">🎯 Sponsor</th><td>Luisteren en consequent zijn</td><td>Alleen zenden</td><td>Zichtbaar uitdragen</td></tr>
    </tbody></table>
  </div>
</section>

<footer class="bron"><span><b>Bron:</b> Simulatiespel veranderrollen – studenten, werkblad (Brightspace, Praktijkopdracht 5, 2026 P1N).</span></footer>
"""
    script = r"""
const SLEUTEL='soundwave-werkblad';
const velden=[...document.querySelectorAll('[data-k]')];
let opgeslagen={}; try{opgeslagen=JSON.parse(localStorage.getItem(SLEUTEL)||'{}')}catch(e){}
velden.forEach(v=>{ if(opgeslagen[v.dataset.k]) v.textContent=opgeslagen[v.dataset.k];
  v.addEventListener('input',()=>{opgeslagen[v.dataset.k]=v.textContent; localStorage.setItem(SLEUTEL,JSON.stringify(opgeslagen))}); });
document.getElementById('wis').addEventListener('click',()=>{
  if(!confirm('Alles wat jullie op dit werkblad hebben getypt, wordt gewist. Doorgaan?')) return;
  localStorage.removeItem(SLEUTEL); opgeslagen={}; velden.forEach(v=>v.textContent='');
});
document.getElementById('print').addEventListener('click',()=>{
  const t=document.title, g=(opgeslagen.groep||'').trim();
  document.title='Werkblad_SoundWave'+(g?'_'+g.replace(/[^\w-]+/g,'-'):'');
  addEventListener('afterprint',()=>{document.title=t},{once:true}); print();
});
"""
    knoppen = (pdfknop("pdf/Werkblad_SoundWave.pdf", "Leeg werkblad") +
               '<button type="button" class="pdfknop" id="print" title="Opent het afdrukvenster; kies daar Opslaan als PDF">'
               '<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6V1h8v5M4 12H2V6h12v6h-2M4 9h8v6H4z"/></svg>'
               '<span class="lbl">Opslaan als pdf</span></button>')
    return page(title="Werkblad simulatiespel veranderrollen · SoundWave", current="werkblad.html", body=body,
                css=CSS, script=script, knoppen=knoppen)


POSTER_CSS = r"""
@page{size:A3 landscape;margin:10mm}
*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#000;font-family:"Avenir Next","Avenir","Nunito Sans","Segoe UI",Helvetica,Arial,sans-serif}
.poster{width:400mm;height:272mm;display:grid;grid-template-rows:auto 1fr auto;gap:5mm;margin:0 auto}
.pkop{display:flex;align-items:center;gap:8mm;border-bottom:1.2mm solid #000;padding-bottom:3mm}
.pkop svg{height:11mm;width:auto}
.pkop h1{white-space:nowrap;font-size:11mm;line-height:1;margin:0;text-transform:uppercase;letter-spacing:-.03em;font-weight:800}
.pkop .sp{flex:1}
.pkop .groep{font:700 5mm/1 ui-monospace,Menlo,monospace;letter-spacing:.06em;text-transform:uppercase}
.pkop .groep span{display:inline-block;width:110mm;border-bottom:.8mm solid #000;margin-left:3mm}
.vlak{display:grid;grid-template-columns:14mm 1fr;grid-template-rows:1fr 14mm}
.y{grid-row:1;grid-column:1;display:grid;place-items:center;position:relative}
.y b{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap;font:800 6mm/1 ui-monospace,Menlo,monospace;letter-spacing:.2em}
.zones{grid-row:1;grid-column:2;display:grid;grid-template-columns:1fr 1fr 1fr;border:1.2mm solid #000;position:relative}
.zones>div{position:relative}
.zones>div+div{border-left:.6mm dashed #000}
.z1{background:#F7D4D2}.z2{background:#FCE3C4}.z3{background:#CDEBD8}
.zones .lbl{position:absolute;top:4mm;left:0;right:0;text-align:center;font:800 9mm/1 sans-serif;opacity:.55}
.zones>.hl{position:absolute;left:0;right:0;top:50%;border-top:.6mm dashed #000}
.tag{position:absolute;font:700 4.2mm/1 ui-monospace,Menlo,monospace;letter-spacing:.1em;text-transform:uppercase;background:#000;color:#fff;padding:1.5mm 2.5mm}
.x{grid-row:2;grid-column:2;display:flex;align-items:center;gap:4mm;font:800 6mm/1 ui-monospace,Menlo,monospace;letter-spacing:.2em}
.x i{flex:1;height:1.4mm;background:#E50056;position:relative}
.x i::after{content:"";position:absolute;right:-1mm;top:-2.3mm;border:3mm solid transparent;border-left:4.5mm solid #E50056;border-right:0}
.pvoet{font-size:4.2mm;display:flex;justify-content:space-between;color:#454545}
*{-webkit-print-color-adjust:exact;print-color-adjust:exact}
@media screen{body{padding:20px;background:#F2F2F0}.poster{background:#fff;padding:10mm;width:420mm;height:297mm;box-shadow:8px 8px 0 #000;border:3px solid #000;zoom:.5}}
"""


def poster():
    return f"""<!doctype html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Poster houding × invloed · SoundWave</title><style>{POSTER_CSS}</style></head>
<body>
<div class="poster">
  <div class="pkop">{LOGO}<h1>Doelgroep: houding × invloed</h1><span class="sp"></span><span class="groep">Projectgroep<span></span></span></div>
  <div class="vlak">
    <div class="y"><b>weinig · INVLOED · veel</b></div>
    <div class="zones">
      <div class="z1"><span class="lbl">tegen</span></div><div class="z2"><span class="lbl">twijfel</span></div><div class="z3"><span class="lbl">voor</span></div>
      <div class="hl"></div>
    </div>
    <div class="x"><span>HOUDING</span><span>tegen</span><i></i><span>voor</span></div>
  </div>
  <div class="pvoet"><span>Zet de betrokkenen bij jullie opdrachtgever op houding en invloed, net als in ronde 4. Vul daarna de tabel van stap 2 in.</span><span>Werkblad stap 2 · simulatiespel veranderrollen</span></div>
</div>
</body></html>
"""
