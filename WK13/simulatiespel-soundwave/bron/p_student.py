"""Pagina Spelinstructie studenten (bron: 'Simulatiespel veranderrollen - studenten')."""
from data import SPELVERLOOP
from shell import page, pdfknop
from p_kaarten import dot, kleuren
import p_casus

BRON = """<footer class="bron"><span><b>Bron:</b> Simulatiespel veranderrollen – studenten (Brightspace, Praktijkopdracht 5, 2026 P1N). De casus is herschreven als verhaal, met een ander bedrijfsprofiel.</span></footer>"""


def tijdbalk(fasen, accent=(), meet=()):
    delen = []
    for i, (naam, m, _) in enumerate(fasen):
        cls = "hl" if i in accent else ("meet" if i in meet else "")
        delen.append(f'<div class="{cls}" style="--m:{m}"><b>{naam}</b><span class="min">{m} min</span></div>')
    return f'<div class="tl" role="img" aria-label="Tijdbalk: ' + ", ".join(
        f"{n} {m} minuten" for n, m, _ in fasen) + f'">{"".join(delen)}</div>'


OPSTELLING_SVG = """<svg viewBox="0 0 640 410" role="img" aria-labelledby="svg4t svg4d" style="width:100%;height:auto;display:block">
<title id="svg4t">Opstelling in ronde 4</title>
<desc id="svg4d">Het lokaal van bovenaf. Van links naar rechts loopt de houding van tegen via twijfel naar voor. Vooraan in het lokaal staan mensen met veel invloed, achterin mensen met weinig invloed. Pijlen tonen wie een hand op wiens schouder legt.</desc>
<defs><marker id="pijl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#000"/></marker></defs>
<rect x="70" y="44" width="190" height="300" fill="#F7D4D2"/>
<rect x="260" y="44" width="190" height="300" fill="#FCE3C4"/>
<rect x="450" y="44" width="180" height="300" fill="#CDEBD8"/>
<rect x="70" y="44" width="560" height="300" fill="none" stroke="#000" stroke-width="3"/>
<rect x="70" y="8" width="560" height="30" fill="#000"/>
<text x="350" y="28" fill="#fff" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-weight="700" font-size="13" letter-spacing="1.5">VOORKANT LOKAAL · VEEL INVLOED</text>
<text x="350" y="364" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-weight="700" font-size="13" letter-spacing="1.5" fill="#454545">ACHTERKANT · WEINIG INVLOED</text>
<line x1="36" y1="336" x2="36" y2="54" stroke="#E50056" stroke-width="4" marker-end="url(#pijl)"/>
<text transform="translate(26 200) rotate(-90)" text-anchor="middle" font-family="ui-monospace,Menlo,monospace" font-weight="700" font-size="13" letter-spacing="1.5">INVLOED</text>
<line x1="80" y1="386" x2="620" y2="386" stroke="#E50056" stroke-width="4" marker-end="url(#pijl)"/>
<g font-family="Avenir Next,Avenir,Helvetica,Arial,sans-serif" font-weight="800" font-size="16" text-anchor="middle">
<text x="165" y="406">tegen</text><text x="355" y="406">twijfel</text><text x="540" y="406">voor</text></g>
<g stroke="#000" stroke-width="2.5" marker-end="url(#pijl)">
<line x1="196" y1="232" x2="166" y2="112"/><line x1="122" y1="290" x2="146" y2="116"/>
<line x1="352" y1="206" x2="508" y2="120"/><line x1="508" y1="282" x2="524" y2="124"/>
</g>
<g stroke="#000" stroke-width="3" fill="#fff">
<circle cx="160" cy="96" r="16" fill="#000"/><circle cx="200" cy="248" r="14"/><circle cx="118" cy="306" r="14"/>
<circle cx="530" cy="106" r="16" fill="#000"/><circle cx="340" cy="214" r="14"/><circle cx="506" cy="298" r="14"/>
<circle cx="380" cy="300" r="14"/>
</g>
</svg>"""


CSS = p_casus.CSS + r"""
.legrol{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:8px}
.legrol>div{background:var(--paper);border:2px solid var(--ink);padding:10px 8px;text-align:center;font-weight:700;display:grid;gap:4px}
.legrol .emo{font-size:26px}
.ladder{display:flex;align-items:stretch;gap:0;border:var(--bw) solid var(--ink);box-shadow:var(--sh);background:var(--paper)}
.ladder>div{flex:1;padding:14px;display:grid;gap:4px;justify-items:center;text-align:center}
.ladder>.pijl{flex:none;display:grid;place-content:center;padding:0 6px;font:800 22px/1 var(--fm);color:var(--han)}
.ladder .dot{width:30px;height:30px;border-width:3px}
.regels{counter-reset:r;display:grid;gap:10px;list-style:none;padding:0}
.regels>li{counter-increment:r;position:relative;padding:12px 14px 12px 56px;background:var(--paper);border:2px solid var(--ink);max-width:none}
.regels>li::before{content:counter(r);position:absolute;left:0;top:0;bottom:0;width:42px;display:grid;place-content:center;background:var(--ink);color:var(--paper);font:800 16px/1 var(--fm)}
figure{margin:0;background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);padding:16px;display:grid;gap:10px}
figcaption{font-size:14px;color:var(--grey)}
@media print{.ladder,.legrol{break-inside:avoid}.regels>li{padding:8px 10px 8px 46px}}
"""


def pagina():
    verloop_rijen = "".join(
        f'<tr{" class=accent" if "meting" in f else ""}><th scope="row">{f}</th><td class="t">{m} min</td><td>{kleuren(w)}</td></tr>'
        for f, m, w in SPELVERLOOP)
    body = f"""
<header class="kop">
  <div class="eyebrow">Spelinstructie · studenten</div>
  <h1>Simulatiespel veranderrollen</h1>
  <div class="meta"><span class="chip">Casus: SoundWave BV</span><span class="chip">55 minuten</span><span class="chip">Week 13 · projectdag 2</span></div>
  <p class="lede">In je implementatieplan moet je mensen meekrijgen. In dit spel ervaar je hoe verschillende mensen op een verandering reageren, en wat er gebeurt als je je communicatie wel of niet op hen afstemt.</p>
</header>
{p_casus.casus()}
<section>
  <h2>Waarom dit spel?</h2>
  <p>Na afloop kun je:</p>
  <ul>
    <li>veranderrollen en houdingen herkennen aan gedrag;</li>
    <li>uitleggen wat verschillende mensen nodig hebben om mee te gaan in een verandering;</li>
    <li>je communicatie afstemmen op die behoefte, en passende interventies kiezen om weerstand te verlagen;</li>
    <li>dit vertalen naar de betrokkenen bij je eigen opdrachtgever.</li>
  </ul>
</section>

<section>
  <h2>Wie doet wat?</h2>
  <div class="grid2">
    <div class="box vt"><h3>Veranderteam</h3><p>Sponsor, champion, regisseur, trekker en change agents.</p><p><b>Doel:</b> samen minimaal 70% draagvlak creëren binnen de doelgroep.</p></div>
    <div class="box dg"><h3>Doelgroep</h3><p>Medewerkers met een eigen houding: medestander, twijfelaar of tegenstander.</p><p><b>Doel:</b> realistisch reageren op hoe je benaderd wordt.</p></div>
    <div class="box at"><h3>Adviesteam</h3><p>Twee HR-adviseurs.</p><p><b>Doel:</b> het veranderteam adviseren over interventies om weerstand te verlagen.</p></div>
    <div class="box ob"><h3>Observatoren</h3><p>Eén tot vier studenten.</p><p><b>Doel:</b> waarnemen en de nabespreking voeden.</p></div>
  </div>
  <h3>Veranderrollen (legenda)</h3>
  <div class="grid2">
    <div class="box vt"><b>Rol in de verandering (veranderteam)</b>
      <div class="legrol"><div><span class="emo">🎯</span>Sponsor</div><div><span class="emo">🌟</span>Champion</div><div><span class="emo">🧭</span>Regisseur</div><div><span class="emo">🚀</span>Trekker</div><div><span class="emo">🔧</span>Change agent</div></div></div>
    <div class="box dg"><b>Houding (doelgroep)</b>
      <div class="legrol"><div><span class="emo">🤝</span>Medestander</div><div><span class="emo">❓</span>Twijfelaar</div><div><span class="emo">⛔</span>Tegenstander</div></div></div>
  </div>
</section>

<section>
  <h2>Spelregels</h2>
  <div class="ladder" role="img" aria-label="Houdingen van rood via oranje naar groen; per stap omhoog of omlaag">
    <div>{dot("rood")}<b>Tegen</b><span class="small">rode kaart</span></div><div class="pijl" aria-hidden="true">⇄</div>
    <div>{dot("oranje")}<b>Twijfel</b><span class="small">oranje kaart</span></div><div class="pijl" aria-hidden="true">⇄</div>
    <div>{dot("groen")}<b>Voor</b><span class="small">groene kaart</span></div>
  </div>
  <ol class="regels">
    <li><b>Je kaart is geheim.</b> Laat je kaart niet zien en zeg niet letterlijk welke rol of houding je hebt. Laat het zien in je gedrag.</li>
    <li><b>Blijf in je rol</b>, ook als het spannend wordt. Verzin geen feiten die strijdig zijn met de casus.</li>
    <li><b>Houding veranderen (doelgroep).</b> Je houding gaat één stap omhoog ({dot("rood")} → {dot("oranje")} → {dot("groen")}) als iemand jouw punt „Wat jou over de streep trekt” echt raakt: concreet, geloofwaardig en in gesprek met jou. Een algemene belofte telt niet. Je houding gaat één stap omlaag bij je afknapper.</li>
    <li>Per ronde ga je door gesprekken hooguit één stap omhoog. Zie je dat de persoon naar wie jij luistert van houding verandert, dan mag je één stap meebewegen.</li>
    <li><b>Plafond.</b> Je houding komt nooit hoger dan het maximum op je kaart.</li>
    <li><b>Toezeggingen.</b> Alleen de sponsor kan toezeggingen doen, met de toezeggingskaarten. Ze mag er maximaal drie gebruiken.</li>
    <li><b>Metingen.</b> Bij een meting steekt de doelgroep tegelijk een gekleurde kaart op ({dot("rood")}{dot("oranje")}{dot("groen")}). Alleen de doelgroep telt mee voor het draagvlak.</li>
  </ol>
</section>

<section>
  <h2>Spelverloop</h2>
  {tijdbalk(SPELVERLOOP, meet=(2, 6))}
  <div class="tablewrap" tabindex="0" role="region" aria-label="Spelverloop per fase">
    <table><thead><tr><th>Fase</th><th>Tijd</th><th>Wat gebeurt er?</th></tr></thead><tbody>{verloop_rijen}</tbody></table>
  </div>
</section>

<section>
  <h2>Ronde 4: opstelling</h2>
  <p>Na de eindmeting stelt iedereen zich op in het lokaal, op twee assen:</p>
  <ul>
    <li>van links naar rechts: <b>houding</b> (tegen → twijfel → voor);</li>
    <li>van achter naar voren: <b>invloed</b> (weinig invloed achterin, veel invloed vooraan).</li>
  </ul>
  <figure>{OPSTELLING_SVG}
    <figcaption>Voorbeeld. Elke pijl is een hand op een schouder: van de persoon die beïnvloed is naar de persoon die het meest invloed had.</figcaption></figure>
  <p>Leg daarna je hand op de schouder van de persoon die jou het meest heeft beïnvloed. Zo wordt het netwerk zichtbaar. Wie staat waar, en waarom? De observatoren geven als eerste hun reactie.</p>
</section>

<section class="noprint">
  <div class="callout"><strong>Na het spel</strong><p>Met je projectgroep vertaal je de lessen naar je eigen implementatieplan. Gebruik het <a href="werkblad.html">werkblad</a>: invullen op het scherm of op papier.</p></div>
</section>
{BRON}
"""
    return page(title="Spelinstructie simulatiespel veranderrollen · SoundWave", current="student.html", body=body,
                css=CSS, knoppen=pdfknop("pdf/Spelinstructie_SoundWave_studenten.pdf"))
