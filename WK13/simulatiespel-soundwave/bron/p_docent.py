"""Pagina Docentinstructie (bron: 'Simulatiespel veranderrollen - docenteninstructie')."""
import json
from data import LESPLAN, SETS, DOELGROEP, TOEZEGGINGEN, TOEZEGGING_REGEL, TOEZEGGING_PAST
from shell import page, pdfknop
from p_kaarten import dot
from p_student import tijdbalk
import p_casus

NOOT = ('<p class="small muted">Deze casus staat ook bovenaan de spelinstructie. Laat studenten hem lezen voordat je '
        'de rolkaarten uitdeelt. De casus noemt bewust geen houdingen en geen veranderrol per persoon: die ontdekken '
        'studenten in het spel.</p>')

SETNAAM = {i + 1: n for i, (n, *_) in enumerate(SETS)}
LVL = {r["naam"]: r["lvl"] for r in DOELGROEP}
assert set(TOEZEGGING_PAST) == {l for l, *_ in TOEZEGGINGEN}, "elke toezegging hoort in TOEZEGGING_PAST"
assert all(n in LVL for ns in TOEZEGGING_PAST.values() for n in ns), "TOEZEGGING_PAST noemt iemand buiten de doelgroep"


def _wie(namen):
    return ", ".join(f'{n} <span class="set">{SETNAAM[LVL[n]]}</span>' for n in namen)


def toezegging_rijen():
    return "".join(f'<tr><th scope="row">{l} · {t}</th><td>{_wie(TOEZEGGING_PAST[l])}</td></tr>'
                   for l, t, _ in TOEZEGGINGEN)


def toezegging_noot():
    """Welke kaarten in set S niemand raken, en bij wie geen toezegging past."""
    lijst = lambda xs: xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " en " + xs[-1]
    leeg = []
    for lvl, naam in SETNAAM.items():
        xs = [l for l, ns in TOEZEGGING_PAST.items() if min(LVL[n] for n in ns) > lvl]
        if xs:
            leeg.append(f"in set {naam} {'raakt' if len(xs) == 1 else 'raken'} {lijst(xs)} niemand")
    geraakt = {n for ns in TOEZEGGING_PAST.values() for n in ns}
    zonder = [r["naam"] for r in sorted(DOELGROEP, key=lambda r: (r["lvl"], r["nr"])) if r["naam"] not in geraakt]
    zin = "; ".join(leeg)
    return (f"{zin[0].upper() + zin[1:]}. Bij {lijst(zonder)} past geen toezegging: "
            "die moeten het hebben van gesprekken.")


CSS = p_casus.CSS + r"""
.set{font:700 10.5px/1 var(--fm);letter-spacing:.06em;border:1.5px solid var(--ink);padding:2px 4px;vertical-align:1px}
.reken{display:grid;gap:12px;background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);padding:16px 18px}
.reken label{font:700 13px/1.2 var(--fm);letter-spacing:.08em;text-transform:uppercase}
.reken input{font:800 28px/1 var(--f);width:5ch;padding:6px 8px;border:var(--bw) solid var(--ink);text-align:center}
.reken input:focus-visible{outline:3px solid var(--han);outline-offset:2px}
.uitkomst{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px}
.uitkomst>div{border:2px solid var(--ink);padding:10px;display:grid;gap:2px}
.uitkomst b{font:800 26px/1 var(--f);color:var(--han)}
.uitkomst span{font:700 11px/1.2 var(--fm);letter-spacing:.08em;text-transform:uppercase}
.keuze{display:grid;grid-template-columns:repeat(3,1fr);border:var(--bw) solid var(--ink);box-shadow:var(--sh);background:var(--paper)}
.keuze>div{padding:14px;border-right:2px solid var(--ink);display:grid;gap:6px;align-content:start}
.keuze>div:last-child{border-right:0}
.keuze .als{font:700 12px/1.3 var(--fm);letter-spacing:.06em;text-transform:uppercase}
.keuze .dan{font-size:18px;font-weight:800}
.stappen{display:grid;gap:10px}
.stap{display:grid;grid-template-columns:70px 1fr;background:var(--paper);border:2px solid var(--ink)}
.stap .m{background:var(--ink);color:var(--paper);display:grid;place-content:center;font:800 15px/1 var(--fm)}
.stap>div:last-child{padding:12px 14px;display:grid;gap:4px}
@media (max-width:640px){.keuze{grid-template-columns:1fr}.keuze>div{border-right:0;border-bottom:2px solid var(--ink)}}
@media print{.reken{display:none}.stap{break-inside:avoid}section.tijdens{display:block}}
"""


def pagina():
    lesplan = [(o, m, w) for o, m, w in LESPLAN]
    lesplan_rijen = "".join(
        f'<tr{" class=accent" if m == 55 else ""}><th scope="row">{o}</th><td class="t">{m} min</td><td>{w}</td></tr>'
        for o, m, w in lesplan)
    bezetting = "".join(
        f'<tr><th scope="row">{n}</th><td>{vt}</td><td>{dg}</td><td class="t">{k}</td>'
        f'<td><a href="kaarten.html?set={n}">kaarten</a> · <a href="pdf/Spelkaarten_SoundWave_set-{n}.pdf" download>pdf</a></td></tr>'
        for n, k, vt, dg in SETS)
    body = f"""
<header class="kop">
  <div class="eyebrow">Docentinstructie · simulatiespel</div>
  <h1>Simulatiespel veranderrollen</h1>
  <div class="meta"><span class="chip">Casus: SoundWave BV</span><span class="chip">Week 13 · projectdag 2 · blok 1</span><span class="chip">150 min, excl. pauze</span><span class="chip">10–30 spelers</span></div>
  <p class="lede">Studenten krijgen de <a href="student.html">spelinstructie</a> met de casus, de spelregels en het werkblad. Deze instructie is voor de docent; alle printmaterialen staan bij <a href="kaarten.html">spelkaarten</a>: rolkaarten, kaarten voor het adviesteam en de observatoren, de kijkwijzer, de toezeggingskaarten, de gebeurteniskaarten en de naambordjes.</p>
</header>
{p_casus.casus(NOOT)}
<section>
  <h2>Plek in het lesplan</h2>
  <p>Dit spel past in blok 1 van projectdag 2 in week 13 (150 minuten, exclusief pauze).</p>
  {tijdbalk(lesplan, accent=(1,))}
  <div class="tablewrap" tabindex="0" role="region" aria-label="Lesplan blok 1">
    <table><thead><tr><th>Lesplan</th><th>Tijd</th><th>Wat</th></tr></thead><tbody>{lesplan_rijen}</tbody></table>
  </div>
</section>

<section>
  <h2>Voorbereiding en materialen</h2>
  <ul class="check">
    <li>Studentendocument klaarzetten of printen: <a href="student.html">spelinstructie</a> (casus en spelregels) en <a href="werkblad.html">werkblad</a>.</li>
    <li>Rolkaarten, toezeggingskaarten en gebeurteniskaarten printen en knippen: <a href="kaarten.html">spelkaarten</a>. Kies de bezetting met de tabel hieronder.</li>
    <li>Per deelnemer uit de doelgroep een rode, oranje en groene kaart (of gekleurde post-its).</li>
    <li>Naambordjes met alleen naam en functie, zonder rol of houding (zitten in de pdf van de spelkaarten).</li>
    <li>Bord of flipover om de metingen bij te houden, en een lokaal met ruimte om te bewegen. Op het scherm kan ook: het <a href="bord.html">bord</a> met timer en metingen.</li>
    <li>Voor de transfer: per projectgroep het werkblad „Van simulatie naar je eigen implementatieplan” (<a href="werkblad.html">werkblad</a>) en de <a href="pdf/Poster_houding-invloed_A3.pdf" download>A3-poster houding × invloed</a> voor stap 2.</li>
  </ul>
</section>

<section>
  <h2>Bezetting per groepsgrootte</h2>
  <p>Houd ongeveer één derde in het veranderteam en twee derde in de doelgroep. Zet altijd twee studenten in het adviesteam, en de overige studenten als observator.</p>
  <div class="reken">
    <label for="aantal">Aantal studenten in de klas</label>
    <div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap"><input id="aantal" type="number" inputmode="numeric" min="1" max="60" value="30"><span id="advies" class="small" aria-live="polite"></span></div>
    <div class="uitkomst" id="uitkomst"></div>
  </div>
  <div class="tablewrap" tabindex="0" role="region" aria-label="Sets per groepsgrootte">
    <table><thead><tr><th>Set</th><th>Veranderteam</th><th>Doelgroep</th><th>Spelers</th><th>Printen</th></tr></thead><tbody>{bezetting}</tbody></table>
  </div>
  <p class="small">Voorbeeld: een klas van 30 speelt set XL (26 spelers), met 2 adviseurs en 2 observatoren. Een klas van 20 speelt set M, met 2 adviseurs en 3 observatoren.</p>
  <h3>Rolverdeling</h3>
  <ul>
    <li>Geef de sponsor aan een student die durft te presenteren, en die je wilt uitdagen om te luisteren.</li>
    <li>Geef de tegenstanders met invloed (Henk, Kees) aan studenten die een standpunt kunnen vasthouden.</li>
    <li>Mix de projectgroepen, zodat studenten niet tegenover hun eigen groepsgenoten staan.</li>
  </ul>
  <p class="small muted">Staat de persoon naar wie iemand luistert niet in het spel, dan vervalt die regel op de rolkaart.</p>
</section>

<section class="tijdens">
  <h2>Tijdens het spel</h2>
  <div class="tablewrap" tabindex="0" role="region" aria-label="Waar let je op per fase">
    <table><thead><tr><th>Fase</th><th>Waar let je op?</th><th>Eventueel ingrijpen</th></tr></thead><tbody>
      <tr><th scope="row">Ronde 1</th><td>Wie spreekt, wie blijft stil? Zendt de sponsor alleen, of stelt ze ook vragen?</td><td>Niet ingrijpen.</td></tr>
      <tr class="accent"><th scope="row">Tussenmeting</th><td>Noteer de verdeling op het bord. Laat het veranderteam even zien hoe het ervoor staat.</td><td>–</td></tr>
      <tr><th scope="row">Ronde 2</th><td>Wie zoekt wie op? Worden de informele leiders (Joyce, Henk, Theo, Kees) herkend? Gebruikt de sponsor de adviezen?</td><td>Fluister het adviesteam eventueel een tip in, niet het veranderteam.</td></tr>
      <tr><th scope="row">Gebeurtenis</th><td>Kies op basis van de tussenmeting (zie hieronder).</td><td>Lees de kaart hardop voor.</td></tr>
      <tr><th scope="row">Ronde 3</th><td>Verandert de strategie van de sponsor? Blijft er zichtbare weerstand?</td><td>Niet ingrijpen.</td></tr>
      <tr class="accent"><th scope="row">Eindmeting</th><td>Noteer de uitslag naast de tussenmeting.</td><td>–</td></tr>
    </tbody></table>
  </div>
  <h3>Toezeggingen</h3>
  <p>{TOEZEGGING_REGEL}</p>
  <p>Net als bij een gesprek beoordeelt de doelgroep zelf of een toezegging raakt wat hen over de streep trekt. Noteer welke toezeggingen de sponsor doet en aan wie: ze komen terug in de nabespreking, bij „Werk en weerstand”.</p>
  <p>Elke toezegging past bij wat bepaalde mensen over de streep trekt. Gebruik de tabel om het spel te volgen; in het spel beslist de doelgroep zelf. De letter achter een naam is de kleinste set waarin die persoon meedoet.</p>
  <div class="tablewrap" tabindex="0" role="region" aria-label="Bij wie past welke toezegging">
    <table><thead><tr><th>Toezegging</th><th>Trekt over de streep</th></tr></thead><tbody>{toezegging_rijen()}</tbody></table>
  </div>
  <p class="small muted">{toezegging_noot()}</p>
  <h3>Welke gebeurteniskaart?</h3>
  <div class="keuze" role="list">
    <div role="listitem"><span class="als">Tussenmeting: veel {dot("groen")}groen</span><span class="dan">Kaart 2 · gerucht</span><span class="small">„De prestatiedata worden straks gebruikt in de beoordelingsgesprekken.”</span></div>
    <div role="listitem"><span class="als">Daartussen</span><span class="dan">Kaart 3 · klant</span><span class="small">De grootste klant, een vliegtuigbouwer, dreigt 30% van de orders weg te halen.</span></div>
    <div role="listitem"><span class="als">Tussenmeting: veel {dot("rood")}rood</span><span class="dan">Kaart 1 · resultaat</span><span class="small">Een vergelijkbaar bedrijf: 35% minder fouten binnen twee maanden.</span></div>
  </div>
</section>

<section>
  <h2>Reflectie (30 min)</h2>
  <div class="stappen">
    <div class="stap"><div class="m">5</div><div><b>Verloop van het draagvlak</b><p>Laat de metingen op het bord zien. Is de 70% gehaald? Bespreek het niet als winnen of verliezen, maar vraag: wat verklaart het verloop?</p></div></div>
    <div class="stap"><div class="m">5</div><div><b>Onthulling</b><p>Iedereen noemt kort zijn rol, starthouding en eindhouding.</p></div></div>
    <div class="stap"><div class="m">12</div><div><b>Wat werkte bij wie?</b><p>Bouw samen een tabel op het bord: per houding <i>wat had je nodig – wat werkte – waarop knapte je af</i>. Vul aan met de waarnemingen van de observatoren en de adviezen van het adviesteam. Welke factor zat achter de weerstand: nut, gebruiksgemak, sociale invloed, faciliterende condities of macht en belangen (Davis, Venkatesh, Markus)? En welke interventie werkte daarbij?</p></div></div>
    <div class="stap"><div class="m">3</div><div><b>Werk en weerstand</b><p>Welke zorgen gingen over het werk zelf, zoals meer werkdruk of minder afwisseling en zeggenschap? Welke toezegging speelde daarop in?</p></div></div>
    <div class="stap"><div class="m">5</div><div><b>Stelling en lessen</b><p>Bespreek kort de stelling <i>Je kunt nooit 100% draagvlak creëren.</i> Daarna schrijft elke projectgroep drie lessen op voor het eigen implementatieplan, bovenaan het werkblad.</p></div></div>
  </div>
</section>

<section>
  <h2>Transfer naar het eigen implementatieplan (45 min)</h2>
  <p>Het blok Implementatieplan aanscherpen bestaat uit vier stappen. Projectgroepen gebruiken het <a href="werkblad.html">werkblad</a>, dat ook de handvaten per rol en houding bevat.</p>
  <div class="tablewrap" tabindex="0" role="region" aria-label="Transfer in vier stappen">
    <table><thead><tr><th>Stap</th><th>Tijd</th><th>Wat</th><th>Waar let je op?</th></tr></thead><tbody>
      <tr><th scope="row">1. Veranderrollen</th><td class="t">10 min</td><td>Wie is bij de opdrachtgever sponsor, champion, regisseur, trekker en change agent?</td><td>Is er een zichtbare sponsor? Een lege rol is een risico voor de implementatie.</td></tr>
      <tr><th scope="row">2. Doelgroep</th><td class="t">10 min</td><td>Betrokkenen op houding en invloed, met per persoon: feit of aanname, wat erachter zit en wat diegene nodig heeft.</td><td>Houdingen zijn vaak aannames. Hoe gaan ze die controleren bij de opdrachtgever?</td></tr>
      <tr><th scope="row">3. Communicatiematrix</th><td class="t">15 min</td><td>Voor de 3 à 4 belangrijkste groepen: doelgroep – boodschap – afzender – middel – moment – doel.</td><td>Kiezen ze bewust de afzender? Denk aan informele leiders en collega's, net als Joyce en Henk in het spel.</td></tr>
      <tr><th scope="row">4. Peercheck</th><td class="t">10 min</td><td>Twee groepen checken elkaars werkblad met drie vragen.</td><td>Laat groepen elkaar kritisch bevragen, niet alleen complimenteren.</td></tr>
    </tbody></table>
  </div>
  <p>De uitkomst gaat direct in de communicatieparagraaf van het implementatieplan.</p>
</section>

<section>
  <div class="callout"><strong>Didactische tips</strong>
    <ul>
      <li>Laat studenten in hun rol blijven. Benoem gedrag, niet goed of fout.</li>
      <li>Gebruik stiltes: daar zit vaak weerstand.</li>
      <li>Haal studenten na het spel bewust uit hun rol, bijvoorbeeld door de naambordjes in te leveren voordat de reflectie begint.</li>
    </ul>
  </div>
</section>

<footer class="bron">
  <span><b>Bron:</b> Simulatiespel veranderrollen – docenteninstructie (Brightspace, Praktijkopdracht 5, 2026 P1N). De casus is herschreven als verhaal, met een ander bedrijfsprofiel.</span>
  <span><b>Literatuur in de syllabus:</b> Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. <i>MIS Quarterly, 13</i>(3), 319–340. · Venkatesh, V., Morris, M. G., Davis, G. B., &amp; Davis, F. D. (2003). User acceptance of information technology: Toward a unified view. <i>MIS Quarterly, 27</i>(3), 425–478. · Markus, M. L. (1983). Power, politics, and MIS implementation. <i>Communications of the ACM, 26</i>(6), 430–444.</span>
</footer>
"""
    sets = json.dumps([[n, k] for n, k, _, _ in SETS])
    script = """
const SETS=%s;
const inp=document.getElementById('aantal'), uit=document.getElementById('uitkomst'), adv=document.getElementById('advies');
function reken(){
  const n=parseInt(inp.value,10);
  if(!(n>0)){uit.innerHTML='';adv.textContent='';return}
  let keuze=null; for(const [s,k] of SETS){ if(k<=n-2) keuze=[s,k]; }
  if(!keuze){uit.innerHTML='';adv.textContent='Te weinig voor set S: die vraagt 10 spelers en 2 adviseurs (12 studenten).';return}
  const [s,k]=keuze, obs=n-2-k;
  const vtn={S:3,M:5,L:6,XL:8,Alles:9}[s];
  uit.innerHTML=`<div><b>${s}</b><span>set</span></div><div><b>${vtn}</b><span>veranderteam</span></div><div><b>${k-vtn}</b><span>doelgroep</span></div><div><b>2</b><span>adviesteam</span></div><div><b>${obs}</b><span>observatoren</span></div>`;
  adv.innerHTML=`<a href="pdf/Spelkaarten_SoundWave_set-${s}.pdf" download>Download de kaarten van set ${s}</a>`+((obs<1||obs>4)?' · De spelinstructie gaat uit van één tot vier observatoren.':'');
}
inp.addEventListener('input',reken); reken();
""" % sets
    return page(title="Docentinstructie simulatiespel veranderrollen · SoundWave", current="docent.html", body=body,
                css=CSS, script=script, knoppen=pdfknop("pdf/Docentinstructie_SoundWave.pdf"))
