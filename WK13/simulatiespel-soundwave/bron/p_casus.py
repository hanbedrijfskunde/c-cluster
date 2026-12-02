"""De casus SoundWave BV als kort verhaal in HBS-stijl, bovenaan de spelinstructie en de docentinstructie.

Het verhaal eindigt waar het spel begint: de acht minuten van het veranderteam zijn de voorbereiding.
Het noemt alleen mensen die in elke set meedoen, en verklapt niets van de rolkaarten: geen houding,
geen veranderrol per persoon, geen 'wat jij weet' en geen gebeurtenis (ADR-WK13-BEC-TUT2, B22).
"""
from data import VERANDERTEAM, DOELGROEP

GENOEMD = {"Eva", "Sophie", "Theo", "Joyce", "Kim", "Henk", "Marco", "Brigitte", "Peter", "Kees"}
assert GENOEMD <= {r["naam"] for r in VERANDERTEAM + DOELGROEP if r["lvl"] == 1}, \
    "de casus noemt iemand die niet in set S (en dus niet in elke set) meedoet"

CSS = r"""
.verhaal{background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);padding:clamp(18px,4vw,36px);display:grid;gap:16px}
.verhaal p{font:18px/1.62 Charter,"Bitstream Charter","Iowan Old Style",Georgia,serif;max-width:62ch;hyphens:auto}
.verhaal p.fictie{font:700 11.5px/1.3 var(--fm);letter-spacing:.08em;text-transform:uppercase;color:var(--grey);max-width:none}
.verhaal p.open::first-letter{float:left;font:800 64px/.82 var(--f);color:var(--han);margin:6px 10px 0 0}
.verhaal p.vraag{font-weight:700;font-size:21px;line-height:1.4}
.bijlage{background:var(--wash);border:2px solid var(--ink);padding:14px;display:grid;gap:12px;margin:4px 0}
.bijlage .blabel{font:700 12px/1.3 var(--fm);letter-spacing:.08em;text-transform:uppercase;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.bijlage .blabel span{background:var(--ink);color:var(--paper);padding:4px 8px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.stat{background:var(--paper);border:var(--bw) solid var(--ink);padding:14px 16px;display:grid;gap:6px;align-content:start}
.stat .getal{font:800 40px/1 var(--f);letter-spacing:-.03em;color:var(--han)}
.stat .bar{height:14px;background:var(--han);border:2px solid var(--ink)}
.stat .bar.ref{background:var(--panel2)}
.stat .barlbl{font:700 11px/1 var(--fm);letter-spacing:.06em;text-transform:uppercase;color:var(--grey)}
.verandering{display:grid;grid-template-columns:repeat(5,1fr);border:var(--bw) solid var(--ink);background:var(--paper)}
.verandering>div{padding:14px;border-right:2px solid var(--ink);display:grid;gap:6px;align-content:start}
.verandering>div:last-child{border-right:0}
.nw{white-space:nowrap}
@media screen and (max-width:760px){
  .stats{grid-template-columns:1fr 1fr}
  .verandering{grid-template-columns:1fr}
  .verandering>div{border-right:0;border-bottom:2px solid var(--ink)}
  .verandering>div:last-child{border-bottom:0}
}
.verandering .n{justify-self:start;font:700 11px/1 var(--fm);letter-spacing:.12em;background:var(--han);color:var(--paper);padding:4px 7px}
.overname{background:var(--ink);color:var(--paper);border-left:14px solid var(--han);box-shadow:var(--sh);padding:16px 20px;display:grid;gap:8px}
.overname strong{font:800 24px/1.05 var(--f);letter-spacing:-.02em;text-transform:uppercase}
@media print{
  .verhaal,.overname{box-shadow:none!important}
  .verhaal{padding:6mm;display:block}
  .verhaal>*+*{margin-top:3.5mm}
  .verhaal p{font-size:11.5pt}
  .verandering>div{padding:2.5mm;font-size:10pt;line-height:1.35}
  .verhaal p.vraag{font-size:13pt}
  .verhaal p.open::first-letter{font-size:40pt}
  .bijlage,.verandering,.stats,.overname{break-inside:avoid}
  .stats{grid-template-columns:repeat(4,1fr)}
  .stat .getal{font-size:30px}
}
"""


def casus(noot=""):
    """noot: extra regel onder de kop, voor de docentinstructie."""
    return f"""
<section class="casus">
  <h2>Casus: SoundWave BV</h2>
  {noot}
  <article class="verhaal">
    <p class="fictie">SoundWave BV en de mensen in deze casus zijn verzonnen.</p>
    <p class="open">Eva, algemeen directeur van SoundWave BV, keek vanuit haar kantoor neer op de productiehal. Beneden werkte de ochtendploeg op volle snelheid. Over een kwartier zou ze in de kantine voor de mensen van de vloer staan. Ze had zichzelf twee minuten gegeven om te vertellen wat er ging veranderen. Daarna was het woord aan hen.</p>
    <p>SoundWave maakte oortjes en koptelefoons voor de industrie, de lucht- en ruimtevaart en defensie. Monteurs op booreilanden, piloten, grondpersoneel naast draaiende straalmotoren en militairen droegen ze. Ze hielden lawaai buiten, doorstonden hitte, kou en trillingen, en gaven gesprekken versleuteld door, zodat niemand kon meeluisteren. Een fout kon daar levens kosten. Klanten eisten daarom dat SoundWave van elk exemplaar kon aantonen wie het had gemaakt en getest. Het bedrijf groeide snel en had inmiddels ongeveer 140 mensen in dienst, in twee ploegen. Die groei had een keerzijde: meer fouten, te late leveringen en weinig overzicht (<span class="nw">bijlage 1</span>).</p>
    <div class="bijlage" role="group" aria-label="Bijlage 1: de keerzijde van de groei">
      <p class="blabel"><span>Bijlage 1</span>De keerzijde van de groei</p>
      <div class="stats">
        <div class="stat"><span class="getal">4,5%</span><span>van de producten komt retour door kwaliteitsfouten</span>
          <span class="barlbl">SoundWave</span><div class="bar" style="width:100%"></div>
          <span class="barlbl">gemiddeld in de branche: 1,5%</span><div class="bar ref" style="width:33%"></div></div>
        <div class="stat"><span class="getal">1 op 5</span><span>orders wordt te laat geleverd</span></div>
        <div class="stat"><span class="getal">?</span><span>er is weinig overzicht in de productie</span></div>
        <div class="stat"><span class="getal">≠</span><span>ieder team werkt op zijn eigen manier</span></div>
      </div>
    </div>
    <p>Het managementteam had daarom gekozen voor een digitaal productiesysteem van € 300.000. Over drie maanden zou het in gebruik gaan. Het systeem pakte de problemen uit <span class="nw">bijlage 1</span> aan. Het veranderde ook het werk van bijna iedereen in de hal (<span class="nw">bijlage 2</span>).</p>
    <div class="bijlage" role="group" aria-label="Bijlage 2: wat het systeem verandert">
      <p class="blabel"><span>Bijlage 2</span>Wat het systeem verandert</p>
      <div class="verandering">
        <div><span class="n">1</span>Aan de lijn werk je met een tablet.</div>
        <div><span class="n">2</span>Elke handeling wordt direct geregistreerd.</div>
        <div><span class="n">3</span>De kwaliteitscontrole gaat automatisch.</div>
        <div><span class="n">4</span>De prestaties per medewerker zijn zichtbaar op een scherm in de hal.</div>
        <div><span class="n">5</span>Het systeem wijst iedereen per dienst een vaste werkplek en taak toe. Je doet dan bijvoorbeeld de hele dienst hetzelfde onderdeel. Onderling ruilen of rouleren kan niet meer.</div>
      </div>
    </div>
    <p>Eva stond er niet alleen voor. In het veranderteam zaten onder anderen Sophie, HR-directeur en net als Eva lid van het managementteam, en Theo, senior operator. Twee HR-adviseurs keken mee en zouden Eva adviseren.</p>
    <p>De verandering raakte vooral de mensen op de vloer. Operators als Joyce, Kim, Henk, Marco en Brigitte zouden met een tablet aan de lijn werken. Hun prestaties kwamen straks op het scherm in de hal. Shiftleaders als Peter en Kees bepaalden tot nu toe zelf wie in hun team wat deed. Straks zou het systeem dat doen. Ook de kwaliteitscontrole, de planning, het onderhoud en het magazijn kregen met het systeem te maken.</p>
    <p>Sinds het nieuws rondging, praatten de mensen in de kantine over weinig anders. Sommigen zagen kansen: minder fouten, meer overzicht, eindelijk duidelijkheid. Anderen maakten zich zorgen over controle („ik word gemeten”) en over de werkdruk. Ze vreesden ook dat hun werk minder afwisselend werd, en dat ze er minder over te zeggen hadden. Eva wist niet precies wie er hoe over dacht.</p>
    <p>Iemand klopte op de deur. Het veranderteam kwam binnen voor een laatste overleg. Het team had acht minuten. Daarna zou Eva de trap af lopen, de kantine in. Ze wilde dat minstens zeven op de tien mensen van de vloer achter het plan gingen staan. Eva keek het team rond.</p>
    <p class="vraag">Bij wie moesten ze beginnen, en wat konden ze beter niet zeggen?</p>
  </article>
  <div class="overname">
    <strong>Hier neem jij het over</strong>
    <p>Je krijgt een kaart met je rol: in het veranderteam, in de doelgroep, als HR-adviseur of als observator. De acht minuten van Eva's team zijn de voorbereiding van het spel.</p>
  </div>
</section>
"""
