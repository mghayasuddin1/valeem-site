"""Subject page looks (Ghayas, 31 Dec 2026: upcoming pages should not all look alike).
A look changes the opening, the order and the way a page's own content is laid out. Colours, fonts, header, forms,
testimonials, FAQs and schema stay shared, so every page is still clearly Valeem. Add a slug to LOOKS to use one.
Each opening is a small working piece of the subject, checked against the syllabus."""

BASE_CSS = """
.lk-hero{padding:44px 0 60px}.lk-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:52px;align-items:center}
.lk-copy{display:flex;flex-direction:column;gap:18px}.lk-meta{font-size:.95rem;color:var(--muted)}
.lk-btns{display:flex;flex-wrap:wrap;gap:8px}
.lk-btns button{font:600 .95rem/1.25 var(--body);min-height:44px;padding:9px 15px;border-radius:10px;border:1.5px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;text-align:left}
.lk-btns button:hover{border-color:var(--plum)}.lk-btns button[aria-pressed=true]{background:var(--plum);border-color:var(--plum);color:#fff}
@media(max-width:900px){.lk-hero{padding:28px 0 44px}.lk-grid{grid-template-columns:minmax(0,1fr);gap:32px}.lk-copy .cta-row .btn{flex:1 1 100%}}
"""

# ------------------------------------------------------------------ market (Economics)
MARKET_CSS = """
.mk{background:var(--peach)}
.mk-board{background:#fff;border-radius:6px;padding:22px 22px 20px;border-top:6px solid var(--orange)}
.mk-board h2{font-size:1.25rem;margin-bottom:12px}.mk-board svg{display:block;width:100%;height:auto;margin-top:8px}
.mk-board text{font:600 15px var(--body);fill:var(--ink)}
.mk-line{stroke-width:4;stroke-linecap:round;fill:none}.mk-d{stroke:var(--plum)}.mk-s{stroke:var(--orange-ink)}.mk-old{opacity:.28;stroke-dasharray:3 9}
.mk-move{transition:transform .55s cubic-bezier(.3,.7,.2,1)}.mk-guide{fill:none;stroke:var(--muted);stroke-width:1.5;stroke-dasharray:4 5}
@media(prefers-reduced-motion:reduce){.mk-move{transition:none}}
.mk-chain{min-height:5.1em;margin-top:8px;font-size:1.02rem}.mk-chain b{color:var(--plum-deep)}
.mk-weights{display:flex;gap:4px;margin:0;padding:0;list-style:none}
.mk-weights li{flex:var(--w) 1 0;padding:18px 14px 20px;color:#fff;background:var(--plum);min-width:0}.mk-weights li:nth-child(2){background:var(--plum-deep)}.mk-weights li:nth-child(3){background:var(--orange);color:var(--plum-deep)}
.mk-weights b{display:block;font:700 2.2rem/1 var(--display)}.mk-weights span{font-weight:600}
.mk-explain{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin-top:22px}.mk-explain h3{margin-bottom:6px}.mk-explain p{color:var(--muted)}
.mk-steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr)}
.mk-steps li{position:relative;padding:30px 22px 0 0;border-top:3px solid var(--orange)}.mk-steps li::before{content:"";position:absolute;top:-10px;left:0;width:17px;height:17px;border-radius:50%;background:var(--orange)}
.mk-steps b{display:block;font:700 1.15rem/1.25 var(--display);color:var(--plum-deep);margin-bottom:6px}.mk-steps span{color:var(--muted)}
.mk-topics{list-style:none;margin:0;padding:0;columns:2;column-gap:48px}.mk-topics li{break-inside:avoid;display:flex;gap:16px;align-items:baseline;padding:13px 0;border-bottom:1px solid var(--line);font:600 1.12rem/1.3 var(--display);color:var(--plum-deep)}
.mk-topics i{font-style:normal;color:var(--orange-ink);min-width:1.1em}
.mk-lose{display:grid;grid-template-columns:1fr 1fr;gap:26px 48px;margin-top:26px}.mk-lose p{color:var(--muted);margin-top:4px}
@media(max-width:760px){.mk-explain,.mk-lose{grid-template-columns:1fr;gap:20px}.mk-topics{columns:1}.mk-board{padding:18px 14px}
.mk-weights{flex-direction:column}.mk-weights li{flex:none;width:max(34%,calc(var(--w)*2.1%));padding:12px 14px}.mk-weights b{font-size:1.6rem}
.mk-steps{grid-template-columns:1fr}.mk-steps li{border-top:0;border-left:3px solid var(--orange);padding:0 0 26px 24px}.mk-steps li::before{top:3px;left:-10px}}
"""

MARKET_HERO = """
<div class="mk-board" id="market">
  <h2>What happens to the price?</h2>
  <div class="lk-btns" role="group" aria-label="Choose a change in the market">
    <button type="button" data-k="inc" aria-pressed="false">Incomes rise</button><button type="button" data-k="sub" aria-pressed="false">A rival product gets cheaper</button>
    <button type="button" data-k="cost" aria-pressed="false">Production costs rise</button><button type="button" data-k="grant" aria-pressed="false">Producers get a subsidy</button>
  </div>
  <svg viewBox="0 0 520 330" role="img" aria-label="Supply and demand diagram. Choose a change above to see the new price and quantity.">
    <path d="M56 20V286H500" fill="none" stroke="var(--ink)" stroke-width="2"/><text x="10" y="16">Price</text><text x="432" y="314">Quantity</text>
    <g class="mk-prev" hidden><path class="mk-line mk-old" data-o="d" d="M180 60L380 240"/><path class="mk-line mk-old" data-o="s" d="M180 240L380 60"/></g>
    <path class="mk-guide" data-g d="M56 150H280V286"/>
    <g class="mk-move" data-m="d"><path class="mk-line mk-d" d="M180 60L380 240"/><text x="388" y="250">D</text></g>
    <g class="mk-move" data-m="s"><path class="mk-line mk-s" d="M180 240L380 60"/><text x="388" y="62">S</text></g>
    <circle class="mk-move" data-e cx="280" cy="150" r="8" fill="var(--plum-deep)"/><text data-p x="30" y="155">P</text><text data-q x="275" y="306">Q</text>
  </svg>
  <p class="mk-chain" aria-live="polite">Pick a change and follow it, step by step, to the new price. That chain is the analysis examiners reward.</p>
</div>
<script>
(function(){var r=document.getElementById('market'),$=function(q){return r.querySelector(q)};
/* D: y=150+.9(x-280-d)   S: y=150-.9(x-280-s)   they meet at x=280+(d+s)/2, y=150-.45(d-s) */
var C={inc:[70,0,'<b>Incomes rise.</b> People can afford more, so for a normal good demand increases and D shifts right. <b>Price and quantity both rise.</b>'],
sub:[-70,0,'<b>A rival product gets cheaper.</b> Some buyers switch to the substitute, so demand decreases and D shifts left. <b>Price and quantity both fall.</b>'],
cost:[0,-70,'<b>Production costs rise.</b> Each unit earns less profit, so supply decreases and S shifts left. <b>Price rises and quantity falls.</b>'],
grant:[0,70,'<b>Producers get a subsidy.</b> It lowers their costs, so supply increases and S shifts right. <b>Price falls and quantity rises.</b>']};
r.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){var c=C[b.dataset.k],d=c[0],s=c[1],x=280+(d+s)/2,y=150-.45*(d-s);
r.querySelectorAll('button').forEach(function(o){o.setAttribute('aria-pressed',o===b)});
$('[data-m=d]').style.transform='translateX('+d+'px)';$('[data-m=s]').style.transform='translateX('+s+'px)';
$('[data-e]').style.transform='translate('+(x-280)+'px,'+(y-150)+'px)';
$('.mk-prev').removeAttribute('hidden');$('[data-o=d]').style.display=d?'':'none';$('[data-o=s]').style.display=s?'':'none';
$('[data-o=d]').style.stroke='var(--plum)';$('[data-o=s]').style.stroke='var(--orange-ink)';
$('[data-g]').setAttribute('d','M56 '+y+'H'+x+'V286');$('[data-p]').setAttribute('y',y+5);$('[data-q]').setAttribute('x',x-5);
$('.mk-chain').innerHTML=c[2]})})})();
</script>"""


def market(c):
    x = c['detail']['extra']
    w = [t for t in x[3] if '%' in t[0]]
    bar = ''.join(f'<li style="--w:{t.split(", ")[1].rstrip("%")}"><b>{t.split(", ")[1]}</b><span>{t.split(", ")[0]}</span></li>' for t, _ in w)
    exp = ''.join(f'<div><h3>{t.split(",")[0]}</h3><p>{d}</p></div>' for t, d in w)
    rest = ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in x[3] if '%' not in t)
    lose = ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in c['detail']['loses'])
    steps = ''.join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in c['plan']['steps'])
    tops = ''.join(f'<li><i>{i}</i>{t}</li>' for i, t in enumerate(c['topics'], 1))
    return f"""<style>{BASE_CSS}{MARKET_CSS}</style>
<section class="lk-hero mk"><div class="wrap lk-grid"><div class="lk-copy">{c['crumbs']}<h1>{c['h1']}</h1><p class="lede">{c['answer']}</p><div class="cta-row">{c['ctas']}</div><p class="lk-meta">Syllabus {c['code']}, page updated {c['updated']}.</p></div>{MARKET_HERO}</div></section>
<section id="marks"><div class="wrap"><div class="head"><h2>{x[1]}</h2><p class="lede">{x[2]}</p></div><ul class="mk-weights">{bar}</ul><div class="mk-explain">{exp}</div></div></section>
<section id="classes" class="wash"><div class="wrap"><div class="head"><h2>{c['plan']['h2']}</h2><p class="lede">{c['plan']['intro']}</p></div><ol class="mk-steps">{steps}</ol></div></section>
<section id="exam"><div class="wrap"><div class="head"><h2>How {c['full']} {c['code']} Is Assessed.</h2></div>{c['table']}<div class="mk-explain">{rest}</div></div></section>
<section id="syllabus" class="wash"><div class="wrap"><div class="head"><h2>Six Topics, From Scarcity to Trade.</h2></div><ol class="mk-topics">{tops}</ol><p class="note">{c['boards']}</p></div></section>
{c['kit']}
<section id="lose"><div class="wrap"><div class="head" style="margin-bottom:0"><h2>Where Students Most Often Lose Marks.</h2></div><div class="mk-lose">{lose}</div></div></section>"""


# ------------------------------------------------------------------ ledger (Accounting)
LEDGER_CSS = """
.lg{background:var(--plum-deep);color:#fff}.lg h1{color:#fff;max-width:17ch}.lg .lede{color:#e2d8ec}.lg .crumbs,.lg .crumbs a,.lg .lk-meta{color:#cdbfdb}
.lg-top{display:grid;grid-template-columns:1.1fr 1fr;gap:18px 52px;align-items:end;margin-bottom:38px}.lg-top>div{display:flex;flex-direction:column;gap:16px}
.lg-book{background:#fff;color:var(--ink);display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.4fr)}
.lg-ask{padding:26px;background:var(--orange);color:var(--plum-deep);display:flex;flex-direction:column;gap:14px}.lg-ask h2{font-size:1.25rem}
.lg-ask .q{font:600 1.22rem/1.35 var(--display);min-height:4.1em}.lg-ask .lk-btns button{border-color:var(--plum-deep);flex:1 1 130px;text-align:center}.lg-ask button:disabled{opacity:.45;cursor:default}
.lg-say{min-height:4.8em;font-weight:500}
.lg-t{padding:22px 26px 26px}.lg-t caption{font:700 1.15rem/1.2 var(--display);color:var(--plum-deep);padding-bottom:10px}
.lg-t table{width:100%;border-collapse:collapse;table-layout:fixed;font-variant-numeric:tabular-nums}
.lg-t th{font-weight:700;text-align:left;padding:8px;border-bottom:3px solid var(--plum-deep)}.lg-t td{height:39px;padding:7px 8px;border-bottom:1px solid var(--line);font-size:.97rem}
.lg-t th:nth-child(2),.lg-t td:nth-child(2){border-right:3px solid var(--plum-deep)}.lg-t td:nth-child(even),.lg-t th:nth-child(even){text-align:right}
.lg-t col.n{width:32%}.lg-t col.a{width:18%}.lg-t .tot td{font-weight:700;border-top:2px solid var(--plum-deep);border-bottom:5px double var(--plum-deep)}
.lg-papers{display:grid;grid-template-columns:3fr 7fr;gap:0;border:2px solid var(--plum-deep)}.lg-papers>div{padding:26px}.lg-papers>div+div{border-left:2px solid var(--plum-deep);background:var(--wash)}
.lg-papers strong{display:block;font:700 2.6rem/1 var(--display);color:var(--plum)}.lg-papers h3{margin:10px 0 4px}.lg-papers p{color:var(--muted)}
.lg-two{display:grid;grid-template-columns:1fr 1fr;border-top:3px solid var(--plum-deep)}.lg-two>div{padding:24px 34px 0 0}.lg-two>div+div{border-left:3px solid var(--plum-deep);padding:24px 0 0 34px}
.lg-two h2{font-size:clamp(1.4rem,2.6vw,1.9rem);margin-bottom:10px}.lg-two dl{margin:18px 0 0}.lg-two dt{font:700 1.08rem/1.3 var(--display);color:var(--plum-deep);padding-top:14px;border-top:1px solid var(--line)}.lg-two dd{margin:4px 0 16px;color:var(--muted)}
.lg-list{list-style:none;margin:0;padding:0;border-top:2px solid var(--plum-deep)}.lg-list li{display:grid;grid-template-columns:44px 1fr;padding:13px 0;border-bottom:1px solid var(--line);font-weight:600}.lg-list i{font-style:normal;color:var(--orange-ink)}
.lg-syl{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:52px}.lg-notes h3{margin-bottom:3px}.lg-notes div{margin-bottom:18px}.lg-notes p{color:var(--muted)}
@media(max-width:820px){.lg-top,.lg-book,.lg-two,.lg-syl,.lg-papers{grid-template-columns:minmax(0,1fr)}.lg-top{gap:16px}.lg-t{padding:18px 12px 22px}.lg-ask{padding:20px 18px}.lg-t td,.lg-t th{padding:7px 5px;font-size:.88rem}
.lg-papers>div+div{border-left:0;border-top:2px solid var(--plum-deep)}.lg-two>div{padding-right:0}.lg-two>div+div{border-left:0;border-top:3px solid var(--plum-deep);padding:24px 0 0;margin-top:20px}.lg-syl{gap:32px}.lg-ask .q,.lg-say{min-height:0}}
"""

LEDGER_HERO = """
<div class="lg-book" id="ledger">
  <div class="lg-ask"><h2>Which side of the Cash account?</h2><p class="q" aria-live="polite"></p>
    <div class="lk-btns"><button type="button" data-s="d">Debit</button><button type="button" data-s="c">Credit</button></div>
    <p class="lg-say" aria-live="polite">Five entries. Put each one on the correct side and the account balances itself.</p></div>
  <div class="lg-t"><table><caption>Cash account</caption><colgroup><col class="n"><col class="a"><col class="n"><col class="a"></colgroup>
    <thead><tr><th scope="col">Debit</th><th scope="col">$</th><th scope="col">Credit</th><th scope="col">$</th></tr></thead><tbody></tbody></table></div>
</div>
<script>
(function(){var r=document.getElementById('ledger'),i=0,q=r.querySelector('.q'),say=r.querySelector('.lg-say'),tb=r.querySelector('tbody'),bs=r.querySelectorAll('button');
var E=[['The owner puts $5,000 cash into the business.','d','Capital',5000,'Cash comes in, so debit Cash. The matching credit goes to Capital.'],
['Goods are bought for $1,200 cash.','c','Purchases',1200,'Cash goes out, so credit Cash. The matching debit goes to Purchases.'],
['Goods are sold for $1,900 cash.','d','Sales',1900,'Cash comes in, so debit Cash. The matching credit goes to Sales.'],
['Rent of $600 is paid in cash.','c','Rent',600,'Cash goes out, so credit Cash. The matching debit goes to Rent.'],
['A credit customer pays $400 in cash.','d','Trade receivables',400,'Cash comes in, so debit Cash. The matching credit goes to the account of that customer.']];
var L={d:[],c:[]},f=function(n){return n.toLocaleString('en-US')};
function draw(end){var h='';for(var k=0;k<3;k++){var a=L.d[k]||['',''],b=L.c[k]||['',''];h+='<tr><td>'+a[0]+'</td><td>'+(a[1]&&f(a[1]))+'</td><td>'+b[0]+'</td><td>'+(b[1]&&f(b[1]))+'</td></tr>'}
h+='<tr class="'+(end?'tot':'')+'"><td></td><td>'+(end?'7,300':'')+'</td><td></td><td>'+(end?'7,300':'')+'</td></tr>'+(end?'<tr><td>Balance b/d</td><td>5,500</td><td></td><td></td></tr>':'<tr><td></td><td></td><td></td><td></td></tr>');tb.innerHTML=h}
bs.forEach(function(b){b.addEventListener('click',function(){var e=E[i];if(!e)return;
if(b.dataset.s!==e[1]){say.textContent='Not that side. Ask whether cash is coming in or going out, then try again.';return}
L[e[1]].push([e[2],e[3]]);say.textContent=e[4];i++;
if(E[i]){q.textContent=E[i][0];draw()}else{L.c.push(['Balance c/d',5500]);draw(true);q.textContent='Both sides total $7,300.';say.textContent=e[4]+' The balance carried down is $5,500.';bs.forEach(function(x){x.disabled=true})}})});
q.textContent=E[0][0];draw()})();
</script>"""


def ledger(c):
    x = c['detail']['extra']
    dl = lambda items: '<dl>' + ''.join(f'<dt>{t}</dt><dd>{d}</dd>' for t, d in items) + '</dl>'
    pp = ''.join(f'<div><strong>{m.split(", ")[1]}</strong><h3>{p}</h3><p><b>{t}, {m.split(", ")[0]}.</b> {w}</p></div>' for p, t, m, w in c['detail']['papers'])
    tops = ''.join(f'<li><i>{i}</i>{t}</li>' for i, t in enumerate(c['topics'], 1))
    notes = ''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in x[3])
    return f"""<style>{BASE_CSS}{LEDGER_CSS}</style>
<section class="lk-hero lg"><div class="wrap"><div class="lg-top"><div>{c['crumbs']}<h1>{c['h1']}</h1></div><div><p class="lede">{c['answer']}</p></div></div>
{LEDGER_HERO}<div class="cta-row" style="margin-top:26px">{c['ctas'].replace('btn-primary', 'btn-accent')}</div><p class="lk-meta" style="margin-top:16px">Syllabus {c['code']}, page updated {c['updated']}.</p></div></section>
<section id="classes"><div class="wrap"><div class="lg-two"><div id="lose"><h2>Where Students Lose Marks</h2>{dl(c['detail']['loses'])}</div><div><h2>How a Valeem Teacher Fixes It</h2>{dl(c['plan']['steps'])}</div></div></div></section>
<section id="exam" class="wash"><div class="wrap"><div class="head"><h2>Two Papers, and Paper 2 Decides the Grade.</h2></div><div class="lg-papers" style="background:#fff">{pp}</div><p class="note">{c['detail']['note']} Always check the syllabus for your child's exam year.</p></div></section>
<section id="syllabus"><div class="wrap"><div class="head"><h2>{x[1]}</h2><p class="lede">{x[2]}</p></div><div class="lg-syl"><ol class="lg-list">{tops}</ol><div class="lg-notes">{notes}</div></div><p class="note">{c['boards']}</p></div></section>
{c['kit']}"""


LOOKS = {'igcse-economics-0455': market, 'igcse-accounting-0452': ledger}
