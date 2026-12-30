"""Build the city tuition pages from the built country pages.

Saudi Arabia: Riyadh, Jeddah, Dammam/Khobar (from online-tuition-saudi-arabia/index.html)
UAE: Dubai, Abu Dhabi, Sharjah (from online-tuition-uae/index.html)

Run after the country pages are built:  python3 tools/build_city_pages.py <repo root>
Each page = the country page + its own title, intro, a city section and city FAQs, so it is useful
on its own rather than a copy. Exam facts, checked 11-12 Dec 2026:
- Saudi: British Council accepts private-candidate registrations at its offices in Riyadh, Jeddah and
  Al Khobar (https://saudiarabia.britishcouncil.org/en/exam/cambridge/dates-costs-locations).
- UAE: British Council UAE registers private candidates online; offices in Abu Dhabi, Dubai and Sharjah;
  Sharjah-registered candidates sit exams in Dubai; IGCSE/A Level private candidates need an NOC; their
  certificates are not endorsed by the MoEY (British Council UAE candidate flyer, Oct/Nov 2026).
"""
import html, json, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
B = 'https://www.valeem.com'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from city_local import LOCAL
UPDATED = '15 December 2026'
_src = open(os.path.join(HERE, 'build_site.py'), encoding='utf-8').read()
_lib = {'__file__': os.path.join(HERE, 'build_site.py')}
exec(_src[:_src.index('# =====================================================================\n# HOMEPAGE')], _lib)
testimonials = _lib['testimonials']

COUNTRIES = {
    'SA': dict(folder='/online-tuition-saudi-arabia/', crumb='Tuition in Saudi Arabia', kicker='Saudi families',
               lead='SAUDI PAGE', faq_h2='Tuition in Saudi Arabia', tz='Saudi time (AST, UTC+3)',
               short='Saudi time', week='after school on Sunday to Thursday or at the weekend',
               bc='https://saudiarabia.britishcouncil.org/en/exam/igcse-school/register/private',
               guide='/online-tuition-saudi-arabia/private-candidate-guide/',
               links={'Riyadh': 'riyadh/', 'Jeddah': 'jeddah/', 'Dammam': 'dammam-khobar/', 'Al Khobar': 'dammam-khobar/'},
               exam_q='Where do private candidates in {n} register for Cambridge exams?',
               exam_a='Private candidates in Saudi Arabia register with the British Council, which accepts registrations at its offices in Riyadh, Jeddah and Al Khobar. Dates, fees and venues change each series, so confirm them with the British Council. Our private candidate guide explains the steps.'),
    'AE': dict(folder='/online-tuition-uae/', crumb='Tuition in the UAE', kicker='UAE families',
               lead='UAE PAGE', faq_h2='Tuition in the UAE', tz='UAE time (GST, UTC+4)',
               short='UAE time', week='after school on weekdays or at the weekend',
               bc='https://www.britishcouncil.ae/en/exam/igcse-school/register/candidates', guide=None,
               links={'Dubai': 'dubai/', 'Abu Dhabi': 'abu-dhabi/', 'Sharjah': 'sharjah/'},
               exam_q='Can students in {n} sit IGCSE or A Level exams as private candidates?',
               exam_a="Yes. The British Council UAE registers private candidates online, with offices in Abu Dhabi, Dubai and Sharjah. Private candidates for IGCSE or A Level must submit a No Objection Certificate (NOC), and the British Council notes that private candidates' certificates are not endorsed by the UAE Ministry of Education and Youth. Check its current candidate information before you register."),
}

CITIES = [
    dict(cc='SA', slug='riyadh', name='Riyadh', area='Riyadh', lead='RIYADH PAGE',
         bc_line='The British Council registers private candidates for Cambridge and Pearson Edexcel exams at its Riyadh office.'),
    dict(cc='SA', slug='jeddah', name='Jeddah', area='Jeddah', lead='JEDDAH PAGE',
         bc_line='The British Council registers private candidates for Cambridge and Pearson Edexcel exams at its Jeddah office.'),
    dict(cc='SA', slug='dammam-khobar', name='Dammam and Al Khobar', area='Dammam, Al Khobar and Dhahran', lead='DAMMAM KHOBAR PAGE',
         bc_line='The British Council registers private candidates for Cambridge and Pearson Edexcel exams at its Al Khobar office, the nearest for families in Dammam and Dhahran.'),
    dict(cc='AE', slug='dubai', name='Dubai', area='Dubai', lead='DUBAI PAGE',
         bc_line='The British Council UAE registers private candidates online and runs exams at its Dubai and Abu Dhabi venues. IGCSE and A Level private candidates need a No Objection Certificate (NOC).'),
    dict(cc='AE', slug='abu-dhabi', name='Abu Dhabi', area='Abu Dhabi and Al Ain', lead='ABU DHABI PAGE',
         bc_line='The British Council UAE registers private candidates online and has an office in Abu Dhabi, one of its two exam venues. IGCSE and A Level private candidates need a No Objection Certificate (NOC).'),
    dict(cc='AE', slug='sharjah', name='Sharjah', area='Sharjah and Ajman', lead='SHARJAH PAGE',
         bc_line='The British Council UAE registers private candidates online and has an office in Sharjah; candidates registered there sit their exams in Dubai. IGCSE and A Level private candidates need a No Objection Certificate (NOC).'),
]

SUBJECTS = [('O Level Mathematics 4024', 'o-level-mathematics-4024'), ('O Level Physics 5054', 'o-level-physics-5054'),
            ('O Level Chemistry 5070', 'o-level-chemistry-5070'), ('IGCSE Mathematics 0580', 'igcse-mathematics-0580'),
            ('A Level Mathematics 9709', 'a-level-mathematics-9709'), ('A Level Chemistry 9701', 'a-level-chemistry-9701'),
            ('A Level Physics 9702', 'a-level-physics-9702'), ('A Level Biology 9700', 'a-level-biology-9700')]


def texts(c, k):
    n = c['name']
    return dict(
        title=f'Online IGCSE, O Level and A Level Tuition in {n} | Valeem',
        desc=f'One-to-one live online tuition for IGCSE, O Level and A Level students in {c["area"]}. Vetted subject teachers, classes in {k["short"]} after school, free demo class.',
        lede=f'One-to-one live classes for students in {c["area"]} with vetted subject teachers, booked after school in {k["tz"]}. Your child learns from home, with no trip to a tuition centre.')


def faqs(c, k):
    n = c['name']
    link = ('private candidate guide', k['guide']) if k['guide'] else None
    return [
        (f'Do you have tutors for students in {n}?',
         f'Yes. Valeem teaches students in {c["area"]} live and one-to-one online, with vetted subject teachers for IGCSE, O Level and A Level, and younger students from Grade 5. Classes are booked in {k["tz"]}, after school or at weekends.', None),
        (k['exam_q'].format(n=n), k['exam_a'], link),
        (f'How do I book a free demo class in {n}?',
         f'Fill in the short form on this page, use the chat, or message us on WhatsApp at +92 332 2636574. A counsellor confirms a time in {k["short"]} and matches a subject teacher for the free demo.', None),
    ]


def faq_html(q, a, link):
    a = html.escape(a)
    if link:
        a = a.replace(html.escape(link[0]), f'<a href="{link[1]}">{html.escape(link[0])}</a>', 1)
    return f'      <details><summary>{html.escape(q)}</summary><div class="a"><p>{a}</p></div></details>\n'


def city_section(c, k):
    n = html.escape(c['name'])
    subs = ' · '.join(f'<a href="/online-tuition/{s}/">{html.escape(t)}</a>' for t, s in SUBJECTS)
    more = (f'<a href="{k["guide"]}">Read our private candidate guide</a> or the <a href="{k["bc"]}" rel="noopener">British Council\'s page</a>.'
            if k['guide'] else f'See the <a href="{k["bc"]}" rel="noopener">British Council UAE registration page</a>.')
    return f'''<section id="city" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Tuition in {n}</p>
      <h2>What Families in {n} Get With Valeem.</h2>
    </div>
    <ul class="ticks" style="grid-template-columns:1fr">
      <li><svg class="icon"><use href="#i-check"/></svg>A teacher matched to your child's board (Cambridge or Pearson Edexcel) and syllabus code, the same teacher every week.</li>
      <li><svg class="icon"><use href="#i-check"/></svg>Classes at home in {html.escape(k["short"])}, {k["week"]}, so there is no evening drive to a tuition centre.</li>
      <li><svg class="icon"><use href="#i-check"/></svg><span>Sitting exams privately? {html.escape(c["bc_line"])} {more}</span></li>
      <li><svg class="icon"><use href="#i-check"/></svg>A free live demo class first, then a monthly plan built around your child's subjects and week.</li>
    </ul>
    <p class="note" style="margin-top:16px;line-height:1.9">Popular subjects with students in {n}: {subs}</p>
    <div class="cta-row" style="margin-top:16px"><a class="btn btn-primary" href="#demo" data-cta="city">Book a Free Demo</a><a class="btn btn-ghost" data-wa="city" href="https://wa.me/923322636574?text=Hello%2C%20I%27m%20interested%20in%20Valeem%27s%20classes.%20I%20would%20like%20to%20book%20a%20free%20demo." target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>WhatsApp Us</a></div>
  </div>
</section>

'''


DROP = ('levels', 'private-candidates', 'quality', 'press')


def local_section(c):
    L = LOCAL[c['slug']]
    n = html.escape(c['name'])
    cards = ''.join(f'<div class="guide-card"><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></div>' for t, d in L['cases'])
    return f'''<section id="local">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Families in {n}</p>
      <h2>{html.escape(L['h2'])}</h2>
      <p class="lede">{html.escape(L['intro'])}</p>
    </div>
    <div class="guide-cards">{cards}</div>
  </div>
</section>

'''


def build(base, c, k):
    s = base
    F = k['folder']
    url = f'{B}{F}{c["slug"]}/'
    n = html.escape(c['name'])
    t = texts(c, k)

    def sub(pat, new, flags=0):
        nonlocal s
        s, cnt = re.subn(pat, lambda m: new, s, count=1, flags=flags)
        assert cnt == 1, pat

    sub(r'<title>.*?</title>', f'<title>{html.escape(t["title"])}</title>')
    sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(t["desc"])}">')
    sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">')
    sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">')
    sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="Online Tuition in {n} | Valeem">')
    sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="One-to-one IGCSE, O Level and A Level classes for students in {n}, in {html.escape(k["short"])}. Free demo.">')
    service = {"@context": "https://schema.org", "@type": "Service", "name": f"Online tuition in {c['name']}", "serviceType": "Online tutoring",
               "description": f"Live one-to-one online tuition for IGCSE, O Level and A Level for students in {c['area']}, in {k['tz']}.",
               "url": url, "provider": {"@type": "EducationalOrganization", "@id": B + "/#org", "name": "Valeem", "url": B + "/"},
               "areaServed": [{"@type": "City", "name": x.strip()} for x in c['area'].replace(' and ', ', ').split(',')]}
    base_faq = json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>', s).group(1))
    fq = faqs(c, k) + LOCAL[c['slug']]['faq']
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in fq]}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": k['crumb'], "item": B + F},
        {"@type": "ListItem", "position": 3, "name": f"Tuition in {c['name']}", "item": url}]}
    blocks = re.findall(r'<script type="application/ld\+json">.*?</script>\n', s)
    assert len(blocks) == 3, len(blocks)
    for old, new in zip(blocks, [service, faq, crumbs]):
        s = s.replace(old, '<script type="application/ld+json">' + json.dumps(new, ensure_ascii=False) + '</script>\n')
    s = s.replace(f'<body data-lead="{k["lead"]}"', f'<body data-lead="{c["lead"]}"')
    sub(re.escape(f'<p class="crumbs"><a href="/">Home</a> / {k["crumb"]}</p>'),
        f'<p class="crumbs"><a href="/">Home</a> / <a href="{F}">{html.escape(k["crumb"])}</a> / {n}</p>')
    sub(re.escape(f'<p class="kicker">Live Online Tuition · {k["kicker"]}</p>'), f'<p class="kicker">{n} · Updated {UPDATED}</p>')
    sub(r'<h1>.*?</h1>', f'<h1>IGCSE, O Level and A Level Tuition in {n}, <em>live and one-to-one.</em></h1>', re.S)
    s, cnt = re.subn(r'(<section class="page-hero">.*?<p class="lede">).*?(</p>)', lambda m: m.group(1) + html.escape(LOCAL[c['slug']]['answer']) + m.group(2), s, count=1, flags=re.S)
    assert cnt == 1
    i = s.index('<section id="levels"')
    s = s[:i] + local_section(c) + city_section(c, k) + s[i:]
    # drop the sections every city page shared word for word with its country page
    for sid in DROP:
        s, cnt = re.subn(r'<section id="' + sid + r'"[^>]*>.*?</section>\s*', '', s, count=1, flags=re.S)
        assert cnt == 1, sid
    # Saudi country page only (Work queue #40, #42): its comparison and class-times sections stay on that page
    for sid in ('choosing', 'class-times'):
        s = re.sub(r'<section id="' + sid + r'"[^>]*>.*?</section>\s*', '', s, count=1, flags=re.S)
    s, cnt = re.subn(r'<section class="fold-wrap[^"]*">.*?</section>\s*', '', s, flags=re.S)
    assert cnt >= 1
    L = LOCAL[c['slug']]
    s, cnt = re.subn(r'<section id="testimonials".*?</section>\n', lambda m: testimonials(keys=L['quotes'], lede=f"From families who learn with Valeem, in {c['name']} and across the region."), s, count=1, flags=re.S)
    assert cnt == 1
    sub(re.escape(f"<h2>{k['faq_h2']}: Your Questions Answered.</h2>"), f"<h2>Tuition in {n}: Your Questions Answered.</h2>")
    s, cnt = re.subn(r'(<section id="faqs".*?<div class="faq">\n).*?(\n    </div>\n  </div>\n</section>)', lambda m: m.group(1) + ''.join(faq_html(*f) for f in fq).rstrip('\n') + m.group(2), s, count=1, flags=re.S)
    assert cnt == 1, 'faq block'
    s = s.replace('src="images/', f'src="{F}images/')
    return s


for cc, k in COUNTRIES.items():
    F = k['folder']
    path = f'{R}{F}index.html'
    base = open(path).read()
    # link the country page's city names to the city pages (build_landing.py does the same)
    for name, slug in k['links'].items():
        base = base.replace(f'<li>{name}</li>', f'<li><a href="{F}{slug}">{name}</a></li>', 1)
    open(path, 'w').write(base)
    for c in [x for x in CITIES if x['cc'] == cc]:
        os.makedirs(f'{R}{F}{c["slug"]}', exist_ok=True)
        open(f'{R}{F}{c["slug"]}/index.html', 'w').write(build(base, c, k))
        print('built', F + c['slug'] + '/')
