"""Pagina Bord: timer per fase en metingen van het draagvlak, voor op het scherm."""
import json
from data import DOELGROEP, SETS, SPELVERLOOP
from shell import page
from p_kaarten import dot


def setdata():
    uit = {}
    for i, (naam, *_rest) in enumerate(SETS, start=1):
        leden = [r for r in DOELGROEP if r["lvl"] <= i]
        tel = {k: sum(1 for r in leden if r["start"] == k) for k in ("rood", "oranje", "groen")}
        uit[naam] = {"n": len(leden), "start": [tel["rood"], tel["oranje"], tel["groen"]]}
    return uit


CSS = r"""
.wrap{max-width:1180px;gap:28px}
.bordkop{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;justify-content:space-between}
.bordkop h1{font-size:clamp(28px,4vw,44px)}
.setkeuze{display:flex;flex-wrap:wrap;gap:8px}
.norm{font:700 15px/1.3 var(--fm)}
.timer{display:grid;grid-template-columns:minmax(0,1fr) minmax(260px,340px);gap:18px}
.fasen{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.fasen button{font:700 14px/1.2 var(--f);text-align:left;background:var(--paper);border:var(--bw) solid var(--ink);padding:10px;cursor:pointer;display:grid;gap:4px}
.fasen button span{font:800 13px/1 var(--fm);color:var(--han)}
.fasen button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
.fasen button[aria-pressed=true] span{color:var(--paper)}
.fasen button:focus-visible{outline:3px solid var(--han);outline-offset:2px}
.klok{background:var(--ink);color:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);display:grid;gap:10px;padding:16px;align-content:center;justify-items:center}
.klok .fase{font:700 13px/1.2 var(--fm);letter-spacing:.1em;text-transform:uppercase;text-align:center}
.klok .tijd{font:800 clamp(64px,9vw,110px)/1 var(--fm);font-variant-numeric:tabular-nums;letter-spacing:-.04em}
.klok.af{background:var(--han)}
.klok .knop{box-shadow:none}
.metingen{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.meting{background:var(--paper);border:var(--bw) solid var(--ink);box-shadow:var(--sh);padding:14px 16px;display:grid;gap:12px;align-content:start}
.meting h3{margin:0;display:flex;justify-content:space-between;align-items:baseline}
.teller{display:grid;grid-template-columns:auto 1fr auto auto auto;align-items:center;gap:8px}
.teller .dot{width:22px;height:22px;border-width:2px}
.teller output{font:800 26px/1 var(--fm);min-width:2ch;text-align:center}
.teller button{width:38px;height:38px;font:800 20px/1 var(--fm);background:var(--paper);border:var(--bw) solid var(--ink);cursor:pointer}
.teller button:hover{background:var(--han2)}
.teller button:focus-visible{outline:3px solid var(--han);outline-offset:2px}
.balk{position:relative;display:flex;height:34px;margin-top:20px;border:var(--bw) solid var(--ink);background:var(--wash)}
.balk>i{display:block;height:100%}
.balk .r{background:var(--rood)} .balk .o{background:var(--oranje)} .balk .g{background:var(--groen)}
.balk .lijn{position:absolute;top:-8px;bottom:-8px;width:0;border-left:4px solid var(--ink)}
.balk .lijn::after{content:"70%";position:absolute;top:-18px;left:-14px;font:800 11px/1 var(--fm)}
.uitslag{font:700 15px/1.35 var(--fm)}
.uitslag.ok{color:var(--groen)} .uitslag.fout{color:var(--han)}
.tip{font-size:14px;background:var(--han2);border:2px solid var(--ink);padding:8px 10px}
@media (max-width:900px){.timer,.metingen{grid-template-columns:1fr}.fasen{grid-template-columns:repeat(2,1fr)}}
@media (prefers-reduced-motion:no-preference){.klok.af{animation:knipper 1s steps(2) 3}}
@keyframes knipper{50%{background:var(--ink)}}
"""


def pagina():
    setknoppen = "".join(
        f'<button type="button" class="knop" data-set="{s[0]}" aria-pressed="false">{s[0]}</button>' for s in SETS)
    fasen = "".join(
        f'<button type="button" data-min="{m}" aria-pressed="false">{f}<span>{m} min</span></button>'
        for f, m, _ in SPELVERLOOP)

    def meting(sleutel, titel, tip=""):
        rijen = "".join(
            f'<div class="teller"><span class="dot {k}" aria-hidden="true"></span><span>{k}</span>'
            f'<button type="button" data-m="{sleutel}" data-i="{i}" data-d="-1" aria-label="{titel}: één {k} minder">−</button>'
            f'<output id="{sleutel}-{i}" aria-label="{titel} {k}">0</output>'
            f'<button type="button" data-m="{sleutel}" data-i="{i}" data-d="1" aria-label="{titel}: één {k} meer">+</button></div>'
            for i, k in enumerate(("rood", "oranje", "groen")))
        return (f'<div class="meting" id="m-{sleutel}"><h3>{titel}<span class="small muted" id="som-{sleutel}"></span></h3>{rijen}'
                f'<div class="balk" aria-hidden="true"><i class="r"></i><i class="o"></i><i class="g"></i><span class="lijn" style="left:70%"></span></div>'
                f'<p class="uitslag" id="uit-{sleutel}" aria-live="polite"></p>{tip}</div>')

    tip = (f'<p class="tip"><b>Gebeurteniskaart:</b> veel {dot("groen")}groen → kaart 2 (gerucht); '
           f'veel {dot("rood")}rood → kaart 1 (resultaat); daartussen → kaart 3 (klant).</p>')
    body = f"""
<div class="bordkop">
  <h1>Bord · draagvlak</h1>
  <div style="display:grid;gap:8px;justify-items:end">
    <div class="setkeuze" role="group" aria-label="Set">{setknoppen}</div>
    <span class="norm" id="norm" aria-live="polite"></span>
  </div>
</div>

<section aria-label="Timer">
  <div class="timer">
    <div class="fasen">{fasen}</div>
    <div class="klok" id="klok">
      <span class="fase" id="fasenaam">Kies een fase</span>
      <span class="tijd" id="tijd" role="timer" aria-live="off">0:00</span>
      <div style="display:flex;gap:8px"><button type="button" class="knop" id="startknop">Start</button><button type="button" class="knop" id="resetknop">Opnieuw</button></div>
    </div>
  </div>
</section>

<section aria-label="Metingen">
  <div class="metingen">
    {meting("start", "Start (kaarten)")}
    {meting("tussen", "Tussenmeting", tip)}
    {meting("eind", "Eindmeting")}
  </div>
  <p class="small muted">Alleen de doelgroep telt mee voor het draagvlak. De startverdeling volgt uit de rolkaarten van de gekozen set. <button type="button" class="knop" id="wismeting" style="margin-left:6px">Metingen leegmaken</button></p>
</section>
"""
    script = """
const SETS=%s, SLEUTEL='soundwave-bord';
let st={set:'XL',m:{tussen:[0,0,0],eind:[0,0,0]}};
try{Object.assign(st,JSON.parse(localStorage.getItem(SLEUTEL)||'{}'))}catch(e){}
const bewaar=()=>localStorage.setItem(SLEUTEL,JSON.stringify(st));
const $=id=>document.getElementById(id);
function teken(){
  const s=SETS[st.set], n=s.n, nodig=Math.ceil(n*0.7-1e-9);
  document.querySelectorAll('.setkeuze .knop').forEach(k=>k.setAttribute('aria-pressed',k.dataset.set===st.set));
  $('norm').textContent='Set '+st.set+' · doelgroep '+n+' · 70%% = '+nodig+' groen';
  const data={start:s.start,tussen:st.m.tussen,eind:st.m.eind};
  for(const [k,v] of Object.entries(data)){
    v.forEach((x,i)=>$(k+'-'+i).textContent=x);
    const som=v[0]+v[1]+v[2], el=$('m-'+k);
    const b=el.querySelectorAll('.balk i'); v.forEach((x,i)=>b[i].style.width=(n?100*x/n:0)+'%%');
    $('som-'+k).textContent=som+' / '+n;
    const u=$('uit-'+k);
    if(som===0){u.textContent='';u.className='uitslag';continue}
    const pct=Math.round(100*v[2]/n);
    u.textContent=(som!==n?'Telt '+som+' van '+n+'. ':'')+'Groen: '+v[2]+' ('+pct+'%%) · '+(v[2]>=nodig?'70%% gehaald':'nog '+(nodig-v[2])+' groen nodig');
    u.className='uitslag '+(v[2]>=nodig?'ok':'fout');
  }
}
document.querySelectorAll('.setkeuze .knop').forEach(k=>k.addEventListener('click',()=>{st.set=k.dataset.set;bewaar();teken()}));
document.querySelectorAll('[data-m]').forEach(b=>b.addEventListener('click',()=>{
  const m=b.dataset.m; if(m==='start') return;
  const v=st.m[m], i=+b.dataset.i, n=SETS[st.set].n;
  const nieuw=v[i]+(+b.dataset.d); if(nieuw<0) return;
  if(+b.dataset.d>0 && v[0]+v[1]+v[2]>=n) return;
  v[i]=nieuw; bewaar(); teken();
}));
document.querySelectorAll('#m-start button').forEach(b=>b.hidden=true);
$('wismeting').addEventListener('click',()=>{st.m={tussen:[0,0,0],eind:[0,0,0]};bewaar();teken()});
// timer
let rest=0, eind=0, loopt=false, tik=null, gekozen=null;
const fmt=s=>Math.floor(s/60)+':'+String(s%%60).padStart(2,'0');
function toon(){ $('tijd').textContent=fmt(Math.max(0,Math.ceil(rest))); }
function stap(){ rest=(eind-Date.now())/1000; if(rest<=0){rest=0;stop();$('klok').classList.add('af');} toon(); }
function stop(){ loopt=false; clearInterval(tik); $('startknop').textContent='Start'; }
document.querySelectorAll('.fasen button').forEach(b=>b.addEventListener('click',()=>{
  stop(); gekozen=b; document.querySelectorAll('.fasen button').forEach(x=>x.setAttribute('aria-pressed',x===b));
  rest=60*(+b.dataset.min); $('fasenaam').textContent=b.firstChild.textContent; $('klok').classList.remove('af'); toon();
}));
$('startknop').addEventListener('click',()=>{
  if(!gekozen) return;
  if(loopt){stop();return}
  if(rest<=0) return;
  eind=Date.now()+rest*1000; loopt=true; $('startknop').textContent='Pauze'; tik=setInterval(stap,250);
});
$('resetknop').addEventListener('click',()=>{ if(gekozen) gekozen.click(); });
teken();
""" % json.dumps(setdata())
    return page(title="Bord · simulatiespel SoundWave", current="bord.html", body=body, css=CSS, script=script)
