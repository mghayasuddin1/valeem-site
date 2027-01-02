# exec'd by build_landing.py after tuition_hub.py. Free study kits page (Ghayas, 2 Jan 2027).
# Lists every kit in tools/kits/; counts come from the files. TRY: one question per subject, (topic, number) in that kit.
from study_kit import kit_facts, kit_question, inl as kit_inl
_u = f'{B}/online-tuition/free-study-kits/'
TRY = {'o-level-physics-5054': (1, 4), 'o-level-chemistry-5070': (1, 4), 'igcse-biology-0610': (4, 8), 'igcse-economics-0455': (3, 7), 'a-level-mathematics-9709': (6, 4), 'a-level-physics-9702': (1, 6),
       'edexcel-igcse-mathematics-4ma1': (1, 8), 'igcse-computer-science-0478': (1, 6), 'o-level-pakistan-studies-2059': (3, 1), 'a-level-biology-9700': (8, 7), 'igcse-accounting-0452': (1, 5), 'o-level-english-language-1123': (6, 9)}
_k = [(sl, lv, nm, cd) + kit_facts(sl) for sl, lv, nm, cd, *_ in SUBJECTS if has_kit(sl)]
_nq = sum(x[5] for x in _k); _nt = sum(x[4] for x in _k)
_lbl = {sl: f'{lv} {nm} {cd}' for sl, lv, nm, cd, *_ in _k}
_try = [[_lbl[sl], f'{B}/online-tuition/{sl}/#study-kit'] + [kit_inl(z) for z in kit_question(sl, *ix)] for sl, ix in TRY.items()]
_grp = ''
for _lv in ('O Level', 'IGCSE', 'Edexcel IGCSE', 'A Level'):
    _it = [x for x in _k if x[1] == _lv]
    if not _it: continue
    _grp += f'<div class="sk-g" data-l="{_lv}"><h3>{_lv}</h3><ul>' + ''.join(
        f'<li><a href="{B}/online-tuition/{sl}/#study-kit"><b>{nm}</b> <span class="c">{cd}</span><span class="t">{", ".join(re.sub(r" \((Paper|Exercise).*?\)$", "", z) for z in tp[:3])} and {len(tp) - 3} more topics</span><span class="n">{n_} topics, {q_} questions</span>'
        + ('<span class="ok">Reviewed</span>' if ok else '<span class="wt">Teacher review in progress</span>') + '</a></li>' for sl, lv, nm, cd, n_, q_, ok, tp in _it) + '</ul></div>'
_css2 = """
.sk-h{background:var(--plum-deep);color:#fff;padding:40px 0 64px}.sk-h h1{color:#fff;font-size:clamp(2.2rem,4.7vw,3.5rem);max-width:13ch}.sk-h .lede{color:#e2d8ec}.sk-h .crumbs,.sk-h .crumbs a{color:#cdbfdb}.sk-h .btn-ghost{background:none;color:#fff;border-color:#8f70b4}.sk-w{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:56px;align-items:center}.sk-c{display:flex;flex-direction:column;gap:18px}
.sk-q{background:#fff;color:var(--ink);border-radius:6px;padding:26px 28px;box-shadow:12px 12px 0 0 var(--orange);display:flex;flex-direction:column;gap:14px;min-height:340px}.sk-q h2{font-size:1.1rem;color:var(--plum-deep)}.sk-q .q{font:600 1.28rem/1.5 "Source Serif 4",serif;flex:1}.sk-q .a{background:#f4f0f8;padding:12px 14px;border-radius:6px;overflow-wrap:anywhere}.sk-q .b{display:flex;flex-wrap:wrap;gap:10px}.sk-q button{font:600 1rem/1 var(--body);min-height:48px;padding:0 18px;border-radius:8px;border:2px solid var(--plum);background:#fff;color:var(--plum);cursor:pointer}.sk-q button.p{background:var(--plum);color:#fff}
.sk-h :focus-visible,.sk-f :focus-visible,.sk-g a:focus-visible{outline:3px solid var(--orange);outline-offset:2px}
.sk-f{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 26px}.sk-f button{font:600 1rem/1 var(--body);min-height:46px;padding:0 18px;border:2px solid var(--line);border-radius:8px;background:#fff;color:var(--ink);cursor:pointer}.sk-f button[aria-pressed=true]{background:var(--plum);border-color:var(--plum);color:#fff}
.sk-g{margin-bottom:34px}.sk-g[hidden]{display:none}.sk-g h3{font-size:1.5rem;color:var(--plum-deep);padding-bottom:10px;border-bottom:3px solid var(--plum)}.sk-g ul{list-style:none;padding:0;margin:0}.sk-g a{display:grid;grid-template-columns:minmax(0,1.15fr) 64px minmax(0,2fr) minmax(0,1.1fr);gap:4px 20px;align-items:baseline;padding:15px 6px;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink)}.sk-g a:hover{background:#f7f3fb}.sk-g b{font-size:1.1rem;color:var(--plum)}.sk-g a:hover b{text-decoration:underline}.sk-g .c{font-variant-numeric:tabular-nums}.sk-g .t{color:var(--muted);font-size:.95rem;grid-row:span 2}.sk-g .n{font-weight:600;font-size:.95rem}.sk-g .ok,.sk-g .wt{grid-column:4;font-size:.88rem}.sk-g .ok{color:#1d6b3a;font-weight:700}.sk-g .wt{color:var(--muted)}
@media(max-width:860px){.sk-w{grid-template-columns:minmax(0,1fr);gap:34px}.sk-g a{grid-template-columns:minmax(0,1fr) auto}.sk-g .t,.sk-g .n,.sk-g .ok,.sk-g .wt{grid-column:1/-1;grid-row:auto}}
@media(max-width:640px){.sk-h{padding:24px 0 52px}.sk-q{padding:20px 18px;box-shadow:8px 8px 0 0 var(--orange)}.sk-c .btn{flex:1 1 100%}}
"""
_js2 = """<script>(function(){var T=%s,d=document,b=d.querySelector('.sk-q'),h=b.querySelector('h2'),q=b.querySelector('.q'),a=b.querySelector('.a'),s=b.querySelector('.p'),l=b.querySelector('.go'),i=0;
function show(){h.textContent=T[i][0];q.innerHTML=T[i][2];a.innerHTML=T[i][3];a.hidden=true;s.hidden=false;l.href=T[i][1];l.textContent='Open the '+T[i][0]+' kit'}
s.onclick=function(){a.hidden=false;s.hidden=true};b.querySelector('.nx').onclick=function(){i=(i+1)%%T.length;show()};
var f=d.querySelectorAll('.sk-f button'),g=d.querySelectorAll('.sk-g');f.forEach(function(x){x.onclick=function(){f.forEach(function(y){y.setAttribute('aria-pressed',y==x)});g.forEach(function(y){y.hidden=x.dataset.l&&x.dataset.l!=y.dataset.l})}})})();</script>""" % json.dumps(_try, ensure_ascii=False).replace('</', '<\\/')
_q = [
 ('Are the study kits really free?', 'Yes. You can read every note and try every question on the page. There is no sign-up, and no payment.'),
 ('Who writes and checks them?', f'Valeem writes them from the official Cambridge and Pearson syllabuses. A subject teacher then reviews each kit. The list shows which kits have been reviewed and which are still in review. If you find a mistake, tell us on WhatsApp.'),
 ('Are these past paper questions?', 'No. Every question is original, written for the kit. Use the kit to learn a topic, then practise with official past papers from Cambridge or Pearson.'),
 ('Can I print or download a kit?', 'The kits are web pages, so that your ticks and scores can be saved on your device. You can print a page from your browser after you open the parts that you need.'),
 ('Will my ticks and scores be saved?', 'Yes, in the browser that you used, on that device only. Valeem does not receive them. They go if you clear your browser data.'),
 ('My subject is not on the list. What can I do?', 'Ask us on WhatsApp. We also teach subjects that have no kit yet.'),
]
_fs, _ld = faq([("", _q)], title='Questions About the Kits.')
_list = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Free O Level, IGCSE and A Level study kits", "url": _u, "isAccessibleForFree": True, "publisher": ORG,
         "mainEntity": {"@type": "ItemList", "numberOfItems": len(_k), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f'{lv} {nm} {cd} study kit', "url": f'{B}/online-tuition/{sl}/'} for i, (sl, lv, nm, cd, *_) in enumerate(_k)]}}
_cr = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Online tuition", "item": f'{B}/online-tuition/'}, {"@type": "ListItem", "position": 3, "name": "Free study kits", "item": _u}]}
_main = f'''{ac_style('study-kits')}<style>{_css2}</style>
<section class="sk-h"><div class="wrap sk-w"><div class="sk-c"><p class="crumbs"><a href="{B}/">Home</a> / <a href="{B}/online-tuition/">Online tuition</a> / Free study kits</p><h1>Free O Level, IGCSE and A Level study kits</h1>
<p class="lede">Notes, topic tests with answers, a syllabus checklist and a reference sheet for {len(_k)} subjects. Each kit follows one syllabus code, so you revise only what your exam covers. Free, with no sign-up.</p><div class="cta-row"><a class="btn btn-accent" href="#kits">Find your subject</a>{WA_BTN}</div></div>
<div class="sk-q"><h2>{_try[0][0]}</h2><p class="q" aria-live="polite">{_try[0][2]}</p><p class="a" aria-live="polite" hidden>{_try[0][3]}</p><div class="b"><button type="button" class="p">Show the answer</button><button type="button" class="nx">Another question</button></div><p><a class="go" href="{_try[0][1]}">Open the {_try[0][0]} kit</a></p></div></div></section>
<section id="kits"><div class="wrap"><div class="head"><h2>Choose your subject</h2><p class="lede">{_nt} topics and {_nq:,} original questions so far.</p></div><div class="sk-f" role="group" aria-label="Filter by level"><button type="button" aria-pressed="true" data-l="">All levels</button>{''.join(f'<button type="button" aria-pressed="false" data-l="{x}">{x}</button>' for x in ('O Level', 'IGCSE', 'Edexcel IGCSE', 'A Level'))}</div>{_grp}</div></section>{_js2}
<section id="use" class="wash"><div class="wrap tu-v"><div class="head"><h2>How to use a kit</h2><p class="lede">It works best in short sessions, one topic at a time.</p></div>{_st([('Tick the checklist first', 'Be honest. Tick only what you could explain without your notes.'), ('Read the notes for one unticked topic', 'They are short on purpose. Use your textbook for the full story.'), ('Take the 10-question test on paper', 'Write your answer before you open ours.'), ('Score it, then wait two days', 'Try again the questions that you missed. If you get them now, tick the topic.'), ('Move on to official past papers', 'The kit builds the topic. Past papers build your timing.')])}</div></section>
''' + plain(form_section([('Online Tuition', ['Online Tuition: IGCSE, O Level or A Level', 'Online Tuition: Grades 5–8']), 'Not sure yet'], title='Stuck on a Topic? Ask a Teacher, Live.', lede='The first class is a free demo. Bring the questions that you got wrong.', wash=False) + _fs) + __import__('academic').MOVE
_h = head('Free study kits | Valeem', 'x', _u, 'Free O Level, IGCSE and A Level Study Kits | Valeem', 'Notes, topic tests with answers and checklists. Free, no sign-up.', f'{B}/online-tuition/images/share.jpg', [_list, _ld, _cr])
write(f'{R}/online-tuition/free-study-kits/index.html', absimg(page(_h, ' data-lead="STUDY KITS PAGE"', 'tuition', _main), 'online-tuition'))
print('built Free study kits', len(_k), _nt, _nq)
