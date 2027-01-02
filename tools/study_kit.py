"""Free study kits on subject pages (Ghayas, 30 Dec 2026). Content: tools/kits/<slug>.md, exported from the
teacher-reviewed doc. Kits in IN_REVIEW are live but marked as not yet signed off. Questions are original, never past-paper questions.
Parts read: Exam guide (bullets), Syllabus checklist, Smart notes, Topic tests, Formula sheet."""
import html, os, re
from urllib.parse import quote
HERE = os.path.dirname(os.path.abspath(__file__))
REVIEWED = {'o-level-mathematics-4024': ('a Valeem maths teacher', '30 December 2026',
            'https://www.cambridgeinternational.org/Images/662480-2025-2027-syllabus.pdf', 'Cambridge 4024 syllabus, 2025 to 2027'),
            'igcse-mathematics-0580': ('a Valeem maths teacher', '31 December 2026',
            'https://www.cambridgeinternational.org/Images/662466-2025-2027-syllabus.pdf', 'Cambridge 0580 syllabus, 2025 to 2027'),
            'igcse-physics-0625': ('the Valeem team', '31 December 2026',
            'https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf', 'Cambridge 0625 syllabus, 2026 to 2028')}
# 25 kits reviewed and approved as they are by Ghayas, 2 Jan 2027. If a subject teacher signs one off later, name that in REVIEWED.
_JAN27 = {
    'a-level-biology-9700': ('https://www.cambridgeinternational.org/Images/664560-2025-2027-syllabus.pdf', 'Cambridge 9700 syllabus, 2025 to 2027'),
    'a-level-chemistry-9701': ('https://www.cambridgeinternational.org/Images/664563-2025-2027-syllabus.pdf', 'Cambridge 9701 syllabus, 2025 to 2027'),
    'a-level-economics-9708': ('https://www.cambridgeinternational.org/Images/697423-2026-2028-syllabus.pdf', 'Cambridge 9708 syllabus, 2026 to 2028'),
    'a-level-mathematics-9709': ('https://www.cambridgeinternational.org/Images/697427-2026-2027-syllabus.pdf', 'Cambridge 9709 syllabus, 2026 and 2027'),
    'a-level-physics-9702': ('https://www.cambridgeinternational.org/Images/664565-2025-2027-syllabus.pdf', 'Cambridge 9702 syllabus, 2025 to 2027'),
    'edexcel-igcse-mathematics-4ma1': ('https://qualifications.pearson.com/content/dam/pdf/International%20GCSE/Mathematics%20A/2016/Specification%20and%20sample%20assessments/international-gcse-in-mathematics-spec-a.pdf', 'Pearson Edexcel 4MA1 specification'),
    'igcse-accounting-0452': ('https://www.cambridgeinternational.org/Images/718141-2027-2029-syllabus.pdf', 'Cambridge 0452 syllabus, 2027 to 2029'),
    'igcse-biology-0610': ('https://www.cambridgeinternational.org/Images/697203-2026-2028-syllabus.pdf', 'Cambridge 0610 syllabus, 2026 to 2028'),
    'igcse-business-0264': ('https://www.cambridgeinternational.org/Images/718123-2027-2029-syllabus.pdf', 'Cambridge 0264 syllabus, 2027 to 2029'),
    'igcse-chemistry-0620': ('https://www.cambridgeinternational.org/Images/697205-2026-2028-syllabus.pdf', 'Cambridge 0620 syllabus, 2026 to 2028'),
    'igcse-computer-science-0478': ('https://www.cambridgeinternational.org/Images/697167-2026-2028-syllabus.pdf', 'Cambridge 0478 syllabus, 2026 to 2028'),
    'igcse-economics-0455': ('https://www.cambridgeinternational.org/Images/718148-2027-2029-syllabus.pdf', 'Cambridge 0455 syllabus, 2027 to 2029'),
    'igcse-english-second-language-0510': ('https://www.cambridgeinternational.org/Images/721337-2027-2029-syllabus.pdf', 'Cambridge 0510 syllabus, 2027 to 2029'),
    'o-level-accounting-7707': ('https://www.cambridgeinternational.org/Images/718213-2027-2029-syllabus.pdf', 'Cambridge 7707 syllabus, 2027 to 2029'),
    'o-level-additional-mathematics-4037': ('https://www.cambridgeinternational.org/Images/662720-2025-2027-syllabus.pdf', 'Cambridge 4037 syllabus, 2025 to 2027'),
    'o-level-biology-5090': ('https://www.cambridgeinternational.org/Images/697330-2026-2028-syllabus.pdf', 'Cambridge 5090 syllabus, 2026 to 2028'),
    'o-level-business-7081': ('https://www.cambridgeinternational.org/Images/718211-2027-2029-syllabus.pdf', 'Cambridge 7081 syllabus, 2027 to 2029'),
    'o-level-chemistry-5070': ('https://www.cambridgeinternational.org/Images/697326-2026-2028-syllabus.pdf', 'Cambridge 5070 syllabus, 2026 to 2028'),
    'o-level-computer-science-2210': ('https://www.cambridgeinternational.org/Images/697287-2026-2028-syllabus.pdf', 'Cambridge 2210 syllabus, 2026 to 2028'),
    'o-level-economics-2281': ('https://www.cambridgeinternational.org/Images/718206-2027-2029-syllabus.pdf', 'Cambridge 2281 syllabus, 2027 to 2029'),
    'o-level-english-language-1123': ('https://www.cambridgeinternational.org/Images/721416-2027-2028-syllabus.pdf', 'Cambridge 1123 syllabus, 2027 and 2028'),
    'o-level-islamiyat-2058': ('https://www.cambridgeinternational.org/Images/697279-2026-2027-syllabus.pdf', 'Cambridge 2058 syllabus, 2026 and 2027'),
    'o-level-pakistan-studies-2059': ('https://www.cambridgeinternational.org/Images/732849-2027-syllabus.pdf', 'Cambridge 2059 syllabus, 2027'),
    'o-level-physics-5054': ('https://www.cambridgeinternational.org/Images/697324-2026-2028-syllabus.pdf', 'Cambridge 5054 syllabus, 2026 to 2028'),
    'o-level-urdu-3247': ('https://www.cambridgeinternational.org/Images/721463-2027-syllabus.pdf', 'Cambridge 3247 syllabus, 2027'),
}
REVIEWED.update({k: ('the Valeem team', '2 January 2027') + v for k, v in _JAN27.items()})
IN_REVIEW = {
    'a-level-accounting-9706': ('https://www.cambridgeinternational.org/Images/697417-2026-2028-syllabus.pdf', 'Cambridge 9706 syllabus, 2026 to 2028'),
    'a-level-business-9609': ('https://www.cambridgeinternational.org/Images/697371-2026-2028-syllabus.pdf', 'Cambridge 9609 syllabus, 2026 to 2028'),
    'a-level-computer-science-9618': ('https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf', 'Cambridge 9618 syllabus, 2027 to 2029'),
    'edexcel-igcse-biology-4bi1': ('https://qualifications.pearson.com/content/dam/pdf/International%20GCSE/Biology/2017/specification-and-sample-assessments/international-gcse-biology-2017-specification1.pdf', 'Pearson Edexcel 4BI1 specification'),
    'edexcel-igcse-chemistry-4ch1': ('https://qualifications.pearson.com/content/dam/pdf/International%20GCSE/Chemistry/2017/specification-and-sample-assessments/international-gcse-chemistry-2017-specification.pdf', 'Pearson Edexcel 4CH1 specification'),
    'edexcel-igcse-physics-4ph1': ('https://qualifications.pearson.com/content/dam/pdf/International%20GCSE/Physics/2017/specification-and-sample-assessments/international-gcse-physics-2017-specification.pdf', 'Pearson Edexcel 4PH1 specification'),
}  # slug: (syllabus URL, name) for a kit that is live before its review; the page then says so
SHEET_NAME = {k: 'Quick reference sheet' for k in ('o-level-urdu-3247', 'o-level-english-language-1123', 'igcse-english-second-language-0510', 'o-level-islamiyat-2058', 'o-level-pakistan-studies-2059', 'a-level-computer-science-9618')}
# Formula sheet subtitle where the exam gives no list
FS_SUB = {**{k: 'The facts to have at your fingertips' for k in _JAN27}, 'igcse-physics-0625': 'Learn these by heart: the exam expects you to recall them',
          'a-level-accounting-9706': 'Learn these by heart: they are not printed in the exam'}


def inl(s):
    s = re.sub(r'\\([\[\]*_|<>:\\])', r'\1', s)
    s = html.escape(s, quote=False)
    s = re.sub(r'(?<=\d) (?=\d)', '\u00a0', s)
    s = re.sub(r'\^\(([^)]*)\)', r'<sup>\1</sup>', s)
    s = re.sub(r'\s?\((Extended|Higher|A Level|Paper \d)\)', r' <span class="kit-x">\1</span>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    return re.sub(r'(?<![\w*])\*([^*\s][^*]*)\*(?!\*)', r'<i>\1</i>', s)


def ur(s):
    """Right-to-left attributes for text that starts in Urdu."""
    t = re.sub(r'^[\W\d_]+', '', s)
    return ' lang="ur" dir="rtl"' if re.match('[\u0600-\u06ff]', t) else ''


def parts(t, lvl):
    out = re.split(r'^' + '#' * lvl + r' (.+)$', t, flags=re.M)
    return [(out[i].strip(), out[i + 1].strip()) for i in range(1, len(out), 2)]


def rows(t):
    r = [[c.strip() for c in l.strip().strip('|').split(' | ')] for l in t.splitlines() if l.startswith('|')]
    return [[c.strip(' |') for c in x] for x in r[2:]]


def heads(t):
    return [c.strip() for c in next(l for l in t.splitlines() if l.startswith('|')).strip().strip('|').split(' | ')]


def blocks(t):
    o = []
    for b in re.split(r'\n\s*\n', t.strip()):
        if b.startswith('- '):
            o.append('<ul>' + ''.join(f'<li{ur(x[2:])}>{inl(x[2:])}</li>' for x in b.splitlines()) + '</ul>')
        elif b and not b.startswith('|'):
            # an English remark after Urdu text gets its own paragraph
            o += [f'<p{ur(y)}>{inl(y)}</p>' for y in (re.split(r'(?<=[۔؟“*])\s+(?=\(?[A-Z][a-z])', b) if ur(b) else [b])]
    return ''.join(o)


def fold(id_, title, sub, body):
    return f'<details class="kit" id="{id_}"><summary><span><b>{title}</b><small>{sub}</small></span></summary><div class="kit-b">{body}</div></details>'


def has_kit(slug):
    return (slug in REVIEWED or slug in IN_REVIEW) and os.path.exists(f'{HERE}/kits/{slug}.md')


def kit_section(slug, full, code):
    if not has_kit(slug):
        return ''
    ok = slug in REVIEWED
    who, when, src, srcname = REVIEWED[slug] if ok else ('', '') + IN_REVIEW[slug]
    sheet = SHEET_NAME.get(slug, 'Formula sheet')
    told = quote(f'Hello, I found a possible mistake in the {full} {code} study kit: ')
    review = (f'Written by Valeem and reviewed by {who}, {when}. Spotted a mistake? <a href="https://wa.me/923322636574?text={told}" target="_blank" rel="noopener">Tell us on WhatsApp</a>.' if ok else
              f'Written by Valeem and checked against the official syllabus. A subject teacher’s review is in progress. Spotted a mistake? <a href="https://wa.me/923322636574?text={told}" target="_blank" rel="noopener">Tell us on WhatsApp</a>.')
    S = dict(parts(open(f'{HERE}/kits/{slug}.md', encoding='utf-8').read(), 2))
    tier = next((f' {w} work is labelled.' for k, w in (('(Extended)', 'Extended-only'), ('(Higher)', 'Higher-tier'), ('(A Level)', 'A Level-only')) if k in S['Topic tests']), '')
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
        lis = ''.join(f'<li><p{ur(q)}>{inl(q).replace("Calculator. ", "<i>Calculator.</i> ", 1)}</p><details class="kit-a"><summary>Show answer</summary><p{ur(a)}>{inl(a)}</p>'
                      f'<label><input type="checkbox" data-kit="t{i}q{k}" data-t="{i}"> I got this right</label></details></li>' for k, q, a in qs)
        intro = blocks('\n\n'.join(x for x in re.split(r'\n\s*\n', tb) if not x.startswith('|')))
        tp += fold(f'kit-{i}', f'{i}. {inl(name)}', 'Notes and a 10-question test',
                   f'<h4>Smart notes</h4>{blocks(nb)}<h4>Test yourself</h4>{intro}<ol class="kit-q">{lis}</ol>'
                   f'<p class="kit-s" data-score="{i}" aria-live="polite">Your score: <b>0</b> out of 10</p>'
                   f'<p>Stuck on this topic? A teacher can work through it with you, live. <a href="#demo" data-cta="kit-topic">Book a free demo</a></p>')
    fs = ''.join(f'<h4{ur(t)}>{inl(t)}</h4><div class="dates-wrap"{ur(t)}><table class="dates"><thead><tr>' + ''.join(f'<th>{inl(x)}</th>' for x in heads(b)) + '</tr></thead><tbody>'
                 + ''.join(f'<tr><td>{inl(a)}</td><td>{inl(b_)}</td></tr>' for a, b_ in rows(b)) + '</tbody></table></div>' for t, b in parts(S['Formula sheet'], 3))
    return f'''
<section id="study-kit">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Free from Valeem</p>
      <h2>Free {full} {code} Study Kit.</h2>
      <p class="lede">Notes for all {len(notes)} topics, {total} practice questions with worked answers, a syllabus checklist and a {sheet.lower()}.{tier} No sign-up. Your ticks and scores stay on this device.</p>
    </div>
    {fold('kit-exam', 'Exam-day guide', 'Timing, equipment and accuracy', blocks(tips))}
    {fold('kit-list', 'Syllabus checklist', 'Tick off what you can do without notes', chk)}
    {tp}
    {fold('kit-formulas', sheet, FS_SUB.get(slug, 'Given in the exam, and what to learn by heart' if ok else 'The facts to have at your fingertips'), fs)}
    <p class="note">{review} All questions are original. Topics follow the <a href="{src}" rel="noopener">{srcname}</a>.</p>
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


def kit_facts(slug):
    """(topics, questions, reviewed?) for the Free Study Kits page."""
    S = dict(parts(open(f'{HERE}/kits/{slug}.md', encoding='utf-8').read(), 2))
    t = parts(S['Topic tests'], 3)
    return len(t), sum(len(rows(b)) for _, b in t), slug in REVIEWED, [x.split(' ', 1)[1] for x, _ in parts(S['Smart notes'], 3)]


def kit_question(slug, topic, n):
    S = dict(parts(open(f'{HERE}/kits/{slug}.md', encoding='utf-8').read(), 2))
    return rows(parts(S['Topic tests'], 3)[topic - 1][1])[n - 1][1:]
