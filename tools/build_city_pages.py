"""Build the Saudi city pages (Riyadh, Jeddah, Dammam/Khobar) from the built Saudi Arabia page.

Run after the Saudi page is built:  python3 tools/build_city_pages.py <repo root>
Each page = the Saudi page + its own title, intro, a city section and city FAQs, so it is useful
on its own rather than a copy. Facts used: British Council Saudi Arabia accepts private-candidate
registrations at its offices in Riyadh, Jeddah and Al Khobar
(https://saudiarabia.britishcouncil.org/en/exam/cambridge/dates-costs-locations, checked 11 Dec 2026).
"""
import html, json, os, re, sys

R = sys.argv[1] if len(sys.argv) > 1 else '.'
B = 'https://www.valeem.com'
SA = '/online-tuition-saudi-arabia/'
BC = 'https://saudiarabia.britishcouncil.org/en/exam/igcse-school/register/private'

CITIES = [
    dict(slug='riyadh', name='Riyadh', area='Riyadh', bc='Riyadh', lead='RIYADH PAGE',
         title='Online IGCSE, O Level and A Level Tuition in Riyadh | Valeem',
         desc='One-to-one live online tuition for IGCSE, O Level and A Level students in Riyadh. Vetted subject teachers, classes in Saudi time after school, free demo class.',
         lede='One-to-one live classes for students in Riyadh with vetted subject teachers, booked after school in Saudi time (AST, UTC+3). Your child learns from home, with no trip to a tuition centre.',
         bc_line='The British Council registers private candidates for Cambridge and Pearson Edexcel exams at its Riyadh office.'),
    dict(slug='jeddah', name='Jeddah', area='Jeddah', bc='Jeddah', lead='JEDDAH PAGE',
         title='Online IGCSE, O Level and A Level Tuition in Jeddah | Valeem',
         desc='One-to-one live online tuition for IGCSE, O Level and A Level students in Jeddah. Vetted subject teachers, classes in Saudi time after school, free demo class.',
         lede='One-to-one live classes for students in Jeddah with vetted subject teachers, booked after school in Saudi time (AST, UTC+3). Your child learns from home, with no trip to a tuition centre.',
         bc_line='The British Council registers private candidates for Cambridge and Pearson Edexcel exams at its Jeddah office.'),
    dict(slug='dammam-khobar', name='Dammam and Al Khobar', area='Dammam, Al Khobar and Dhahran', bc='Al Khobar', lead='DAMMAM KHOBAR PAGE',
         title='Online IGCSE, O Level and A Level Tuition in Dammam and Al Khobar | Valeem',
         desc='One-to-one live online tuition for IGCSE, O Level and A Level students in Dammam, Al Khobar and Dhahran. Vetted teachers, classes in Saudi time, free demo class.',
         lede='One-to-one live classes for students in Dammam, Al Khobar and Dhahran with vetted subject teachers, booked after school in Saudi time (AST, UTC+3). Your child learns from home, with no trip to a tuition centre.',
         bc_line='The British Council registers private candidates for Cambridge and Pearson Edexcel exams at its Al Khobar office, the nearest for families in Dammam and Dhahran.'),
]

SUBJECTS = [('O Level Mathematics 4024', 'o-level-mathematics-4024'), ('O Level Physics 5054', 'o-level-physics-5054'),
            ('O Level Chemistry 5070', 'o-level-chemistry-5070'), ('IGCSE Mathematics 0580', 'igcse-mathematics-0580'),
            ('A Level Mathematics 9709', 'a-level-mathematics-9709'), ('A Level Chemistry 9701', 'a-level-chemistry-9701'),
            ('A Level Physics 9702', 'a-level-physics-9702'), ('A Level Biology 9700', 'a-level-biology-9700')]


def faqs(c):
    n = c['name']
    return [
        (f'Do you have tutors for students in {n}?',
         f'Yes. Valeem teaches students in {c["area"]} live and one-to-one online, with vetted subject teachers for IGCSE, O Level and A Level, and younger students from Grade 5. Classes are booked in Saudi time (AST, UTC+3), after school or at weekends.', None),
        (f'Where do private candidates in {n} register for Cambridge exams?',
         f'Private candidates in Saudi Arabia register with the British Council, which accepts registrations at its offices in Riyadh, Jeddah and Al Khobar. Dates, fees and venues change each series, so confirm them with the British Council. Our private candidate guide explains the steps.',
         ('private candidate guide', SA + 'private-candidate-guide/')),
        (f'How do I book a free demo class in {n}?',
         'Fill in the short form on this page, use the chat, or message us on WhatsApp at +92 332 2636574. A counsellor confirms a time in Saudi time and matches a subject teacher for the free demo.', None),
    ]


def faq_html(q, a, link):
    a = html.escape(a)
    if link:
        a = a.replace(html.escape(link[0]), f'<a href="{link[1]}">{html.escape(link[0])}</a>', 1)
    return f'      <details><summary>{html.escape(q)}</summary><div class="a"><p>{a}</p></div></details>\n'


def city_section(c):
    subs = ''.join(f'<li><a href="/online-tuition/{s}/">{html.escape(t)}</a></li>' for t, s in SUBJECTS)
    return f'''<section id="city" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Tuition in {html.escape(c["name"])}</p>
      <h2>What Families in {html.escape(c["name"])} Get With Valeem.</h2>
    </div>
    <ul class="ticks" style="grid-template-columns:1fr">
      <li><svg class="icon"><use href="#i-check"/></svg>A teacher matched to your child's board (Cambridge or Pearson Edexcel) and syllabus code, the same teacher every week.</li>
      <li><svg class="icon"><use href="#i-check"/></svg>Classes at home in Saudi time, after school on Sunday to Thursday or at the weekend, so there is no evening drive to a tuition centre.</li>
      <li><svg class="icon"><use href="#i-check"/></svg>Sitting exams privately? {html.escape(c["bc_line"])} <a href="{SA}private-candidate-guide/">Read our private candidate guide</a> or the <a href="{BC}" rel="noopener">British Council's page</a>.</li>
      <li><svg class="icon"><use href="#i-check"/></svg>A free live demo class first, then a monthly plan built around your child's subjects and week.</li>
    </ul>
    <p class="note" style="margin-top:16px">Popular subjects with students in {html.escape(c["name"])}:</p>
    <ul class="places">{subs}</ul>
    <div class="cta-row" style="margin-top:16px"><a class="btn btn-primary" href="#demo" data-cta="city">Book a Free Demo</a><a class="btn btn-ghost" data-wa="city" href="#" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>WhatsApp Us</a></div>
  </div>
</section>

'''


def build(base, c):
    s = base
    url = f'{B}{SA}{c["slug"]}/'
    n = html.escape(c['name'])
    rep = lambda pat, new, count=1: re.subn(pat, new, s, count=count)
    s, k = rep(r'<title>.*?</title>', f'<title>{html.escape(c["title"])}</title>'); assert k
    s, k = rep(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(c["desc"])}">'); assert k
    s = s.replace(f'<link rel="canonical" href="{B}{SA}">', f'<link rel="canonical" href="{url}">')
    s = s.replace(f'<meta property="og:url" content="{B}{SA}">', f'<meta property="og:url" content="{url}">')
    s, k = rep(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="Online Tuition in {n} | Valeem">'); assert k
    s, k = rep(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="One-to-one IGCSE, O Level and A Level classes for students in {n}, in Saudi time. Free demo.">'); assert k
    # structured data: replace the three JSON-LD blocks
    service = {"@context": "https://schema.org", "@type": "Service", "name": f"Online tuition in {c['name']}", "serviceType": "Online tutoring",
               "description": f"Live one-to-one online tuition for IGCSE, O Level and A Level for students in {c['area']}, Saudi Arabia, in Saudi time.",
               "url": url, "provider": {"@type": "EducationalOrganization", "@id": B + "/#org", "name": "Valeem", "url": B + "/"},
               "areaServed": [{"@type": "City", "name": x.strip()} for x in c['area'].replace(' and ', ', ').split(',')]}
    base_faq = json.loads(re.search(r'<script type="application/ld\+json">(\{"@context": "https://schema.org", "@type": "FAQPage".*?)</script>', s).group(1))
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a, _ in faqs(c)] + base_faq['mainEntity']}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": "Tuition in Saudi Arabia", "item": B + SA},
        {"@type": "ListItem", "position": 3, "name": f"Tuition in {c['name']}", "item": url}]}
    blocks = re.findall(r'<script type="application/ld\+json">.*?</script>\n', s)
    assert len(blocks) == 3, len(blocks)
    for old, new in zip(blocks, [service, faq, crumbs]):
        s = s.replace(old, '<script type="application/ld+json">' + json.dumps(new, ensure_ascii=False) + '</script>\n')
    # body tag, hero
    s = s.replace('<body data-lead="SAUDI PAGE"', f'<body data-lead="{c["lead"]}"')
    s = s.replace('<p class="crumbs"><a href="/">Home</a> / Tuition in Saudi Arabia</p>',
                  f'<p class="crumbs"><a href="/">Home</a> / <a href="{SA}">Tuition in Saudi Arabia</a> / {n}</p>')
    s = s.replace('<p class="kicker">Live Online Tuition · Saudi families</p>', f'<p class="kicker">Live Online Tuition · {n}</p>')
    s, k = rep(r'<h1>.*?</h1>', f'<h1>IGCSE, O Level and A Level Tuition in {n}, <em>live and one-to-one.</em></h1>'); assert k
    s, k = re.subn(r'(<section class="page-hero">.*?<p class="lede">).*?(</p>)', lambda m: m.group(1) + html.escape(c['lede']) + m.group(2), s, count=1, flags=re.S)
    assert k
    # city section after the timings section
    i = s.index('<section id="levels"')
    s = s[:i] + city_section(c) + s[i:]
    # FAQ section: heading + city questions first
    s = s.replace("<h2>Tuition in Saudi Arabia: Your Questions Answered.</h2>", f"<h2>Tuition in {n}: Your Questions Answered.</h2>")
    s = s.replace('    <div class="faq">\n', '    <div class="faq">\n' + ''.join(faq_html(*f) for f in faqs(c)), 1)
    # images live in the Saudi folder
    s = s.replace('src="images/', f'src="{SA}images/')
    return s


base = open(f'{R}{SA}index.html').read()
# Link the Saudi page's city names to the city pages (same change as in build_landing.py)
links = {'Riyadh': 'riyadh/', 'Jeddah': 'jeddah/', 'Dammam': 'dammam-khobar/', 'Al Khobar': 'dammam-khobar/'}
for name, slug in links.items():
    base = base.replace(f'<li>{name}</li>', f'<li><a href="{SA}{slug}">{name}</a></li>', 1)
open(f'{R}{SA}index.html', 'w').write(base)
for c in CITIES:
    os.makedirs(f'{R}{SA}{c["slug"]}', exist_ok=True)
    open(f'{R}{SA}{c["slug"]}/index.html', 'w').write(build(base, c))
print('built', len(CITIES), 'city pages')
