"""Startpagina met de twee ingangen en alle downloads."""
from data import LESPLAN, SETS
from shell import page
from p_student import tijdbalk

CSS = r"""
.ingang{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px}
.ingang>div{background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);display:grid;align-content:start}
.ingang .ik{padding:12px 18px;font:700 12px/1.2 var(--fm);letter-spacing:.14em;text-transform:uppercase;border-bottom:var(--bw) solid var(--ink)}
.ingang .docent .ik{background:var(--ink);color:var(--paper)}
.ingang .student .ik{background:var(--han);color:var(--paper)}
.ingang a.item{display:grid;gap:3px;padding:14px 18px;border-bottom:2px solid var(--ink);text-decoration:none}
.ingang a.item:last-child{border-bottom:0}
.ingang a.item:hover{background:var(--han2)}
.ingang a.item:focus-visible{outline:3px solid var(--han);outline-offset:-3px}
.ingang a.item b{font-size:20px}
.ingang a.item b::after{content:" →";color:var(--han)}
"""


def pagina():
    downloads = [
        ("Docentinstructie", "docent", "docent.html", "Docentinstructie_SoundWave.pdf", "A4"),
        ("Spelinstructie studenten", "student", "student.html", "Spelinstructie_SoundWave_studenten.pdf", "A4"),
        ("Werkblad (leeg)", "student", "werkblad.html", "Werkblad_SoundWave.pdf", "A4"),
        ("Poster houding × invloed", "student", "poster.html", "Poster_houding-invloed_A3.pdf", "A3"),
    ] + [(f"Spelkaarten set {n} ({k} spelers)", "docent", f"kaarten.html?set={n}",
          f"Spelkaarten_SoundWave_set-{n}.pdf", "A4") for n, k, _, _ in SETS]
    rijen = "".join(
        f'<tr><th scope="row">{t}</th><td>{w}</td><td class="t">{f}</td><td><a href="{h}">bekijken</a></td>'
        f'<td><a href="pdf/{p}" download>pdf</a></td></tr>' for t, w, h, p, f in downloads)
    body = f"""
<header class="kop">
  <div class="eyebrow">Week 13 · projectdag 2 · blok 1</div>
  <h1>Simulatiespel veranderrollen</h1>
  <div class="meta"><span class="chip">Casus: SoundWave BV</span><span class="chip">55 min spel</span><span class="chip">150 min blok</span><span class="chip">10–30 spelers</span></div>
  <p class="lede">In je implementatieplan moet je mensen meekrijgen. In dit spel ervaren studenten hoe verschillende mensen op een verandering reageren, en wat er gebeurt als je je communicatie wel of niet op hen afstemt. Daarna vertalen ze de lessen naar hun eigen opdrachtgever.</p>
</header>

<section>
  <h2>Kies je ingang</h2>
  <div class="ingang">
    <div class="docent">
      <span class="ik">Voor de docent</span>
      <a class="item" href="docent.html"><b>Docentinstructie</b><span class="small">Lesplan, bezetting per groepsgrootte, waar je op let per ronde, nabespreking en transfer.</span></a>
      <a class="item" href="kaarten.html"><b>Spelkaarten</b><span class="small">Rolkaarten, adviesteam, observatoren, toezeggingen, gebeurtenissen, kijkwijzer en naambordjes, per set.</span></a>
      <a class="item" href="bord.html"><b>Bord</b><span class="small">Timer per fase en de metingen van het draagvlak, voor op het scherm.</span></a>
    </div>
    <div class="student">
      <span class="ik">Voor studenten</span>
      <a class="item" href="student.html"><b>Spelinstructie</b><span class="small">Casus, spelregels, spelverloop en de opstelling van ronde 4.</span></a>
      <a class="item" href="werkblad.html"><b>Werkblad</b><span class="small">Van simulatie naar je eigen implementatieplan. Invullen op het scherm of op papier.</span></a>
    </div>
  </div>
  <div class="callout"><strong>Let op</strong><p>Deel met studenten alleen de spelinstructie en het werkblad. Rolkaarten en gebeurteniskaarten zijn alleen voor de docent: de kaarten zijn geheim tijdens het spel.</p></div>
</section>

<section>
  <h2>Zo verloopt het blok</h2>
  {tijdbalk(LESPLAN, accent=(1,))}
</section>

<section>
  <h2>Alle downloads</h2>
  <div class="tablewrap" tabindex="0" role="region" aria-label="Downloads">
    <table><thead><tr><th>Document</th><th>Voor</th><th>Formaat</th><th>Online</th><th>Pdf</th></tr></thead><tbody>{rijen}</tbody></table>
  </div>
  <p class="small muted">Sets zijn cumulatief: set M bevat alle kaarten van set S plus vijf extra rollen.</p>
</section>

<footer class="bron"><span><b>Bron:</b> Simulatiespel veranderrollen – docenteninstructie en studentendocument (Brightspace, Praktijkopdracht 5, 2026 P1N), omgezet naar deze site in de HAN-huisstijl. De casus is herschreven als verhaal, met een ander bedrijfsprofiel.</span></footer>
"""
    return page(title="Simulatiespel veranderrollen · SoundWave", current="index.html", body=body, css=CSS)
