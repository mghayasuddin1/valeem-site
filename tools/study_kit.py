"""Free study kits on subject pages (Ghayas, 30 Dec 2026). Content: tools/kits/<slug>.md, exported from the
teacher-reviewed doc. Only reviewed kits go in tools/kits/. Questions are original, never past-paper questions.
Parts read: Exam guide (bullets), Syllabus checklist, Smart notes, Topic tests, Formula sheet."""
import html, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
REVIEWED = {'o-level-mathematics-4024': ('a Valeem maths teacher', '30 December 2026',
            'https://www.cambridgeinternational.org/Images/662480-2025-2027-syllabus.pdf', 'Cambridge 4024 syllabus, 2025 to 2027'),
            'igcse-mathematics-0580': ('a Valeem maths teacher', '31 December 2026',
            'https://www.cambridgeinternational.org/Images/662466-2025-2027-syllabus.pdf', 'Cambridge 0580 syllabus, 2025 to 2027'),
            'igcse-physics-0625': ('the Valeem team', '31 December 2026',
            'https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf', 'Cambridge 0625 syllabus, 2026 to 2028')}
# Formula sheet subtitle where the exam gives no list
FS_SUB = {'igcse-physics-0625': 'Learn these by heart: the exam expects you to recall them'}


def inl(s):
    s = re.sub(r'\\([\[\]*_|<>:\\])', r'\1', s)
    s = html.escape(s, quote=False)
    s = re.sub(r'(?<=\d) (?=\d)', '\u00a0', s)
    s = re.sub(r'\^\(([^)]*)\)', r'<sup>\1</sup>', s)
    s = re.sub(r'\s?\(Extended\)', ' <span class="kit-x">Extended</span>', s)
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)


def parts(t, lvl):
    out = re.split(r'^' + '#' * lvl + r' (.+)$', t, flags=re.M)
    return [(out[i].strip(), out[i + 1].strip()) for i in range(1, len(out), 2)]


def rows(t):
    r = [[c.strip() for c in l.strip().strip('|').split(' | ')] for l in t.splitlines() if l.startswith('|')]
    return [[c.strip(' |') for c in x] for x in r[2:]]


def blocks(t):
    o = []
    for b in re.split(r'\n\s*\n', t.strip()):
        if b.startswith('- '):
            o.append('<ul>' + ''.join(f'<li>{inl(x[2:])}</li>' for x in b.splitlines()) + '</ul>')
        elif b and not b.startswith('|'):
            o.append(f'<p>{inl(b)}</p>')
    return ''.join(o)


def fold(id_, title, sub, body):
    return f'<details class="kit" id="{id_}"><summary><span><b>{title}</b><small>{sub}</small></span></summary><div class="kit-b">{body}</div></details>'


def has_kit(slug):
    return slug in REVIEWED and os.path.exists(f'{HERE}/kits/{slug}.md')


def kit_section(slug, full, code):
    if not has_kit(slug):
        return ''
    who, when, src, srcname = REVIEWED[slug]
    S = dict(parts(open(f'{HERE}/kits/{slug}.md', encoding='utf-8').read(), 2))
    tier = ' Extended-only work is labelled.' if '(Extended)' in S['Topic tests'] else ''
    tips = [b for b in re.split(r'\n\s*\n', S['Exam guide']) if b.startswith('- ')][0]
    n = 0
    chk = ''
    for t, b in parts(S['Syllabus checklist'], 3):
        li = ''
        for l in b.splitlines():
            if l.startswith('- ['):
                n += 1
                li += f'<li><label><input type="checkbox" data-kit="c{n}"><span>{inl(l[6:])}</span></label></li>'
        chk += f'<h4>{inl(t)}</h4><ul class="kit-c">{li}</ul>'
    notes = parts(S['Smart notes'], 3)
    tests = parts(S['Topic tests'], 3)
    assert len(notes) == len(tests)
    tp = ''
    total = 0
    for i, ((nt, nb), (tt, tb)) in enumerate(zip(notes, tests), 1):
        name = nt.split(' ', 1)[1]
        qs = rows(tb)
        assert len(qs) == 10 and all(len(q) == 3 for q in qs), (tt, [len(q) for q in qs])
        total += len(qs)
        lis = ''.join(f'<li><p>{inl(q).replace("Calculator. ", "<i>Calculator.</i> ", 1)}</p><details class="kit-a"><summary>Show answer</summary><p>{inl(a)}</p>'
                      f'<label><input type="checkbox" data-kit="t{i}q{k}" data-t="{i}"> I got this right</label></details></li>' for k, q, a in qs)
        intro = blocks('\n\n'.join(x for x in re.split(r'\n\s*\n', tb) if not x.startswith('|')))
        tp += fold(f'kit-{i}', f'{i}. {inl(name)}', 'Notes and a 10-question test',
                   f'<h4>Smart notes</h4>{blocks(nb)}<h4>Test yourself</h4>{intro}<ol class="kit-q">{lis}</ol>'
                   f'<p class="kit-s" data-score="{i}" aria-live="polite">Your score: <b>0</b> out of 10</p>'
                   f'<p>Stuck on {inl(name[0].lower() + name[1:])}? A teacher can work through it with you, live. <a href="#demo" data-cta="kit-topic">Book a free demo</a></p>')
    fs = ''.join(f'<h4>{inl(t)}</h4><div class="dates-wrap"><table class="dates"><thead><tr><th>Formula</th><th>What it finds</th></tr></thead><tbody>'
                 + ''.join(f'<tr><td>{inl(a)}</td><td>{inl(b_)}</td></tr>' for a, b_ in rows(b)) + '</tbody></table></div>' for t, b in parts(S['Formula sheet'], 3))
    return f'''
<section id="study-kit">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Free from Valeem</p>
      <h2>Free {full} {code} Study Kit.</h2>
      <p class="lede">Notes for all {len(notes)} topics, {total} practice questions with worked answers, a syllabus checklist and a formula sheet.{tier} No sign-up. Your ticks and scores stay on this device.</p>
    </div>
    {fold('kit-exam', 'Exam-day guide', 'Timing, equipment and accuracy', blocks(tips))}
    {fold('kit-list', 'Syllabus checklist', 'Tick off what you can do without notes', chk)}
    {tp}
    {fold('kit-formulas', 'Formula sheet', FS_SUB.get(slug, 'Given in the exam, and what to learn by heart'), fs)}
    <p class="note">Written by Valeem and reviewed by {who}, {when}. All questions are original. Topics follow the <a href="{src}" rel="noopener">{srcname}</a>.</p>
    <div class="cta-row"><a class="btn btn-primary" href="#demo" data-cta="kit">Book a Free Demo</a></div>
  </div>
</section>
<script>
(function(){{
  var K='valeem-kit-{slug}',s={{}},b=document.querySelectorAll('#study-kit [data-kit]');
  try{{s=JSON.parse(localStorage.getItem(K))||{{}}}}catch(e){{}}
  function score(){{document.querySelectorAll('#study-kit [data-score]').forEach(function(p){{
    p.querySelector('b').textContent=document.querySelectorAll('#study-kit [data-t="'+p.dataset.score+'"]:checked').length}})}}
  b.forEach(function(c){{c.checked=!!s[c.dataset.kit];c.addEventListener('change',function(){{
    if(c.checked)s[c.dataset.kit]=1;else delete s[c.dataset.kit];
    try{{localStorage.setItem(K,JSON.stringify(s))}}catch(e){{}}score()}})}});score();
}})();
</script>
'''
