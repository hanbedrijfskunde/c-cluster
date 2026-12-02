"""Pagina Spelkaarten: rolkaarten, adviesteam, observatoren, toezeggingen, gebeurtenissen, kijkwijzer, naambordjes."""
from data import VERANDERTEAM, DOELGROEP, HOUDING_EMO, TOEZEGGINGEN, GEBEURTENISSEN, FACTOREN, SETS
from shell import page, pdfknop

SETNAMEN = [s[0] for s in SETS]


def dot(kleur):
    return f'<span class="dot {kleur}" aria-hidden="true"></span>'


def kleuren(tekst):
    """Vervang de emoji-bolletjes uit de bron door printvaste bolletjes met tekst."""
    for emo, k in (("🟢", "groen"), ("🟠", "oranje"), ("🔴", "rood")):
        tekst = tekst.replace(emo, f"{dot(k)}{k}")
    return tekst


def kaart_vt(r):
    return f"""<article class="kaart vt lvl{r['lvl']}">
<div class="kband"><span>Veranderteam</span><span class="knr">{r['nr']}</span></div>
<div class="kbody">
<h3><span class="emo">{r['emo']}</span> {r['naam']}, {r['functie']}</h3>
<p class="krol">Rol: <b>{r['rol']}</b> (veranderteam)</p>
<p><b>Jouw taak:</b> {r['taak']}</p>
<p><b>Wat jij weet:</b> {r['weet']}</p>
<p><b>Let op jezelf:</b> {r['letop']}</p>
</div>
</article>"""


def kaart_dg(r):
    afk = f" → {dot(r['afk'])}{r['afk']}." if r["afk"] else ""
    return f"""<article class="kaart dg lvl{r['lvl']}">
<div class="kband"><span>Doelgroep</span><span class="knr">{r['nr']}</span></div>
<div class="kbody">
<h3><span class="emo">{HOUDING_EMO[r['houding']]}</span> {r['naam']}, {r['functie']}</h3>
<p class="kdesc">{r['desc']}</p>
<p class="khouding"><b>Houding: {r['houding']}</b> · Start {dot(r['start'])}{r['start']} · Maximaal {dot(r['max'])}{r['max']}</p>
<p><b>Je denkt:</b> “{r['denkt']}”</p>
<p><b>Wat jou over de streep trekt:</b> {kleuren(r['trekt'])}</p>
<p><b>Afknapper:</b> {r['afknapper']}{afk}</p>
<p><b>Je luistert naar:</b> {r['luistert']}</p>
</div>
<div class="kkleur"><b>Jouw kleur</b><span>start</span><span>tussen</span><span>eind</span></div>
</article>"""


def kaarten_advies():
    factoren = "".join(
        f"<li><span class='emo'>{e}</span> <b>{n}</b> ({b}): {v} → {i}</li>" for e, n, b, v, i in FACTOREN)
    return f"""<article class="kaart at">
<div class="kband"><span>Adviesteam</span><span class="knr">A</span></div>
<div class="kbody">
<h3><span class="emo">💡</span> HR-adviseur (adviesteam)</h3>
<p><b>Jouw taak:</b> je kijkt mee met het veranderteam en adviseert de sponsor over interventies om weerstand te verlagen.</p>
<p><b>Hoe:</b> stel bij wat je ziet een diagnose. Welke factor zit achter de weerstand van deze persoon (zie kaart B), en welke interventie past erbij? Schrijf per ronde maximaal twee adviesbriefjes: <i>wie – wat zie je – welke factor – welke interventie</i>.</p>
<p><b>Bronnen in de syllabus:</b> Davis (1989) over technologieacceptatie, Venkatesh e.a. (2003) over adoptiegedrag en Markus (1983) over macht en politiek bij IT-implementaties.</p>
<p><b>Let op:</b> je bent geen deel van de doelgroep en je doet geen toezeggingen.</p>
</div>
</article>
<article class="kaart at">
<div class="kband"><span>Adviesteam</span><span class="knr">B</span></div>
<div class="kbody">
<h3><span class="emo">💡</span> HR-adviseur (adviesteam)</h3>
<p><b>Jouw taak:</b> zie kaart A. Jullie werken samen.</p>
<p><b>Geheugensteun: waar zit de weerstand?</b></p>
<ul class="plain kfactoren">{factoren}</ul>
</div>
</article>
<article class="kaart ob">
<div class="kband"><span>Observator</span><span class="knr">1</span></div>
<div class="kbody">
<h3><span class="emo">🔍</span> Observator</h3>
<p><b>Jouw taak:</b> je doet niet mee. Je kijkt, luistert en noteert.</p>
<p><b>Let op:</b></p>
<ul class="plain kstreep">
<li>Wie spreekt, wie blijft stil? Wie beïnvloedt wie?</li>
<li>Wat doet het veranderteam: zenden, vragen, luisteren, onderhandelen, erkennen?</li>
<li>Wanneer verandert iemand van houding, en wat ging eraan vooraf?</li>
<li>Welke zorgen gaan over het werk zelf: meer werkdruk, minder afwisseling of zeggenschap?</li>
</ul>
<p>Gebruik de kijkwijzer observator.</p>
</div>
</article>
<article class="kaart ob">
<div class="kband"><span>Observator</span><span class="knr">2</span></div>
<div class="kbody">
<h3><span class="emo">🔍</span> Observator</h3>
<p><b>Jouw taak:</b> zie de andere observatorkaart.</p>
<p>In ronde 4 (opstelling) geef jij als eerste een reactie: klopt de opstelling met wat jij hebt gezien?</p>
<p>In de nabespreking noem je één moment waarop een gesprek echt iets veranderde. Wat zei of deed iemand precies?</p>
</div>
</article>"""


def kaarten_toezegging():
    return "".join(f"""<article class="kaart tz klein">
<div class="kband"><span>Toezegging · sponsor</span><span class="knr">{l}</span></div>
<div class="kbody"><h3><span class="emo">✉️</span> {t}</h3><p>{x}</p></div>
<div class="tzvoet">Geef deze kaart aan de persoon of groep voor wie de toezegging is.</div>
</article>""" for l, t, x in TOEZEGGINGEN)


def kaarten_gebeurtenis():
    return "".join(f"""<article class="kaart gb">
<div class="kband"><span>Gebeurtenis · docent</span><span class="knr">{n}</span></div>
<div class="kbody"><h3><span class="emo">⚡</span> {t}</h3><p class="gbtekst">{x}</p>
<p class="gbeffect"><b>Effect:</b> {e}</p></div>
</article>""" for n, t, x, e in GEBEURTENISSEN)


def naambord(naam, functie, lvl, soort):
    helft = f'<div class="nhelft"><b>{naam}</b><span>{functie}</span></div>'
    return (f'<article class="kaart naambord lvl{lvl}" aria-label="Naambordje {naam}">'
            f'{helft.replace("nhelft", "nhelft omgekeerd")}{helft}</article>')


def naambordjes():
    rollen = sorted(VERANDERTEAM + DOELGROEP, key=lambda r: (r["lvl"], r["nr"]))
    uit = [naambord(r["naam"], r["functie"], r["lvl"], "vt" if r in VERANDERTEAM else "dg") for r in rollen]
    uit += [naambord("HR-adviseur", "adviesteam", 1, "at") for _ in range(2)]
    return "".join(uit)


def kijkwijzer():
    rijen = "".join(f"<tr><td>{r}</td><td></td><td></td><td></td><td></td></tr>" for r in
                    [""] * 13)
    return f"""<div class="kijkwijzer">
<div class="kwkop"><h3>Kijkwijzer observator</h3><span>Naam: ______________________</span></div>
<table>
<thead><tr><th style="width:9%">Ronde</th><th style="width:17%">Wie → wie</th><th>Wat deed/zei het veranderteam?</th><th style="width:20%">Reactie / houding</th><th style="width:15%">Factor?</th></tr></thead>
<tbody>{rijen}</tbody>
</table>
<p class="kwvoet"><b>Factor:</b> nut · gebruiksgemak · sociale invloed · faciliterende condities · macht en belangen (Davis, Venkatesh, Markus).
<b>Let op:</b> wie spreekt, wie blijft stil? Zenden, vragen, luisteren, onderhandelen, erkennen? Wanneer verandert iemand van houding, en wat ging eraan vooraf?</p>
</div>"""


def setcss():
    regels = []
    for s in range(1, 5):
        sel = ",".join(f'body[data-set="{s}"] .lvl{l}' for l in range(s + 1, 6))
        regels.append(sel + "{display:none!important}")
    return "\n".join(regels)


CSS = r"""
.setkeuze{display:flex;flex-wrap:wrap;gap:10px;align-items:center}
.setinfo{font:700 14px/1.4 var(--fm)}
.legenda{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14.5px}
.legenda span{display:inline-flex;align-items:center;gap:8px}
.legenda i{width:22px;height:14px;border:2px solid var(--ink);display:inline-block}
.vel{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:18px}
.kaart{background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);display:flex;flex-direction:column;font-size:14px;line-height:1.4}
.kband{display:flex;justify-content:space-between;align-items:center;padding:6px 10px;border-bottom:2px solid var(--ink);
  font:700 11px/1 var(--fm);letter-spacing:.12em;text-transform:uppercase}
.knr{font-size:13px;background:var(--ink);color:var(--paper);padding:4px 7px;letter-spacing:.04em}
.kaart.vt .kband{background:var(--vt)} .kaart.dg .kband{background:var(--dg)}
.kaart.at .kband{background:var(--at)} .kaart.ob .kband{background:var(--ob)}
.kaart.tz .kband{background:var(--han);color:var(--paper)} .kaart.tz .knr{background:var(--paper);color:var(--han)}
.kaart.gb .kband{background:var(--ink);color:var(--paper)} .kaart.gb .knr{background:var(--han)}
.kbody{padding:10px 12px 12px;display:grid;gap:7px;align-content:start;flex:1}
.kbody h3{font-size:17px;margin:0}
.kbody p{max-width:none}
.kdesc{font-style:italic}
.khouding{background:var(--wash);padding:6px 8px;border-left:4px solid var(--ink)}
.kfactoren{gap:5px}
.kstreep{gap:4px;padding-left:14px!important;list-style:"– "!important}
.kstreep li::before{display:none}
.kkleur{display:flex;gap:6px;align-items:end;padding:8px 12px 10px;border-top:2px dashed var(--ink);font-size:12px}
.kkleur b{margin-right:4px;font:700 11px/1 var(--fm);letter-spacing:.08em;text-transform:uppercase}
.kkleur span{flex:1;border-bottom:2px solid var(--ink);padding-bottom:12px;font:600 11px/1 var(--fm);color:var(--grey)}
.kaart.tz .kbody h3{font-size:16px}
.tzvoet{padding:6px 12px 8px;border-top:2px dashed var(--ink);font-size:12px;font-weight:600}
.gbtekst{font-size:16px;font-weight:600}
.gbeffect{background:var(--wash);padding:8px}
.naambord{min-height:250px}
.nhelft{flex:1;display:grid;place-content:center;text-align:center;gap:4px;padding:14px}
.nhelft b{font-size:30px;line-height:1;letter-spacing:-.02em}
.nhelft span{font:700 13px/1.2 var(--fm);letter-spacing:.08em;text-transform:uppercase;color:var(--grey)}
.nhelft.omgekeerd{transform:rotate(180deg);border-bottom:2px dashed var(--ink)}
.kijkwijzer{background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);padding:16px;display:grid;gap:12px;overflow-x:auto}
.kwkop{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap}
.kijkwijzer td{height:44px}
.kwvoet{font-size:13px;max-width:none}

@page{size:A4;margin:8mm}
@media print{
  .topbar,.foot,.kop,.uitleg,.groepkop{display:none!important}
  .wrap{padding:0}
  .wrap>section{margin:0}
  section>*+*{margin-top:0}
  .groep{break-before:page}
  .groep:first-of-type{break-before:auto}
  .vel{display:grid;grid-template-columns:97mm 97mm;grid-auto-rows:136mm;gap:0;justify-content:center}
  .kaart{box-shadow:none;border:.3mm dashed #444;font-size:10.6pt;line-height:1.34;break-inside:avoid;overflow:hidden}
  .kband{border-bottom:.4mm solid #000}
  .kbody{padding:3mm 3.6mm;gap:2mm}
  .kbody h3{font-size:13pt}
  .kband{padding:2mm 3mm;font-size:8.5pt}
  .kkleur{border-top:.3mm dashed #000;padding:2mm 3.4mm 3mm}
  .vel.klein{grid-auto-rows:67mm}
  .kaart.tz .kbody h3{font-size:13pt}
  .kaart.tz p{font-size:11.5pt}
  .tzvoet{font-size:9pt;padding:1.5mm 3.4mm 2mm;border-top:.3mm dashed #000}
  .gbtekst{font-size:14pt}
  .naambord{min-height:0}
  .nhelft b{font-size:24pt}
  .nhelft{padding:4mm}
  .nhelft.omgekeerd{border-bottom:.3mm dashed #000}
  .kijkwijzer{box-shadow:none;border:0;padding:0;font-size:10pt}
  .kijkwijzer td{height:15.5mm}
  .kijkwijzer th,.kijkwijzer td{border:.3mm solid #000;padding:2mm}
}
"""


def pagina():
    vt = "".join(kaart_vt(r) for r in sorted(VERANDERTEAM, key=lambda r: r["nr"]))
    dg = "".join(kaart_dg(r) for r in DOELGROEP)
    setknoppen = "".join(
        f'<button type="button" class="knop" data-set="{s[0]}" aria-pressed="false">{s[0]} · {s[1]}</button>'
        for s in SETS)
    body = f"""
<header class="kop">
  <div class="eyebrow">Printmateriaal · docent</div>
  <h1>Spelkaarten</h1>
  <div class="meta"><span class="chip">Rolkaarten</span><span class="chip">Toezeggingen</span><span class="chip">Gebeurtenissen</span><span class="chip">Kijkwijzer</span><span class="chip">Naambordjes</span></div>
  <p class="lede">Print op stevig papier en knip uit langs de stippellijnen. Kies eerst de set die past bij je groep: de pdf bevat dan alleen de kaarten en naambordjes van die set.</p>
</header>

<section class="uitleg noprint">
  <h2>Kies de set</h2>
  <div class="setkeuze" role="group" aria-label="Set">{setknoppen}</div>
  <p class="setinfo" id="setinfo" aria-live="polite"></p>
  <div class="legenda" aria-label="Kleuren">
    <span><i style="background:var(--vt)"></i>Veranderteam</span><span><i style="background:var(--dg)"></i>Doelgroep</span>
    <span><i style="background:var(--at)"></i>Adviesteam</span><span><i style="background:var(--ob)"></i>Observator</span>
    <span><i style="background:var(--han)"></i>Toezegging</span><span><i style="background:var(--ink)"></i>Gebeurtenis</span>
  </div>
  <p class="small muted">Staat de persoon naar wie iemand luistert niet in het spel, dan vervalt die regel. Vier kaarten per A4; toezeggingen acht per A4; naambordjes vouwen in het midden.</p>
  <p class="small muted">Het nummer rechtsboven op een rolkaart is het rolnummer uit de docenteninstructie. Een rol houdt dat nummer in elke set. Daarom loopt de reeks per groep niet door: bij het veranderteam volgen 24 en 28 op 7. In een kleinere set zijn de gaten groter, omdat niet elke rol meedoet.</p>
  <p><a class="knop zwart" id="pdfset2" href="pdf/Spelkaarten_SoundWave_set-Alles.pdf" download>Download pdf van deze set</a></p>
</section>

<section class="groep"><h2 class="groepkop">Veranderteam</h2><div class="vel">{vt}</div></section>
<section class="groep"><h2 class="groepkop">Doelgroep</h2><div class="vel">{dg}</div></section>
<section class="groep"><h2 class="groepkop">Adviesteam en observatoren</h2><div class="vel">{kaarten_advies()}</div></section>
<section class="groep"><h2 class="groepkop">Toezeggingskaarten (voor de sponsor)</h2>
  <p class="groepkop">De sponsor doet in ronde 2 en 3 maximaal drie toezeggingen. Ze geeft een gebruikte kaart aan de persoon of groep voor wie de toezegging is.</p>
  <div class="vel klein">{kaarten_toezegging()}</div></section>
<section class="groep"><h2 class="groepkop">Gebeurteniskaarten (voor de docent)</h2><div class="vel">{kaarten_gebeurtenis()}</div></section>
<section class="groep"><h2 class="groepkop">Kijkwijzer observator</h2>{kijkwijzer()}</section>
<section class="groep"><h2 class="groepkop">Naambordjes</h2>
  <p class="groepkop">Alleen naam en functie, zonder rol of houding. Vouw in het midden; de bovenste helft staat op zijn kop.</p>
  <div class="vel">{naambordjes()}</div></section>
"""
    spelers = {s[0]: s[1] for s in SETS}
    script = """
const NIV={S:1,M:2,L:3,XL:4,Alles:5}, SPELERS=%s;
const knoppen=[...document.querySelectorAll('.setkeuze .knop')];
function zet(naam){
  document.body.dataset.set=NIV[naam];
  knoppen.forEach(k=>k.setAttribute('aria-pressed',k.dataset.set===naam));
  const pdf='pdf/Spelkaarten_SoundWave_set-'+naam+'.pdf';
  document.getElementById('pdfset').href=pdf; document.getElementById('pdfset2').href=pdf;
  document.getElementById('setinfo').textContent='Set '+naam+': '+SPELERS[naam]+' rolkaarten en naambordjes, plus 2 adviseurs en 2 observatorkaarten.';
  document.title='Spelkaarten SoundWave · set '+naam;
}
knoppen.forEach(k=>k.addEventListener('click',()=>{zet(k.dataset.set);history.replaceState(null,'','?set='+k.dataset.set)}));
const p=new URLSearchParams(location.search).get('set');
zet(NIV[p]?p:'Alles');
""" % spelers
    return page(title="Spelkaarten SoundWave", current="kaarten.html", body=body, css=CSS + setcss(),
                script=script, knoppen=pdfknop("pdf/Spelkaarten_SoundWave_set-Alles.pdf", attrs='id="pdfset"'))
