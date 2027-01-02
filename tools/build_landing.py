"""Build subject pages, the Saudi Arabia and UAE pages and the private-candidate guide, reusing the shared parts of build_site.py."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build_site.py')).read()
cut = src.index('# =====================================================================\n# HOMEPAGE')
lib_end = src.index("tq = [", src.index("url = B + '/online-tuition/'"))
# shared parts, plus subj_links() from the Online Tuition block
exec(src[:cut] + src[src.index("url = B + '/online-tuition/'"):lib_end])
R = sys.argv[1]

def absimg(html_, folder):
    return html_.replace('src="images/', f'src="/{folder}/images/')

def write(path, html_):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(html_)

GULF_PILLS = [('i-user', 'One-to-one'), ('i-play', 'Free demo'), ('i-globe', 'Gulf time zones')]
TICK = '<svg class="icon"><use href="#i-check"/></svg>'

# =====================================================================
# SUBJECT PAGES  /online-tuition/<slug>/
def subj_quotes(code):
    first = {'9708': ['dua'], '5070': ['aiza'], '9701': ['aiza'], '0620': ['aiza'], '0455': ['dua']}.get(code, [])
    rest = [k for k in ('aiza', 'zynah', 'jeddah', 'fatima', 'dua', 'ansari') if k not in first]
    return tuple(first + rest)[:3]
# =====================================================================
sys.path.insert(0, HERE)
from subject_detail import DETAIL, ANSWER, UPDATED, UPDATED_FOR
from subject_plan import PLAN, GUIDE_LINKS
from study_kit import kit_section, has_kit
from page_looks import LOOKS
import keyword_pages as KW
from academic import academic, plain, style as ac_style, QUESTIONS


def exam_section(d, full, code):
    rows = ''.join(f'<tr><td>{p}</td><td data-label="Time">{t}</td><td data-label="Marks">{m}</td><td data-label="What it tests">{w}</td></tr>' for p, t, m, w in d['papers'])
    cards = ''.join(f'<div class="guide-card"><h3>{a}</h3><p>{b_}</p></div>' for a, b_ in d['loses'])
    return f'''
<section id="exam" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">The exam</p>
      <h2>How {full} {code} Is Assessed.</h2>
    </div>
    <div class="dates-wrap"><table class="dates stack"><thead><tr><th>Paper</th><th>Time</th><th>Marks</th><th>What it tests</th></tr></thead><tbody>{rows}</tbody></table></div>
    <p class="note">{d['note']} Always check the syllabus for your child's exam year.</p>
    <div class="head" style="margin-top:36px"><h3 class="subj-h" style="margin:0">Where Students Most Often Lose Marks.</h3></div>
    <div class="guide-cards">{cards}</div>
  </div>
</section>
'''


def plan_section(p_, full):
    """How lessons run in this subject: an intro and four steps written for the subject."""
    lis = ''.join(f'<li><b>{t_}</b>{d_}</li>' for t_, d_ in p_['steps'])
    return f'''
<section id="classes">
  <div class="wrap">
    <div class="head"><p class="kicker">How we teach it</p><h2>{p_['h2']}</h2><p class="lede">{p_['intro']}</p></div>
    <ol class="steps-plain">{lis}</ol>
  </div>
</section>
'''


def how_section(name):
    """One short block in place of the long teacher, fee and quality sections, which live on /online-tuition/."""
    return f'''
<section id="how" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">How Valeem works</p><h2>Free Demo, Vetted Teacher, Monthly Plan.</h2>
    <p class="lede">Classes start from $9 per hour. Every teacher passes four checks, and you meet them monthly. <a href="{B}/online-tuition/">See teachers, fees and refunds</a>.</p></div>
    <div class="cta-row"><a class="btn btn-primary" href="#demo" data-cta="how">Book a Free Demo</a></div>
  </div>
</section>
'''


_SUBJ = {x[0]: f'{x[1]} {x[2]} <small>{x[3]}</small>' for x in SUBJECTS}


def related_links(slug):
    return ''.join(f'<li><a href="{B}/online-tuition/{x}/">{_SUBJ[x]}</a></li>' for x in PLAN[slug]['related']) \
        + ''.join(f'<li><a href="{B}{GUIDE_LINKS[g][1]}">{GUIDE_LINKS[g][0]}</a></li>' for g in PLAN[slug]['guides'])


def extra_section(x):
    """Optional subject-only section: (kicker, h2, intro, [(title, text), ...])."""
    k_, h_, i_, cards_ = x
    cards = ''.join(f'<div class="guide-card"><h3>{t_}</h3><p>{d_}</p></div>' for t_, d_ in cards_)
    return f'''
<section id="about-subject">
  <div class="wrap">
    <div class="head"><p class="kicker">{k_}</p><h2>{h_}</h2><p class="lede">{i_}</p></div>
    <div class="guide-cards">{cards}</div>
  </div>
</section>
'''


for slug, lvl, name, code, focus, topics, hard in SUBJECTS:
    full = f'{lvl} {name}'
    url = f'{B}/online-tuition/{slug}/'
    lvl_full = {'Edexcel IGCSE': 'Pearson Edexcel International GCSE', 'O Level': 'Cambridge O Level', 'IGCSE': 'Cambridge IGCSE', 'A Level': 'Cambridge International A Level' if code == '9866' else 'Cambridge International AS & A Level'}[lvl]
    q = [("", list(DETAIL.get(slug, {}).get('faq', [])) + list(PLAN[slug]['faq']) + [
        (f"How much is {full} tuition?", "It starts from $9 per hour, billed as a monthly plan. A counsellor shares the exact fee for your child after the free demo."),
    ])]
    fs, ld = faq(q, title=f'{full} {code}: Your Questions Answered.')
    course = {"@context": "https://schema.org", "@type": "Course", "name": f"{full} {name if False else ''}".strip() + f" {code} online tuition".replace(f'{full}  ', f'{full} '),
              "courseCode": code, "description": f"Live one-to-one online tuition for {lvl_full} {name} ({code}) with a vetted teacher. Free demo, monthly plans.",
              "url": url, "provider": ORG, "educationalLevel": lvl,
              "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "Live one-to-one classes, scheduled by arrangement"},
              "offers": {"@type": "Offer", "category": "Paid", "description": "From $9 per hour, billed monthly; exact plan shared after a free demo class."}}
    course["name"] = f"{full} {code} online tuition"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": "Online Tuition", "item": B + "/online-tuition/"},
        {"@type": "ListItem", "position": 3, "name": f"{full} {code}", "item": url}]}
    cambridge_only = code in ('2059', '0448', '2058', '0493', '3247', '0539', '9866', '0452', '2210', '7081', '7707', '9990', '9699', '9231', '0510', '0417', '0500', '9093')  # no other-board claim
    boards_txt = '' if cambridge_only else f' We also teach {name} for Pearson Edexcel, AQA, OCR and IB.'
    if lvl == 'Edexcel IGCSE': boards_txt = f' We also teach {name} for Cambridge.'
    tlis = '\n'.join(f'        <li>{TICK}{t}</li>' for t in topics)
    prog = 'Online Tuition: A Level' if lvl == 'A Level' else 'Online Tuition: IGCSE or O Level'
    top = page_hero(f'<a href="{B}/online-tuition/">Online Tuition</a> / {full} {code}', f'Syllabus {code} · Updated {UPDATED_FOR.get(slug, UPDATED)}',
        f'{full} {code} Tuition, <em>Live and One-to-One.</em>',
        ANSWER[slug],
        f'<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="{prog}">Book a Free {name.split(' as a ')[0].split(' Language &')[0]} Demo</a>' + ('<a class="btn btn-ghost" href="#study-kit">Free study kit</a>' if has_kit(slug) else '') + WA_BTN,
        GULF_PILLS, 'levels.webp', f'A student smiling at his laptop during a live {name} lesson') + f'''
<section id="syllabus">
  <div class="wrap">
    <div class="head">
      <p class="kicker">What we cover</p>
      <h2>The Full {name} {code} Syllabus.</h2>
    </div>
    <ul class="topics">
{tlis}
    </ul>
    <p class="note">{lvl_full} {code}.{boards_txt}</p>
  </div>
</section>
{exam_section(DETAIL[slug], full, code) if slug in DETAIL else ''}{extra_section(DETAIL[slug]['extra']) if 'extra' in DETAIL.get(slug, {}) else ''}
{kit_section(slug, full, code)}
{plan_section(PLAN[slug], full)}
'''
    if slug in LOOKS or slug in QUESTIONS:
        dt = DETAIL[slug]
        rows_ = ''.join(f'<tr><td>{p}</td><td data-label="Time">{t}</td><td data-label="Marks">{m}</td><td data-label="What it tests">{w}</td></tr>' for p, t, m, w in dt['papers'])
        top = (LOOKS.get(slug) or academic)(dict(slug=slug, name=name, full=full, code=code, detail=dt, plan=PLAN[slug], topics=topics, answer=ANSWER[slug], updated=UPDATED_FOR.get(slug, UPDATED),
            h1=KW.P[slug]['h1'] if slug in KW.P else f'{full} {code} Tuition, Live and One-to-One', crumbs=f'<p class="crumbs"><a href="{B}/">Home</a> / <a href="{B}/online-tuition/">Online Tuition</a> / {full} {code}</p>',
            ctas=f'<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="{prog}">Book a free {name.split(" as a ")[0].split(" Language &")[0]} demo</a>' + ('<a class="btn btn-ghost" href="#study-kit">Free study kit</a>' if has_kit(slug) else '') + WA_BTN,
            table=f'<div class="dates-wrap"><table class="dates stack"><thead><tr><th>Paper</th><th>Time</th><th>Marks</th><th>What it tests</th></tr></thead><tbody>{rows_}</tbody></table></div><p class="note">{dt["note"]} Always check the syllabus for your child\'s exam year.</p>',
            boards=f'{lvl_full} {code}.{boards_txt}', kit=kit_section(slug, full, code)))
        if slug in LOOKS: top = ac_style(slug) + top
    main = top + how_section(name) + testimonials(keys=PLAN[slug]['quotes'], lede='From families who learn with Valeem.') + form_section([], title=f'Book a Free {full} Demo.', lede=f'Tell us where your child needs help in {name}. A counsellor will call to arrange the class.', form_title='Register for a free trial lesson', wash=False) + fs + f'''
<section id="more-subjects" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">Often taken together</p><h2>Related Subjects and Guides.</h2></div>
    <ul class="subj">{related_links(slug)}<li><a href="{B}/online-tuition/">All subjects</a></li></ul>
  </div>
</section>
'''
    main = plain(main)
    h = head(f'{full} {code} Online Tuition | One-to-One Tutor | Valeem',
             f'Live one-to-one {full} ({code}) tuition online with a vetted teacher. Full syllabus, past papers and exam technique. Classes in Pakistan, Saudi and Gulf time zones. Free demo.',
             url, f'{full} {code} Online Tuition | Valeem', f'One-to-one {full} {code} classes with a vetted teacher. Free demo, monthly plans.',
             B + '/online-tuition/images/levels.webp', [course, ld, crumbs])
    wa = f"Hello, I would like a free demo for {full} ({code})."
    html_ = page(h, f' data-lead="SUBJECT {full} {code}" data-wa-text="{esc(wa)}"', 'tuition', main)
    write(f'{R}/online-tuition/{slug}/index.html', absimg(html_, 'online-tuition'))

# =====================================================================
# COUNTRY PAGES  (same URLs as before)
# =====================================================================
COUNTRIES = {
 'SA': dict(folder='online-tuition-saudi-arabia', name='Saudi Arabia', title='Saudi Arabia', the='Saudi Arabia', adj='Saudi', tz='Saudi time (AST, UTC+3)', short='Saudi time',
            week='The Saudi school week runs Sunday to Thursday, with Friday and Saturday as the weekend.',
            cities=['Riyadh', 'Jeddah', 'Dammam', 'Al Khobar', 'Makkah', 'Madinah', 'Taif', 'Jubail', 'Abha', 'Tabuk'],
            stat='70%', statline='of our families live in the Middle East, most of them in Saudi Arabia.',
            pay='Many families pay from a Saudi or Pakistani bank account.',
            schools='international and Pakistani curriculum schools in the Kingdom', lead='SAUDI PAGE'),
 'AE': dict(folder='online-tuition-uae', name='the UAE', title='the UAE', the='the UAE', adj='UAE', tz='UAE time (GST, UTC+4)', short='UAE time',
            week='UAE schools run Monday to Friday, with a shorter Friday, and the weekend on Saturday and Sunday.',
            cities=['Dubai', 'Abu Dhabi', 'Sharjah', 'Ajman', 'Al Ain', 'Ras Al Khaimah', 'Fujairah'],
            stat='70%', statline='of our families live in the Middle East, including many in the UAE.',
            pay='Families pay by monthly invoice, from a UAE or Pakistani bank account.',
            schools='British, international and Pakistani curriculum schools across the Emirates', lead='UAE PAGE'),
}
# Saudi page answer upgrades (Work queue #40, #42; Question bank #1, #12). Valeem data from Ghayas, 30 Dec 2026
# (Needs you #49, #51): free demo is a full class of 45-75 min, booked and confirmed within 24 hours; 400+
# Saudi families served so far (Ghayas: write '400+'); Google rating 4.9 from 38 reviews, checked on Google 30 Dec 2026; classes after school until 9 pm Saudi time, every day incl. Fri/Sat, Ramadan
# timings adjusted; a week's notice to move a class is ideal, a day's notice usually accommodated. No fees.
SA_UPDATED = '30 December 2026'
SA_ANSWER = ("Valeem teaches O Level, IGCSE and A Level one-to-one online for families in Saudi Arabia, most of them Pakistani. "
             "Each teacher is vetted and matched to your child's board and syllabus. Classes run after school until 9 pm Saudi time, "
             "every day. The free demo is a full class of 45 to 75 minutes, booked within 24 hours.")
SA_TIMES_ANSWER = ("Most families in Saudi Arabia book classes after school, and slots run until 9 pm Saudi time. Classes run every day, "
                   "Friday and Saturday included, and timings move to suit families in Ramadan. To change a class, a week's notice is ideal, "
                   "but a day's notice can usually be accommodated.")
_cmp = [
 ('Who the teacher is', "A tutor's own grade or degree in the subject is the first sign they can teach it to exam standard.",
  'Every teacher passes four checks: an application, proof of subject expertise (an A or B grade, or a BSc, MSc or PhD), a one-to-one interview, and onboarding and training.'),
 ('One-to-one or group', 'In a one-to-one class the lesson follows your child\'s gaps, not the pace of a group.',
  'Live one-to-one classes, with small groups when a family asks for one.'),
 ('A trial class', 'Watching a real lesson tells you more than any advert.',
  'A free demo that is a full class of 45 to 75 minutes, booked and confirmed within 24 hours.'),
 ('Class times', 'Classes have to fit after school, homework and family time in Saudi time.',
  'After school until 9 pm Saudi time, every day including Friday and Saturday. Timings are adjusted in Ramadan.'),
 ('Board and syllabus', 'O Level, IGCSE and Edexcel papers differ, even in the same subject.',
  'The teacher is matched to the board and syllabus code your child sits.'),
 ('Progress updates', 'Parents need to hear how things are going before the exam, not after.',
  'A monthly parent-teacher meeting, and a counsellor you can contact.'),
 ('If it is not working', 'A good fit matters more than a famous name.',
  'Valeem replaces the teacher if they are not the right fit.'),
 ('What families say', 'Public reviews from real families tell you more than a tutor\'s own claims.',
  'Rated 4.9 out of 5 from 38 Google reviews (checked 30 December 2026).'),
 ('How fees work', 'Ask how a plan is charged before you start.',
  'A customised monthly plan, charged by the hour of teaching, starting from $9 per hour. A counsellor shares the exact plan after the free demo.'),
]
_cmp_tr = ''.join(f'<tr><td>{a}</td><td data-label="Why it matters">{b_}</td><td data-label="At Valeem">{v}</td></tr>' for a, b_, v in _cmp)
_tz = [('3:00 pm', '5:00 pm', '4:00 pm'), ('4:00 pm', '6:00 pm', '5:00 pm'), ('5:00 pm', '7:00 pm', '6:00 pm'), ('6:00 pm', '8:00 pm', '7:00 pm'),
       ('7:00 pm', '9:00 pm', '8:00 pm'), ('8:00 pm', '10:00 pm', '9:00 pm')]
_tz_tr = ''.join(f'<tr><td>{a}</td><td data-label="Pakistan (PKT)">{p_}</td><td data-label="UAE (GST)">{u}</td></tr>' for a, p_, u in _tz)
SA_SECTIONS = f'''
<section id="choosing" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Choosing an online tutor</p>
      <h2>What to Compare Before You Choose an Online O Level Tutor.</h2>
      <p class="lede">Nine questions to ask any tutor or academy, and how Valeem answers them. 400+ families in Saudi Arabia have studied with Valeem so far, and families rate us 4.9 out of 5 on Google.</p>
      <p class="note">By Muhammad Ghayas Uddin, Co-Founder · Updated {SA_UPDATED}</p>
    </div>
    <div class="dates-wrap"><table class="dates stack"><thead><tr><th>What to check</th><th>Why it matters</th><th>At Valeem</th></tr></thead><tbody>{_cmp_tr}</tbody></table></div>
  </div>
</section>

<section id="class-times">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Class times</p>
      <h2>Class Times in Saudi Time.</h2>
      <p class="lede">{SA_TIMES_ANSWER}</p>
    </div>
    <div class="dates-wrap"><table class="dates stack"><thead><tr><th>Saudi Arabia (AST, UTC+3)</th><th>Pakistan (PKT, UTC+5)</th><th>UAE (GST, UTC+4)</th></tr></thead><tbody>{_tz_tr}</tbody></table></div>
    <p class="note">Pakistan is two hours ahead of Saudi Arabia and the UAE one hour ahead. None of the three changes its clocks for summer, so the gap stays the same all year.</p>
  </div>
</section>
'''.lstrip('\n')

for cc, c in COUNTRIES.items():
    url = f"{B}/{c['folder']}/"
    q = [("", [
        (f"Do you offer online O Level, IGCSE and A Level tuition in {c['the']}?", f"Yes. Valeem teaches students across {c['the']} live and one-to-one online, for IGCSE, O Level and A Level, and younger students from Grade 5. Every teacher has proven subject expertise (an A or B grade, or a relevant degree) and has passed our interview on subject depth and communication."),
        ((f"What time are classes for families in {c['the']}?", f"Every class is booked in {c['tz']}, after school or at weekends. {c['week']}") if cc != 'SA' else
         ("What time are online classes for families in Saudi Arabia, and can they be after school?", "Yes. Most families book after school, and slots run until 9 pm Saudi time. Classes run every day, including Friday and Saturday, and timings are adjusted in Ramadan. Every class is booked in Saudi time, so you never convert.")),
        ("Which subjects do you teach?", "Every subject offered for IGCSE, O Level and A Level, including Mathematics, Additional Mathematics, Physics, Chemistry, Biology, Economics, English Language and Pakistan Studies.", ("Pakistan Studies", B + "/online-tuition/igcse-pakistan-studies-0448/")),
        ("How much does tuition cost?", f"Online tuition starts from $9 per hour, billed monthly. The exact fee depends on the grade, the number of months, classes per week, class length and whether you want a fixed time slot. A counsellor shares your plan after the free demo. {c['pay']}"),
        ("Can my child try a class first?", "Yes. The first class is a free live demo at your time. If the teacher isn't the right fit later, we arrange another."),
    ] + ([("How long is the free demo class?", "It is a full class, 45 to 75 minutes, with the teacher who would teach your child. It is usually booked and confirmed within 24 hours of your request."),
          ("How much notice do I need to give to move a class?", "A week's notice is ideal. If something comes up, a day's notice can usually be accommodated."),
          ("What should I look for in an online O Level tutor in Saudi Arabia?", "Check the teacher's own subject qualification, whether classes are one-to-one, whether there is a free trial, class times in Saudi time, the board they teach and how progress is reported. Our comparison table above sets out how Valeem answers each one.")] if cc == 'SA' else [])
      + ([("Can my child sit O Level or IGCSE exams as a private candidate in Saudi Arabia?", "Yes. In Saudi Arabia, private candidates usually register for Cambridge exams through the British Council. Our private candidate guide explains the steps, and Valeem prepares students for the exams.", ("private candidate guide", B + "/online-tuition-saudi-arabia/private-candidate-guide/"))] if cc == 'SA' else []))]
    fs, ld = faq(q, title=f'Tuition in {c['title']}: Your Questions Answered.')
    service = {"@context": "https://schema.org", "@type": "Service", "name": f"Online tuition in {c['the']}", "serviceType": "Online tutoring",
               "description": f"Live one-to-one online tuition for IGCSE, O Level and A Level for families in {c['the']}, in {c['short']}.",
               "url": url, "provider": ORG, "areaServed": {"@type": "Country", "name": 'Saudi Arabia' if cc == 'SA' else 'United Arab Emirates'}}
    CITY_LINKS = {'Riyadh': '/online-tuition-saudi-arabia/riyadh/', 'Jeddah': '/online-tuition-saudi-arabia/jeddah/',
                  'Dammam': '/online-tuition-saudi-arabia/dammam-khobar/', 'Al Khobar': '/online-tuition-saudi-arabia/dammam-khobar/',
                  'Dubai': '/online-tuition-uae/dubai/', 'Abu Dhabi': '/online-tuition-uae/abu-dhabi/', 'Sharjah': '/online-tuition-uae/sharjah/'}
    cities = ''.join((f'<li><a href="{CITY_LINKS[x]}">{x}</a></li>' if x in CITY_LINKS else f'<li>{x}</li>') for x in c['cities'])
    _pc = {'SA': ('Sitting exams in Saudi Arabia', 'the British Council in Saudi Arabia', '/online-tuition-saudi-arabia/private-candidate-guide/'),
           'AE': ('Sitting exams in the UAE', 'the British Council in the UAE', '/online-tuition-uae/private-candidate-guide/')}[cc]
    guide = f'''
<section id="private-candidates">
  <div class="wrap feat rev">
    <figure class="photo"><img src="images/a-level.webp" alt="A student revising for her exams at home" width="900" height="945" loading="lazy"></figure>
    <div class="head" style="margin-bottom:0">
      <p class="kicker">{_pc[0]}</p>
      <h2>Taking O Levels or IGCSEs as a Private Candidate?</h2>
      <p class="lede">Many of our students sit Cambridge exams privately, through {_pc[1]}. We prepare them for the syllabus and the exam, and help families plan the timeline. Registration for May/June 2027 closes in February.</p>
      <div class="cta-row"><a class="btn btn-ghost" href="{B}{_pc[2]}">Read the Private Candidate Guide</a> <a class="btn btn-ghost" href="{B}/private-candidate-programme/">Private Candidate Programme</a></div>
    </div>
  </div>
</section>
'''
    main = page_hero(f'Tuition in {c["the"]}', f'Online Tuition · {c["adj"]} families', f'O Level, IGCSE and A Level Tuition in {c['title']}, <em>in {c["short"]}.</em>',
        (SA_ANSWER if cc == 'SA' else f"One-to-one live classes with vetted teachers, scheduled after school in {c['tz']}."),
        '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
        [('i-user', 'One-to-one'), ('i-play', 'Free demo'), ('i-clock', c['short'])], 'hero.webp', 'A student giving a thumbs up beside her laptop during an online class') + f'''
{SA_SECTIONS if cc == 'SA' else ''}<section id="timings" class="gulf">
  <div class="wrap feat">
    <figure class="photo"><img src="images/o-level.webp" alt="A student in an online class at home in the evening" width="900" height="945" loading="lazy"></figure>
    <div class="head" style="margin-bottom:0">
      <p class="kicker">Built for families in {c['the']}</p>
      <h2>Classes That Fit Your Child's School Week.</h2>
      <div class="stat-big"><b>{c['stat']}</b><span>{c['statline']}</span></div>
      <ul class="ticks" style="grid-template-columns:1fr;margin-top:8px">
        <li>{TICK}Every class booked in {c['tz']}, so you never convert times</li>
        <li>{TICK}{c['week']}</li>
        <li>{TICK}Teachers who know the boards used by {c['schools']}</li>
        <li>{TICK}{c['pay']}</li>
      </ul>
      <ul class="places">{cities}<li>and everywhere else in {c['the']}</li></ul>
    </div>
  </div>
</section>

<section id="levels" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Levels we teach</p>
      <h2>From Grade 5 to A Level.</h2>
      {boards_strip()}
    </div>
    <ol class="ladder light" aria-label="Online tuition levels">
      <li><span class="ic"><svg class="icon"><use href="#i-book"/></svg></span><i>Grades 5–7</i><b>Strong Basics</b><span>English, Maths and homework support.</span></li>
      <li><span class="ic"><svg class="icon"><use href="#i-compass"/></svg></span><i>Grade 8</i><b>Getting Ready</b><span>Foundations for IGCSE and O Level subjects.</span></li>
      <li><span class="ic"><svg class="icon"><use href="#i-cap"/></svg></span><i>Grades 9–11</i><b>IGCSE &amp; O Level</b><span>Full syllabus, past papers and exam technique.</span><span class="core">Most popular</span></li>
      <li><span class="ic"><svg class="icon"><use href="#i-route"/></svg></span><i>AS &amp; A2</i><b>A Level</b><span>Subject specialists for the step up.</span></li>
    </ol>
  </div>
</section>

<section id="subjects">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Popular subjects</p>
      <h2>Find Your Subject and Syllabus Code.</h2>
      <p class="lede">We teach every IGCSE, O Level and A Level subject. These are the ones families in {c['the']} ask for most.</p>
    </div>
{subj_links()}
    {'<p class="note">Looking for maths? See our <a href="' + B + '/online-tuition-uae/maths-tutor/">maths tutor page for the UAE</a>.</p>' if cc == 'AE' else ''}
  </div>
</section>
''' + guide + vet_section(title='Every Teacher Passes Four Checks.') + fees_section() + f'''
<section id="process">
  <div class="wrap feat">
    <figure class="photo"><img src="images/homeschool.webp" alt="A mother and her son following a live class on a laptop" width="1000" height="1075" loading="lazy"></figure>
    <div>
      <div class="head" style="margin-bottom:24px">
        <p class="kicker">How to start</p>
        <h2>From Free Demo to Monthly Plan.</h2>
      </div>
      {timeline()}
    </div>
  </div>
</section>

''' + testimonials(keys=T_KSA if cc == 'SA' else T_UAE, title=('What Families in Saudi Arabia Say.' if cc == 'SA' else 'What Families in the Gulf Say.'), lede=('From families and students in Riyadh, Jeddah, Dammam and across the Kingdom.' if cc == 'SA' else 'From parents and students in the UAE, Oman and Saudi Arabia.')) + form_section([], title='Book a Free Demo Class.', lede=f'Tell us what your child needs. A counsellor will call you to arrange a free demo in {c["short"]}.', form_title='Register for a free trial lesson', wash=True) + fs
    h = head(f'Online O Level, IGCSE and A Level Tuition in {c['title']} | Valeem',
             f'Live one-to-one online tuition for O Level, IGCSE and A Level for families in {c["the"]}. Vetted teachers, classes in {c["short"]}, free demo, monthly plans.',
             url, f'Online Tuition in {c["the"]} | Valeem', f'One-to-one IGCSE, O Level and A Level classes in {c["short"]}. Free demo.',
             url + 'images/share.jpg', [service, ld, crumbs_ld(f'Tuition in {c["the"]}', url)])
    main = main.replace('<section id="testimonials">', quality_section() + press_strip(wash=True) + '<section id="testimonials">', 1)
    html_ = page(h, f' data-lead="{c["lead"]}" data-country="{cc}"', 'tuition', main, folds=('teachers', 'fees', 'process'))
    write(f"{R}/{c['folder']}/index.html", html_)

# =====================================================================
# AD LANDING PAGE  /online-tuition-saudi-arabia/free-demo/  (Meta ads; short, form on the first screen)
# =====================================================================
url = f'{B}/online-tuition-saudi-arabia/free-demo/'
LP_WA = 'https://wa.me/923322636574?text=' + 'Hello%2C%20I%27m%20in%20Saudi%20Arabia%20and%20would%20like%20to%20book%20a%20free%20demo%20class%20with%20Valeem.'
lp_q = [("", [
    ("What does the free demo include?", "A live one-to-one class with a teacher for your child's subject and level, at a time that suits you in Saudi time. There is no charge and no obligation to continue."),
    ("When are classes for families in Saudi Arabia?", "Every class is booked in Saudi time (AST, UTC+3), after school or at weekends. The Saudi school week runs Sunday to Thursday, with Friday and Saturday as the weekend."),
    ("Which levels and subjects do you teach?", "Grade 5 to A Level, including IGCSE and O Level, for Cambridge and Edexcel. Every subject, including Mathematics, Physics, Chemistry, Biology, Economics, English, Urdu and Islamiyat."),
    ("How much does tuition cost?", "Online tuition starts from $9 per hour, billed monthly. The exact fee depends on the grade, the number of classes a week and class length. A counsellor shares it after the free demo, once we know what your child needs."),
    ("What happens after I fill in the form?", "A Valeem counsellor messages you on WhatsApp, usually within the next working hour, to understand what your child needs and fix a time for the demo."),
])]
lp_fs, lp_ld = faq(lp_q, title='Before You Book: Common Questions.', wash=False)
main = f"""<section class="page-hero lp-hero">
  <div class="wrap start-grid">
    <div class="lp-copy">
      <p class="crumbs"><a href="{B}/">Home</a> / <a href="{B}/online-tuition-saudi-arabia/">Tuition in Saudi Arabia</a> / Free demo</p>
      <p class="kicker">For families in Saudi Arabia</p>
      <h1>Book a Free One-to-One Demo Class, <em>in Saudi Time.</em></h1>
      <p class="lede">IGCSE, O Level and A Level, Grade 5 upwards. Tell us your child's grade and subject, and a counsellor will arrange a live demo with a suitable teacher.</p>
      <ul class="ticks lp-ticks">
        <li>{TICK}650+ teachers, each passing four checks before they teach</li>
        <li>{TICK}Classes after school and at weekends, in Saudi time</li>
        <li>{TICK}Teaching online since 2019; most of our families are in the Gulf</li>
      </ul>
      <p class="lp-or">Prefer to chat? <a class="btn btn-ghost" data-wa="lp-hero" href="{LP_WA}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>Ask on WhatsApp</a></p>
    </div>
    <div class="form-card embed" id="demo">
      <iframe data-infinity="short" src="https://app.startinfinity.com/form/{INF_STUDENT}" title="Book a free demo class" class="inf inf-short"></iframe>
      <p class="form-alt">Form not loading? <a href="https://app.startinfinity.com/form/{INF_STUDENT}" target="_blank" rel="noopener" data-cta="infinity-open">Open it in a new tab</a> or <a data-wa="lp-form" href="{LP_WA}" target="_blank" rel="noopener">WhatsApp us</a>.</p>
    </div>
  </div>
</section>

<section id="process" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">How it works</p>
      <h2>From Free Demo to Regular Classes.</h2>
    </div>
    {timeline()}
  </div>
</section>
""" + testimonials(keys=T_KSA, title='What Families in Saudi Arabia Say.', lede='From families and students in Riyadh, Jeddah, Dammam and across the Kingdom.') + vet_section(title='Every Teacher Passes Four Checks.', foot=False) + lp_fs + f"""
<section class="wash">
  <div class="wrap" style="text-align:center">
    <div class="head" style="margin:0 auto">
      <h2>Ready for Your Free Demo?</h2>
      <p class="lede">It takes about a minute. Or message a counsellor on WhatsApp.</p>
    </div>
    <div class="cta-row" style="justify-content:center"><a class="btn btn-primary" href="#demo" data-cta="lp-bottom">Book a Free Demo</a> <a class="btn btn-ghost" data-wa="lp-bottom" href="{LP_WA}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>WhatsApp Us</a></div>
    <p style="margin-top:18px"><a href="{B}/online-tuition-saudi-arabia/">More about tuition for families in Saudi Arabia</a></p>
  </div>
</section>
"""
svc = {"@context": "https://schema.org", "@type": "Service", "name": "Free online demo class for families in Saudi Arabia", "serviceType": "Online tutoring",
       "description": "A free live one-to-one demo class for IGCSE, O Level and A Level students in Saudi Arabia, in Saudi time.",
       "url": url, "provider": ORG, "areaServed": {"@type": "Country", "name": "Saudi Arabia"}}
h = head('Free O Level, IGCSE & A Level Demo Class in Saudi Arabia | Valeem',
         'Book a free one-to-one online demo class for IGCSE, O Level or A Level in Saudi time. Vetted teachers, classes after school and at weekends.',
         url, 'Free Demo Class for Families in Saudi Arabia | Valeem', 'A free live one-to-one class in Saudi time, with a vetted teacher.',
         B + '/online-tuition-saudi-arabia/images/share.jpg', [svc, lp_ld, crumbs_ld('Free demo class', url)])
LP_CSS = ('<style>.lp-hero{padding-top:28px}.lp-hero h1{font-size:clamp(1.7rem,4.6vw,2.6rem);margin:6px 0 10px}'
          '.lp-ticks{grid-template-columns:1fr;margin:14px 0 0}.lp-or{margin-top:16px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;color:var(--muted)}'
          '.lp-hero .crumbs{margin-bottom:10px}'
          '@media (max-width:900px){.lp-chat .lp-or{display:flex!important;margin-top:12px}.lp-hero{padding-top:16px}.lp-hero .start-grid{gap:18px}.lp-hero .lede{font-size:.98rem;margin-bottom:0}.lp-ticks{margin-top:10px}.lp-ticks li{font-size:.93rem}.lp-ticks li:nth-child(3),.lp-or,.lp-hero .crumbs{display:none}}</style>')
html_ = page(h, ' data-lead="SAUDI AD PAGE" data-country="SA" data-wa-text="Hello, I\'m in Saudi Arabia and would like to book a free demo class with Valeem."', 'tuition', main)
html_ = html_.replace('</head>', LP_CSS + '\n</head>', 1)
# ?via=chat (the WhatsApp-route ad): show the WhatsApp button above the form on phones too
html_ = html_.replace('</head>', '<script>if(/[?&]via=chat/.test(location.search))document.documentElement.classList.add("lp-chat")</script>\n</head>', 1)
write(f'{R}/online-tuition-saudi-arabia/free-demo/index.html', absimg(html_, 'online-tuition-saudi-arabia'))
print('built Saudi free-demo landing page')

exec(open(os.path.join(HERE, 'guides_block.py')).read())
exec(open(os.path.join(HERE, 'maths_uae.py')).read())
exec(open(os.path.join(HERE, 'tuition_hub.py')).read())
exec(open(os.path.join(HERE, 'kits_hub.py')).read())


# =====================================================================
# IN THE NEWS  /in-the-news/
# =====================================================================
url = f'{B}/in-the-news/'
cards = '\n'.join(f'      <li><a href="{u}" target="_blank" rel="noopener"><span class="src">{o}<time>{d}</time></span><h3>{esc(t)}</h3><p>{esc(x)}</p><span class="go">Read on {o} <svg class="icon"><use href="#i-ext"/></svg></span></a></li>' for o, d, t, x, u in PRESS)
main = page_hero('Valeem in the news', 'Press and recognition', 'Valeem <em>in the News.</em>',
    'Funding, LEAP 2023 in Riyadh, and our time at IBA Karachi’s Center for Entrepreneurial Development. Here is what has been written about Valeem.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
    [('i-award', 'Pre-seed funded'), ('i-globe', 'LEAP 2023, Riyadh'), ('i-cap', 'Incubated at IBA')], 'iba-visit-1.webp',
    'Valeem at a networking session at IBA Karachi’s Center for Entrepreneurial Development') + f'''
<section id="coverage">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Coverage</p>
      <h2>Articles About Valeem.</h2>
      <p class="lede">Each link opens the original article on the publisher’s website.</p>
    </div>
    <ul class="news">
{cards}
    </ul>
  </div>
</section>

<section id="iba-visit" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">January 2024 · IBA Karachi</p>
      <h2>Meeting the US Ambassador at IBA.</h2>
      <p class="lede">Valeem was among the startups that met US Ambassador Donald Blome during his visit to IBA’s Center for Entrepreneurial Development, <a href="https://www.dawn.com/news/1808328" target="_blank" rel="noopener">reported by Dawn</a>.</p>
    </div>
    <figure class="event-photos">
      <img src="images/iba-visit-2.webp" alt="Networking session at IBA Karachi’s Center for Entrepreneurial Development" width="1400" height="947" loading="lazy">
      <img src="images/iba-visit-1.webp" alt="Startup founders and guests in discussion at IBA Karachi" width="1400" height="928" loading="lazy">
    </figure>
  </div>
</section>

''' + testimonials() + form_section([], title='Book a Free Demo Class.', lede='Tell us what your child needs. A counsellor will call you to arrange a free demo at your time.', form_title='Register for a free trial lesson', wash=True)
coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Valeem in the news", "url": url, "about": ORG,
        "hasPart": [{"@type": "NewsArticle", "headline": t, "url": u, "publisher": {"@type": "Organization", "name": o}} for o, d, t, x, u in PRESS]}
h = head('Valeem in the News | Press Coverage and Recognition', 'Press coverage of Valeem: pre-seed funding, LEAP 2023 in Riyadh, IBA Karachi incubation and the US Ambassador’s visit to IBA’s Center for Entrepreneurial Development.',
         url, 'Valeem in the News', 'Funding, LEAP 2023 and IBA Karachi: what has been written about Valeem.', url + 'images/share.jpg', [coll, crumbs_ld('Valeem in the news', url)])
write(f'{R}/in-the-news/index.html', page(h, ' data-lead="PRESS PAGE"', '', main))
print('built', len(SUBJECTS), 'subject pages, 2 country pages, 1 guide, press page')

# =====================================================================
# ABOUT  /about/
# =====================================================================
url = f'{B}/about/'
FOUNDERS = [
  ('Ali Rehan', 'Co-Founder and Chief Executive Officer', 'Holds a BBA and an MBA from IBA Karachi and has seven years of teaching experience. He has set up and run online campuses for more than 30,000 students for partner institutions.', '', 'ali-rehan'),
  ('Muhammad Ghayas Uddin', 'Co-Founder', 'Holds a BBA and an MBA from IBA Karachi and has taught since 2010, including as a visiting university lecturer. Before Valeem he was National Sales Manager at Philips and led marketing communications at Dawlance.', 'https://www.linkedin.com/in/mghayas', 'ghayas-uddin'),
  ('Muhammad Shoaib Jamil', 'Co-Founder and Chief Technology Officer', 'Has spent 17 years building software and setting up engineering teams in the UK, the UAE and Pakistan. He holds an MS in Software Engineering from SZABIST and a BCIT from NED University.', '', 'shoaib-jamil'),
]
TEAM = [
  ('Anisa Saba Abbasi', 'Programme Head, Homeschool Pathways', 'Leads the Homeschool Pathways programme and its academic planning.'),
  ('Mariam Bashir', 'Academic Counsellor', 'Guides parents from the first message to the free demo and the right teacher.'),
  ('Qarba Shariq', 'Academic Counsellor', 'Works with parents on subjects, schedules and progress.'),
  ('Bilal', 'Teacher Coordination', 'Recruits, onboards and coordinates Valeem’s teachers.'),
  ('Faizan', 'Technology', 'Keeps the learning platform and classes running smoothly.'),
  ('Urooj Siddiqui', 'Marketing', 'Looks after Valeem’s content and how families find us.'),
]
def _ini(n): 
    p = n.split(); return (p[0][0] + (p[1][0] if len(p) > 1 else '')).upper()
fcards = '\n'.join(f'      <article class="card person"><img class="face" src="/about/images/{p}.webp" alt="{n}, {r} of Valeem" width="480" height="480" loading="lazy"><h3>{n}</h3><p class="role">{r}</p><p>{b}</p>' + (f'<a class="more" href="{l}" target="_blank" rel="noopener">LinkedIn profile</a>' if l else '') + '</article>' for n, r, b, l, p in FOUNDERS)
tcards = '\n'.join(f'      <article class="card person"><span class="ini" aria-hidden="true">{_ini(n)}</span><h3>{n}</h3><p class="role">{r}</p><p>{b}</p></article>' for n, r, b in TEAM)
FACTS = [
  ('What Valeem is', 'An online education company that teaches live, one-to-one and in small groups.'),
  ('Founded', 'Late 2018 in Karachi, Pakistan. Teaching live online since 2019.'),
  ('Programmes', f'<a href="{B}/online-tuition/">Online Tuition</a> for IGCSE, O Level and A Level, <a href="{B}/skills-courses/">Skills &amp; Courses</a>, and <a href="{B}/homeschool-pathways/">Homeschool Pathways</a>.'),
  ('Teachers', '650+ vetted educators. Each one passes four checks before teaching.'),
  ('Students', 'Families in 14+ countries. About 70% live in the Middle East and about half are in Saudi Arabia. Most are Pakistani families living abroad; the rest are in Pakistan.'),
  ('How classes run', 'Live online, at the family’s local time, with a free demo class first.'),
  ('Fees', 'A monthly plan based on level, classes per week and class length. A counsellor shares it after the free demo.'),
  ('Company', 'Valeem is operated by E-Resource Center (Pvt) Ltd, Pakistan.'),
  ('Contact', '<a href="mailto:contact@valeem.com">contact@valeem.com</a>, phone and WhatsApp +92 332 2636574.'),
]
frows = '\n'.join(f'      <div class="fact"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in FACTS)
main = page_hero('About Valeem', 'About us', 'Good Teachers, <em>Reachable From Any Home.</em>',
    'Valeem is an online education company from Karachi. Since 2019 our 650+ vetted teachers have taught students in 14+ countries, live and one-to-one. Most of our families are Pakistanis living in Saudi Arabia and the Gulf.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero">Book a Free Demo</a>' + WA_BTN,
    [('i-users', '650+ educators'), ('i-globe', '14+ countries'), ('i-award', 'Teaching since 2019')], 'about.webp',
    'A Valeem teacher and student in a live online class') + f'''
<section id="story">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Our story</p>
      <h2>Why We Started Valeem.</h2>
      <p class="lede">Three co-founders, all teachers at some point in their careers, started Valeem in late 2018 with one idea: a child’s teacher should not depend on the city the family lives in. A Pakistani family in Riyadh, Jeddah or Dubai should be able to reach the same strong O Level and A Level teachers as a family in Karachi.</p>
      <p class="lede">Today Valeem teaches IGCSE, O Level and A Level subjects, skills such as coding and IELTS, and a full Homeschool Pathways programme. Every family starts with a free demo class and a counsellor who stays with them.</p>
    </div>
  </div>
</section>

<section id="founders" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Founders</p>
      <h2>The People Who Started Valeem.</h2>
    </div>
    <div class="cards">
{fcards}
    </div>
  </div>
</section>

<section id="team">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Our team</p>
      <h2>The People You Will Talk To.</h2>
      <p class="lede">Counsellors, coordinators and specialists who work with parents, students and teachers every day.</p>
    </div>
    <div class="cards">
{tcards}
    </div>
    <div class="cta-row"><a class="btn btn-ghost" href="{B}/our-teachers/">Meet some of our teachers</a></div>
  </div>
</section>

<section id="facts" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Valeem at a glance</p>
      <h2>Key Facts About Valeem.</h2>
    </div>
    <dl class="facts">
{frows}
    </dl>
  </div>
</section>

''' + vet_section() + press_strip() + testimonials(wash=True) + form_section([], title='Book a Free Demo Class.', lede='Tell us what your child needs. A counsellor will call you to arrange a free demo at your time.', form_title='Register for a free trial lesson')
org_full = {"@context": "https://schema.org", "@type": "EducationalOrganization", "@id": B + "/#org", "name": "Valeem", "legalName": "E-Resource Center (Pvt) Ltd", "url": B + "/",
  "foundingDate": "2018", "foundingLocation": {"@type": "Place", "name": "Karachi, Pakistan"}, "email": "contact@valeem.com", "telephone": "+923322636574",
  "numberOfEmployees": {"@type": "QuantitativeValue", "value": 16},
  "founder": [{"@type": "Person", "name": n, "jobTitle": r, **({"sameAs": [l]} if l else {})} for n, r, b, l, p in FOUNDERS],
  "employee": [{"@type": "Person", "name": n, "jobTitle": r} for n, r, b in TEAM if ' ' in n],
  "sameAs": ["https://www.facebook.com/studyatvaleem", "https://www.instagram.com/valeemonline", "https://www.youtube.com/@ValeemOnline", "https://www.linkedin.com/company/valeem-online/", "https://www.trustpilot.com/review/valeem.com", "https://maps.google.com/?cid=5627347621402101272"]}
aboutpg = {"@context": "https://schema.org", "@type": "AboutPage", "name": "About Valeem", "url": url, "mainEntity": {"@id": B + "/#org"}}
h = head('About Valeem | Founders, Team and Key Facts', 'Valeem is an online education company from Karachi: 650+ vetted teachers, students in 14+ countries, live one-to-one classes since 2019. Meet the founders and team.',
         url, 'About Valeem', 'The founders, the team and the key facts about Valeem.', B + '/new-home/images/share.jpg', [org_full, aboutpg, crumbs_ld('About Valeem', url)])
h = h.replace('</style>', '.person .face{width:104px;height:104px;border-radius:50%;object-fit:cover;border:3px solid var(--wash)}.person .ini{width:52px;height:52px;border-radius:50%;background:var(--plum);color:#fff;display:grid;place-items:center;font:700 1.05rem/1 var(--display)}.person .role{color:var(--plum-deep);font-weight:600;font-size:.95rem}.facts{margin:24px 0 0;display:grid;gap:0;border-top:1px solid var(--line)}.fact{display:grid;grid-template-columns:200px 1fr;gap:18px;padding:14px 0;border-bottom:1px solid var(--line)}.fact dt{font-weight:700;color:var(--plum-deep)}.fact dd{margin:0;color:var(--muted)}@media (max-width:600px){.fact{grid-template-columns:1fr;gap:4px}}</style>', 1)
write(f'{R}/about/index.html', absimg(page(h, ' data-lead="ABOUT PAGE"', 'about', main), 'new-home'))
print('built about page')


# =====================================================================
# CONTACT, PRIVACY, TERMS
# =====================================================================
PROSE_CSS = '.prose{max-width:760px}.prose h2{font:700 1.35rem/1.3 var(--display);color:var(--plum-deep);margin:34px 0 10px}.prose p,.prose li{color:var(--ink);font-size:1.02rem;line-height:1.7}.prose ul{padding-left:22px;margin:8px 0 0}.prose li{margin:6px 0}.prose .upd{color:var(--muted);font-size:.92rem}.prose a{color:var(--plum);font-weight:600}'
def prose_page(slug, crumb, h1, lede, updated, sections, title, desc, lead):
    url = f'{B}/{slug}/'
    body = ''
    for h, items in sections:
        body += f'      <h2>{h}</h2>\n'
        for it in items:
            if isinstance(it, list): body += '      <ul>\n' + ''.join(f'        <li>{x}</li>\n' for x in it) + '      </ul>\n'
            else: body += f'      <p>{it}</p>\n'
    main = f'''<section class="page-hero" style="padding-bottom:8px">
  <div class="wrap">
    <p class="crumbs"><a href="{B}/">Home</a> / {crumb}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>
<section style="padding-top:8px">
  <div class="wrap">
    <div class="prose">
      <p class="upd">Last updated: {updated}</p>
{body}    </div>
  </div>
</section>
''' + form_section([], title='Talk to a Counsellor.', lede='Questions about this page or about joining Valeem? Send us a message and a counsellor will call you.', form_title='Register for a free trial lesson', wash=True)
    pg = {"@context": "https://schema.org", "@type": "WebPage", "name": crumb, "url": url, "dateModified": "2026-12-13", "publisher": {"@id": B + "/#org"}}
    h = head(title, desc, url, crumb + ' | Valeem', desc, B + '/new-home/images/share.jpg', [pg, crumbs_ld(crumb, url)])
    h = h.replace('</style>', PROSE_CSS + '</style>', 1)
    write(f'{R}/{slug}/index.html', absimg(page(h, f' data-lead="{lead}"', '', main), 'new-home'))

MAIL = '<a href="mailto:contact@valeem.com">contact@valeem.com</a>'
prose_page('privacy', 'Privacy Policy', 'Privacy Policy', 'What we collect when you use valeem.com or learn with Valeem, why we collect it, and the choices you have.', '13 December 2026', [
  ('Who we are', ['Valeem is an online education service operated by E-Resource Center (Pvt) Ltd, Pakistan. This policy covers valeem.com, our learning platform and the ways you contact us.']),
  ('What we collect', ['We collect only what we need to arrange and run classes:', [
    '<b>Details you give us.</b> The parent’s or student’s name, phone or WhatsApp number, email address, city and country, the student’s grade and subjects, and anything you write in a form, a chat or a message.',
    '<b>Learning records.</b> Class schedules, attendance, progress notes and work shared on the learning platform.',
    '<b>Payment records.</b> Invoices and the fact that a payment was made. We do not store bank or card details on this website.',
    '<b>Usage data.</b> Pages visited, the date and time of a visit, the device and browser type, an approximate location from the IP address, and the site or advert that brought you here.']]),
  ('How we use it', [[
    'To contact you about your enquiry and arrange a free demo class.',
    'To match the student with a suitable teacher and run the classes.',
    'To send invoices, progress updates and service messages.',
    'To understand which pages and adverts are useful, so we can improve them.',
    'To keep our platform and classes safe.'],
    'We do not sell personal information.']),
  ('Children and students', ['Most of our students are under 18. We ask a parent or guardian to make the enquiry and to agree to the classes. We use a student’s details only to teach them and to report progress to their parent or guardian. Photographs or results of a student are published only with the family’s permission.']),
  ('Cookies and analytics', ['We use cookies and similar tools, including Google Analytics and the Meta Pixel, to measure visits and the results of our advertising. You can block or delete cookies in your browser settings. The site will still work, though some features may not.']),
  ('Who we share it with', ['We share information only with people and services that help us run Valeem:', [
    'The teacher and counsellor assigned to the student.',
    'Service providers we use for forms, messaging, hosting, analytics and payments. They may use the information only to provide that service to us.',
    'Authorities, when the law requires it.']]),
  ('How long we keep it', ['We keep enquiry details while we are in contact with you, and student records for as long as the student learns with us and for a reasonable period afterwards. You can ask us to delete your details at any time.']),
  ('Security', ['We use reasonable technical and organisational measures to protect personal information. No method of storing or sending data is completely secure, so we cannot promise absolute security.']),
  ('Your choices', [f'You can ask to see, correct or delete the personal information we hold about you or your child, or ask us to stop contacting you. Write to {MAIL} and we will respond.']),
  ('Links to other sites', ['Our site links to other websites, such as news articles and exam boards. We are not responsible for their content or their privacy practices.']),
  ('Changes to this policy', ['When we change this policy we will post the new version on this page and update the date at the top.']),
  ('Contact us', [f'Email {MAIL}, or call or WhatsApp +92 332 2636574.']),
], 'Privacy Policy | Valeem', 'How Valeem collects, uses and protects personal information from parents and students, and how to ask for your details to be corrected or deleted.', 'PRIVACY PAGE')

prose_page('terms', 'Terms and Conditions', 'Terms and Conditions', 'The plain-language terms for using valeem.com and for learning with Valeem.', '13 December 2026', [
  ('About these terms', ['Valeem is operated by E-Resource Center (Pvt) Ltd, Pakistan. By using valeem.com, booking a demo or enrolling in classes, you agree to these terms. If the student is under 18, a parent or guardian agrees on their behalf.']),
  ('What Valeem provides', ['Valeem provides live online teaching: one-to-one tuition, skills courses and the Homeschool Pathways programme. Valeem is not a school, a Cambridge or Pearson centre, or an examination centre. Exam registration is done by the family with the exam board or its local partner, and we are glad to guide you through it.']),
  ('Free demo class', ['Every programme starts with a free live demo class, arranged at a time that suits the family. There is no obligation to enrol after the demo.']),
  ('Teachers', ['Every teacher passes four checks before teaching: an application, proof of subject expertise, an interview, and onboarding and training. We match a teacher to the student’s level, subject and schedule.']),
  ('Fees and payment', [[
    'Tuition is a monthly plan. The fee depends on the level, the number of classes each week, the length of each class and whether you want a fixed time slot.',
    'Your counsellor shares the plan and the fee after the demo. Nothing is charged before you agree to it.',
    'We send an invoice each month. Classes for the month are confirmed once the invoice is paid.',
    'Homeschool Pathways fees are listed on the <a href="' + B + '/homeschool-pathways/">Homeschool Pathways page</a>.']]),
  ('Scheduling and missed classes', ['Classes are booked in the family’s local time. If you need to move a class, tell your counsellor or teacher as early as you can and we will do our best to rearrange it. If a teacher has to cancel, the class is rescheduled.']),
  ('Changing your teacher', ['If a teacher is not the right fit, tell your counsellor. We will arrange another teacher and keep the student on track.']),
  ('Refunds', [[
    'If classes have not started, we refund the full fee you paid.',
    'If classes have started, we refund the class hours that are still remaining. Hours already taught are not refunded.'],
    f'To ask for a refund, write to {MAIL} with the student’s name and the reason.']),
  ('Progress and results', ['You meet the teacher every month to review progress. Teachers and counsellors work hard for every student, but results depend on many things, including the student’s own effort, so we cannot guarantee a particular grade.']),
  ('Conduct in class', ['We expect students, parents and teachers to treat each other with respect. Classes and learning materials are for the enrolled student only. We may pause or end classes if someone is abusive or misuses the service.']),
  ('Your account', ['If you have a login for our learning platform, keep the password private and tell us if you think someone else has used it.']),
  ('Our content', ['The website, the learning platform and the teaching materials belong to Valeem or its teachers. You may use them for the student’s own learning. Please do not copy, record, share or sell them without written permission.']),
  ('Our responsibility', ['We take care to provide a reliable service. We are not responsible for problems outside our control, such as internet or power failures, or for indirect losses. Nothing in these terms removes any right you have under the law.']),
  ('Changes to these terms', ['When we change these terms we will post the new version on this page and update the date at the top.']),
  ('Contact us', [f'Email {MAIL}, or call or WhatsApp +92 332 2636574.']),
], 'Terms and Conditions | Valeem', 'Plain-language terms for learning with Valeem: the free demo, monthly fees, changing a teacher, refunds, conduct and how to contact us.', 'TERMS PAGE')

# CONTACT
url = f'{B}/contact/'
main = page_hero('Contact', 'Contact us', 'Talk to a <em>Valeem Counsellor.</em>',
    'Message us on WhatsApp, call, email or fill in the form. A counsellor replies during office hours, usually within the next working hour.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero">Book a Free Demo</a>' + WA_BTN,
    [('i-chat', 'WhatsApp +92 332 2636574'), ('i-globe', 'Families in 14+ countries'), ('i-play', 'Free demo class')], 'about.webp',
    'A Valeem teacher and student in a live online class') + form_section([], title='Send Us a Message.', lede='Tell us what your child needs. A counsellor will call you to arrange a free demo at your time.', form_title='Register for a free trial lesson', wash=True)
cp = {"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact Valeem", "url": url, "mainEntity": {"@type": "EducationalOrganization", "@id": B + "/#org", "name": "Valeem", "email": "contact@valeem.com", "telephone": "+923322636574",
      "contactPoint": {"@type": "ContactPoint", "contactType": "admissions", "telephone": "+923322636574", "email": "contact@valeem.com", "availableLanguage": ["English", "Urdu"]}}}
h = head('Contact Valeem | WhatsApp, Phone and Email', 'Contact Valeem on WhatsApp or by phone at +92 332 2636574, or email contact@valeem.com. A counsellor will arrange a free demo class.',
         url, 'Contact Valeem', 'WhatsApp, phone, email and a short form to reach a Valeem counsellor.', B + '/new-home/images/share.jpg', [cp, crumbs_ld('Contact', url)])
write(f'{R}/contact/index.html', absimg(page(h, ' data-lead="CONTACT PAGE"', 'contact', main), 'new-home'))
print('built contact, privacy, terms')

# =====================================================================
# THANK YOU  /thank-you/   (the short Infinity demo form redirects here)
# =====================================================================
url = f'{B}/thank-you/'
TY_JS = """<script>
(function(){
  /* The Infinity form sits in a frame, so the redirect can land inside it: move the whole window here. */
  if (window.top !== window.self) { try { window.top.location.replace(window.location.href); return; } catch(e){} }
  var KEY = 'valeem_demo_lead_sent';
  try { if (sessionStorage.getItem(KEY)) return; sessionStorage.setItem(KEY, '1'); } catch(e){}
  var data = {form: 'infinity_short', lead_source: 'website_form'};
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({event: 'demo_form_submit_success', form: data.form, lead_source: data.lead_source});
  if (typeof window.gtag === 'function') window.gtag('event', 'demo_form_submit_success', data);
  var n = 0, t = setInterval(function(){ n++; if (typeof window.fbq === 'function') { window.fbq('track', 'Lead', data); window.fbq('track', 'Schedule', {content_name: 'tuition_free_demo', form: data.form}); clearInterval(t); } else if (n > 20) clearInterval(t); }, 300);
})();
</script>"""
main = f'''<section class="page-hero">
  <div class="wrap">
    <div class="form-card" id="demo" style="max-width:640px;margin:0 auto;text-align:center">
      <span class="tick" style="display:inline-grid;place-items:center;width:64px;height:64px;border-radius:50%;background:var(--wash);color:var(--plum)"><svg class="icon" style="width:32px;height:32px"><use href="#i-check"/></svg></span>
      <h1 style="margin-top:14px">Thank You. <em>We Have Your Request.</em></h1>
      <p class="lede">A Valeem counsellor will message you on WhatsApp during office hours, usually within the next working hour, to arrange your free demo class.</p>
      <div class="cta-row" style="justify-content:center;margin-top:18px">{WA_BTN.replace('WhatsApp Us', 'Message Us on WhatsApp Now').replace('btn-ghost', 'btn-primary')}<a class="btn btn-ghost" href="{B}/online-tuition/">See How Tuition Works</a></div>
    </div>
  </div>
</section>
''' + quality_section(wash=True) + testimonials()
h = head('Thank You | Valeem', 'Your free demo request has reached Valeem. A counsellor will contact you on WhatsApp.', url, 'Thank You | Valeem', 'Your free demo request has reached Valeem.', B + '/new-home/images/share.jpg', [], noindex=True)
write(f'{R}/thank-you/index.html', absimg(page(h, ' data-lead="THANK YOU PAGE"', '', main), 'new-home').replace('</body>', TY_JS + '\n</body>', 1))
print('built thank-you page')

# =====================================================================
# HOMESCHOOL ORIENTATION  /homeschool-orientation/  (+ /thank-you/)
# Free parent orientation, Sun 10 Jan 2027, 11:00 am PKT, Karachi + Zoom.
# Form: Infinity view hRpvKSdhzyc on the Homeschool Pipeline board; it redirects to the thank-you page,
# which fires the Meta Lead event (content_name homeschool_orientation) and the GA4 event orientation_register.
# =====================================================================
INF_ORIENT = 'hRpvKSdhzyc'
url = f'{B}/homeschool-orientation/'
OR_WA = 'https://wa.me/923322636574?text=' + 'Hello%2C%20I%27d%20like%20to%20join%20the%20free%20Homeschool%20Pathways%20parent%20orientation%20on%2010%20January.'
or_q = [("", [
    ("Is the orientation really free?", "Yes. It is free for parents, with no obligation to enrol. Seats are limited to 50, so please register early."),
    ("Can I join from Saudi Arabia, the UAE or another country?", "Yes. Choose \"Online (Zoom)\" when you register. The session starts at 11:00 am Pakistan time, which is 9:00 am in Saudi Arabia and 10:00 am in the UAE."),
    ("Where is the in-person session?", "In Karachi. We send the venue on WhatsApp after you register, together with a reminder the day before."),
    ("Will my child be able to sit IGCSE and A Level exams?", "Yes. The orientation walks through the stage-by-stage path from age 7 to IGCSE and A Level, and how homeschooled children sit Cambridge exams."),
    ("Will you talk about fees?", "Fees depend on the stage and the number of children, so a counsellor shares them with each family after the orientation."),
])]
or_fs, or_ld = faq(or_q, title='Questions Parents Ask.', wash=False)
main = f"""<section class="page-hero lp-hero">
  <div class="wrap start-grid">
    <div class="lp-copy">
      <p class="crumbs"><a href="{B}/">Home</a> / <a href="{B}/homeschool-pathways/">Homeschool Pathways</a> / Free orientation</p>
      <p class="kicker">Free parent orientation</p>
      <h1>Thinking About Homeschooling? <em>Start Here.</em></h1>
      <p class="lede">Sunday 10 January 2027, 11:00 am (Pakistan time). Join in person in Karachi or online on Zoom from anywhere.</p>
      <ul class="ticks lp-ticks">
        <li>{TICK}Meet our Homeschool Programme Head and ask your questions</li>
        <li>{TICK}See the step-by-step path from age 7 to IGCSE and A Level</li>
        <li>{TICK}Free for parents. Only 50 seats</li>
      </ul>
      <p class="lp-or">Questions first? <a class="btn btn-ghost" data-wa="or-hero" href="{OR_WA}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>Ask on WhatsApp</a></p>
    </div>
    <div class="form-card embed" id="demo">
      <iframe data-infinity="orientation" src="https://app.startinfinity.com/form/{INF_ORIENT}" title="Register for the free parent orientation" class="inf inf-orient"></iframe>
      <p class="form-alt">Form not loading? <a href="https://app.startinfinity.com/form/{INF_ORIENT}" target="_blank" rel="noopener" data-cta="infinity-open">Open it in a new tab</a> or <a data-wa="or-form" href="{OR_WA}" target="_blank" rel="noopener">WhatsApp us</a>.</p>
    </div>
  </div>
</section>

<section class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">The session</p>
      <h2>What We Will Cover.</h2>
    </div>
    <ol class="or-agenda">
      <li><b>How homeschooling works</b><span>What a week looks like, and how live online classes fit around family life.</span></li>
      <li><b>The three stages</b><span>Explorers, Innovators and Scholars, for ages 7 to 14, and what children learn in each.</span></li>
      <li><b>The route to IGCSE and A Level</b><span>How homeschooled children move on to Cambridge exams, step by step.</span></li>
      <li><b>Your questions, answered</b><span>Open questions with our Programme Head, in person and on Zoom.</span></li>
    </ol>
  </div>
</section>

<section>
  <div class="wrap or-host">
    <div class="head">
      <p class="kicker">Who leads the session</p>
      <h2>Anisa Saba Abbasi, <em>Programme Head.</em></h2>
      <p class="lede">An IBA graduate, author and certified STREAM educator, and a homeschooling mother herself. She leads Valeem Homeschool Pathways and will take your questions.</p>
      <p><a href="https://www.instagram.com/reel/DgUlDGtIr-5/" target="_blank" rel="noopener" data-cta="or-reel">Watch her short introduction on Instagram</a></p>
    </div>
  </div>
</section>
""" + or_fs + f"""
<section class="wash">
  <div class="wrap" style="text-align:center">
    <div class="head" style="margin:0 auto">
      <h2>Save Your Seat.</h2>
      <p class="lede">It takes under a minute. We send the venue or Zoom link on WhatsApp.</p>
    </div>
    <div class="cta-row" style="justify-content:center"><a class="btn btn-primary" href="#demo" data-cta="or-bottom">Register Free</a> <a class="btn btn-ghost" data-wa="or-bottom" href="{OR_WA}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>WhatsApp Us</a></div>
    <p style="margin-top:18px"><a href="{B}/homeschool-pathways/">More about Homeschool Pathways</a></p>
  </div>
</section>
"""
ev = {"@context": "https://schema.org", "@type": "Event", "name": "Valeem Homeschool Pathways: free parent orientation",
      "startDate": "2027-01-10T11:00:00+05:00",
      "eventAttendanceMode": "https://schema.org/MixedEventAttendanceMode", "eventStatus": "https://schema.org/EventScheduled",
      "location": [{"@type": "Place", "name": "Karachi (venue shared after registration)", "address": {"@type": "PostalAddress", "addressLocality": "Karachi", "addressCountry": "PK"}},
                   {"@type": "VirtualLocation", "url": url}],
      "description": "A free orientation for parents considering homeschooling: how it works, the three stages for ages 7 to 14, and the route to IGCSE and A Level.",
      "isAccessibleForFree": True, "organizer": ORG, "url": url,
      "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PKR", "availability": "https://schema.org/InStock", "url": url}}
h = head('Free Homeschooling Orientation, 10 Jan 2027 | Valeem',
         'Free parent orientation on Sunday 10 January 2027 at 11:00 am PKT, in Karachi or on Zoom. See the homeschool path from age 7 to IGCSE and A Level.',
         url, 'Free Homeschooling Orientation for Parents | Valeem', 'Sunday 10 January 2027, 11:00 am PKT, in Karachi or on Zoom. Only 50 seats.',
         B + '/homeschool-pathways/images/share.jpg', [ev, or_ld, crumbs_ld('Free parent orientation', url)])
OR_CSS = ('<style>.lp-hero{padding-top:28px}.lp-hero h1{font-size:clamp(1.7rem,4.6vw,2.6rem);margin:6px 0 10px}'
          '.lp-ticks{grid-template-columns:1fr;margin:14px 0 0}.lp-or{margin-top:16px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;color:var(--muted)}'
          '.lp-hero .crumbs{margin-bottom:10px}.inf-orient{height:720px}'
          '.or-agenda{list-style:none;padding:0;margin:0;display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));counter-reset:a}'
          '.or-agenda li{background:#fff;border-radius:14px;padding:18px 18px 18px 58px;position:relative;counter-increment:a;display:grid;gap:6px}'
          '.or-agenda li:before{content:counter(a);position:absolute;left:18px;top:18px;width:28px;height:28px;border-radius:50%;background:var(--plum);color:#fff;display:grid;place-items:center;font-weight:700}'
          '.or-agenda span{color:var(--muted)}.or-host .head{max-width:720px}'
          '@media (max-width:900px){.lp-hero{padding-top:16px}.lp-hero .start-grid{gap:18px}.lp-hero .lede{font-size:.98rem;margin-bottom:0}.lp-ticks{margin-top:10px}.lp-ticks li{font-size:.93rem}.lp-or,.lp-hero .crumbs{display:none}.inf-orient{height:780px}}</style>')
html_ = page(h, ' data-lead="HOMESCHOOL ORIENTATION PAGE" data-wa-text="Hello, I\'d like to join the free Homeschool Pathways parent orientation on 10 January."', 'homeschool', main, cta='Register Free', sticky_label='Register Free')
html_ = html_.replace('</head>', OR_CSS + '\n</head>', 1)
write(f'{R}/homeschool-orientation/index.html', absimg(html_, 'homeschool-pathways'))

url = f'{B}/homeschool-orientation/thank-you/'
OR_TY_JS = """<script>
(function(){
  if (window.top !== window.self) { try { window.top.location.replace(window.location.href); return; } catch(e){} }
  var KEY = 'valeem_orientation_lead_sent';
  try { if (sessionStorage.getItem(KEY)) return; sessionStorage.setItem(KEY, '1'); } catch(e){}
  var data = {form: 'homeschool_orientation', lead_source: 'website_form', content_name: 'homeschool_orientation'};
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({event: 'orientation_register', form: data.form});
  if (typeof window.gtag === 'function') window.gtag('event', 'orientation_register', data);
  var n = 0, t = setInterval(function(){ n++; if (typeof window.fbq === 'function') { window.fbq('track', 'Lead', data); clearInterval(t); } else if (n > 20) clearInterval(t); }, 300);
})();
</script>"""
GCAL = ('https://calendar.google.com/calendar/render?action=TEMPLATE&text=Valeem%20Homeschool%20Parent%20Orientation'
        '&dates=20270110T060000Z/20270110T070000Z&details=Free%20parent%20orientation.%20Venue%20or%20Zoom%20link%20sent%20on%20WhatsApp.&location=Karachi%20or%20Zoom')
main = f'''<section class="page-hero">
  <div class="wrap">
    <div class="form-card" style="max-width:640px;margin:0 auto;text-align:center">
      <span class="tick" style="display:inline-grid;place-items:center;width:64px;height:64px;border-radius:50%;background:var(--wash);color:var(--plum)"><svg class="icon" style="width:32px;height:32px"><use href="#i-check"/></svg></span>
      <h1 style="margin-top:14px">You Are Registered. <em>See You on 10 January.</em></h1>
      <p class="lede">Sunday 10 January 2027, 11:00 am Pakistan time (9:00 am Saudi, 10:00 am UAE). We will send the Karachi venue or the Zoom link on WhatsApp, with a reminder the day before.</p>
      <div class="cta-row" style="justify-content:center;margin-top:18px"><a class="btn btn-primary" href="{GCAL}" target="_blank" rel="noopener" data-cta="or-calendar">Add to Google Calendar</a><a class="btn btn-ghost" data-wa="or-ty" href="{OR_WA}" target="_blank" rel="noopener"><svg class="icon"><use href="#i-wa"/></svg>Message Us on WhatsApp</a></div>
      <p style="margin-top:16px"><a href="{B}/homeschool-pathways/">Read about Homeschool Pathways before the session</a></p>
    </div>
  </div>
</section>
'''
h = head('You Are Registered | Valeem Homeschool Orientation', 'Your seat at the free Valeem homeschool parent orientation on 10 January 2027 is booked.', url,
         'You Are Registered | Valeem', 'Your seat at the free parent orientation is booked.', B + '/homeschool-pathways/images/share.jpg', [], noindex=True)
write(f'{R}/homeschool-orientation/thank-you/index.html', absimg(page(h, ' data-lead="ORIENTATION THANK YOU"', 'homeschool', main, cta='Register Free', sticky_label='Register Free'), 'homeschool-pathways').replace('</body>', OR_TY_JS + '\n</body>', 1))
print('built homeschool orientation + thank-you')

exec(open(os.path.join(HERE, 'teachers.py')).read())
