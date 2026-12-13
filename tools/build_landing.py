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
    first = {'9708': ['dua'], '5070': ['aiza'], '9701': ['aiza'], '0620': ['aiza']}.get(code, [])
    rest = [k for k in ('aiza', 'zynah', 'jeddah', 'fatima', 'dua', 'ansari') if k not in first]
    return tuple(first + rest)[:3]
# =====================================================================
for slug, lvl, name, code, focus, topics, hard in SUBJECTS:
    full = f'{lvl} {name}'
    url = f'{B}/online-tuition/{slug}/'
    lvl_full = {'O Level': 'Cambridge O Level', 'IGCSE': 'Cambridge IGCSE', 'A Level': 'Cambridge International AS & A Level'}[lvl]
    q = [("", [
        (f"Do you offer one-to-one {full} tuition online?", f"Yes. Valeem teaches {lvl_full} {name} ({code}) live and one-to-one online. Your child's teacher has proven expertise in {name}, an A or B grade in the subject or a degree such as an MSc or PhD, and has passed our interview on subject depth and communication, then our training."),
        (f"What does {full} {code} tuition cover?", f"The full {name} {code} syllabus: " + ', '.join(t.lower() if i else t for i, t in enumerate(topics[:-1])) + f" and {topics[-1].lower()}, with past-paper practice and exam technique."),
        (f"Which {full} topics do students find hardest?", f"Most students we teach need extra help with {hard}. The teacher finds your child's gaps in the free demo and builds the plan around them."),
        ("Do you teach the latest syllabus?", f"Yes. Teachers follow the {name} {code} syllabus for your child's exam year, including any changes Cambridge has announced, and use past papers from recent series."),
        (f"How much is {full} tuition?", "Tuition is a monthly plan. The fee depends on the grade, the number of months, classes per week, class length and whether you want a fixed time slot. A counsellor shares the fee after the free demo."),
        ("Can students in Saudi Arabia and the Gulf join?", "Yes. About 70% of our families live in the Middle East, most of them in Saudi Arabia. Classes are scheduled after school in your time zone."),
    ])]
    fs, ld = faq(q, title=f'{full} {code}: Your Questions Answered.')
    course = {"@context": "https://schema.org", "@type": "Course", "name": f"{full} {name if False else ''}".strip() + f" {code} online tuition".replace(f'{full}  ', f'{full} '),
              "courseCode": code, "description": f"Live one-to-one online tuition for {lvl_full} {name} ({code}) with a vetted teacher. Free demo, monthly plans.",
              "url": url, "provider": ORG, "educationalLevel": lvl,
              "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "Live one-to-one classes, scheduled by arrangement"},
              "offers": {"@type": "Offer", "category": "Paid", "description": "Monthly plan; fee shared after a free demo class."}}
    course["name"] = f"{full} {code} online tuition"
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": "Online Tuition", "item": B + "/online-tuition/"},
        {"@type": "ListItem", "position": 3, "name": f"{full} {code}", "item": url}]}
    tlis = '\n'.join(f'        <li>{TICK}{t}</li>' for t in topics)
    prog = 'Online Tuition: A Level' if lvl == 'A Level' else 'Online Tuition: IGCSE or O Level'
    main = page_hero(f'<a href="{B}/online-tuition/">Online Tuition</a> / {full} {code}', f'Online Tuition · {lvl} · Syllabus {code}',
        f'{full} {code} Tuition, <em>Live and One-to-One.</em>',
        f'{focus} A vetted {name} teacher, classes at your time, and a free demo before you decide.',
        f'<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="{prog}">Book a Free {name} Demo</a>' + WA_BTN,
        GULF_PILLS, 'levels.webp', f'A student smiling at his laptop during a live {name} lesson') + f'''
<section id="syllabus">
  <div class="wrap">
    <div class="head">
      <p class="kicker">What we cover</p>
      <h2>The Full {name} {code} Syllabus.</h2>
      <p class="lede">Your child's teacher works through every topic area, in the order that suits their school, and fills gaps along the way.</p>
    </div>
    <ul class="topics">
{tlis}
    </ul>
    <p class="note">Topic areas follow the {lvl_full} {name} {code} syllabus. We always teach the version for your child's exam year. Studying {name} with another board? We teach it for these too:</p>
    {boards_strip(label='Boards')}
  </div>
</section>

<section id="classes" class="wash">
  <div class="wrap feat">
    <figure class="photo"><img src="images/teacher-live.webp" alt="A Valeem teacher during a live online {name} class" width="1000" height="1075" loading="lazy"></figure>
    <div>
      <div class="head" style="margin-bottom:24px">
        <p class="kicker">How the classes work</p>
        <h2>Built Around Where Your Child Loses Marks.</h2>
        <p class="lede">Most students we teach in {full} need help with {hard}.</p>
      </div>
      <ul class="feature-list">
        <li><span class="badge"><svg class="icon"><use href="#i-live"/></svg></span><div><h3>Concepts, explained properly</h3><p>Live one-to-one, so your child can ask until it makes sense.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-clip"/></svg></span><div><h3>Past papers and mark schemes</h3><p>Questions from recent {code} papers, marked the way examiners mark them.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-calendar"/></svg></span><div><h3>A plan to the exam</h3><p>A timetable that covers the syllabus and leaves time for revision.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-chart"/></svg></span><div><h3>Progress you can follow</h3><p>Classes and resources on our learning platform, with updates for parents.</p></div></li>
      </ul>
    </div>
  </div>
</section>

''' + vet_section(title=f'Every {name} Teacher Passes Four Checks.') + fees_section() + quality_section(wash=True) + testimonials(keys=subj_quotes(code)) + form_section([], title=f'Book a Free {full} Demo.', lede=f'Tell us your child\'s level and where they need help in {name}. A counsellor will call you to arrange a free demo with a {name} teacher.', form_title='Register for a free trial lesson', wash=False) + fs + f'''
<section id="more-subjects" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Other subjects</p>
      <h2>Need Help in Another Subject?</h2>
      <p class="lede">We teach every IGCSE, O Level and A Level subject. <a href="{B}/online-tuition/">See Online Tuition</a>.</p>
    </div>
{subj_links(slug)}
  </div>
</section>
'''
    h = head(f'{full} {code} Online Tuition | One-to-One Tutor | Valeem',
             f'Live one-to-one {full} ({code}) tuition online with a vetted teacher. Full syllabus, past papers and exam technique. Classes in Pakistan, Saudi and Gulf time zones. Free demo.',
             url, f'{full} {code} Online Tuition | Valeem', f'One-to-one {full} {code} classes with a vetted teacher. Free demo, monthly plans.',
             B + '/online-tuition/images/levels.webp', [course, ld, crumbs])
    wa = f"Hello, I would like a free demo for {full} ({code})."
    html_ = page(h, f' data-lead="SUBJECT {full} {code}" data-wa-text="{esc(wa)}"', 'tuition', main, folds=('classes', 'teachers', 'fees'))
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
for cc, c in COUNTRIES.items():
    url = f"{B}/{c['folder']}/"
    q = [("", [
        (f"Do you offer online O Level, IGCSE and A Level tuition in {c['the']}?", f"Yes. Valeem teaches students across {c['the']} live and one-to-one online, for IGCSE, O Level and A Level, and younger students from Grade 5. Every teacher has proven subject expertise (an A or B grade, or a relevant degree) and has passed our interview on subject depth and communication."),
        (f"What time are classes for families in {c['the']}?", f"Every class is booked in {c['tz']}, after school or at weekends. {c['week']}"),
        ("Which subjects do you teach?", "Every subject offered for IGCSE, O Level and A Level, including Mathematics, Additional Mathematics, Physics, Chemistry, Biology, Economics, English Language and Pakistan Studies.", ("Pakistan Studies", B + "/online-tuition/igcse-pakistan-studies-0448/")),
        ("How much does tuition cost?", f"Tuition is a monthly plan. The fee depends on the grade, the number of months, classes per week, class length and whether you want a fixed time slot. A counsellor shares the fee after the free demo. {c['pay']}"),
        ("Can my child try a class first?", "Yes. The first class is a free live demo at your time. If the teacher isn't the right fit later, we arrange another."),
    ] + ([("Can my child sit O Level or IGCSE exams as a private candidate in Saudi Arabia?", "Yes. In Saudi Arabia, private candidates usually register for Cambridge exams through the British Council. Our private candidate guide explains the steps, and Valeem prepares students for the exams.", ("private candidate guide", B + "/online-tuition-saudi-arabia/private-candidate-guide/"))] if cc == 'SA' else []))]
    fs, ld = faq(q, title=f'Tuition in {c['title']}: Your Questions Answered.')
    service = {"@context": "https://schema.org", "@type": "Service", "name": f"Online tuition in {c['the']}", "serviceType": "Online tutoring",
               "description": f"Live one-to-one online tuition for IGCSE, O Level and A Level for families in {c['the']}, in {c['short']}.",
               "url": url, "provider": ORG, "areaServed": {"@type": "Country", "name": 'Saudi Arabia' if cc == 'SA' else 'United Arab Emirates'}}
    CITY_LINKS = {'Riyadh': '/online-tuition-saudi-arabia/riyadh/', 'Jeddah': '/online-tuition-saudi-arabia/jeddah/',
                  'Dammam': '/online-tuition-saudi-arabia/dammam-khobar/', 'Al Khobar': '/online-tuition-saudi-arabia/dammam-khobar/',
                  'Dubai': '/online-tuition-uae/dubai/', 'Abu Dhabi': '/online-tuition-uae/abu-dhabi/', 'Sharjah': '/online-tuition-uae/sharjah/'}
    cities = ''.join((f'<li><a href="{CITY_LINKS[x]}">{x}</a></li>' if x in CITY_LINKS else f'<li>{x}</li>') for x in c['cities'])
    guide = f'''
<section id="private-candidates">
  <div class="wrap feat rev">
    <figure class="photo"><img src="images/a-level.webp" alt="A student revising for her exams at home" width="900" height="945" loading="lazy"></figure>
    <div class="head" style="margin-bottom:0">
      <p class="kicker">Sitting exams in Saudi Arabia</p>
      <h2>Taking O Levels or IGCSEs as a Private Candidate?</h2>
      <p class="lede">Many of our students sit Cambridge exams privately, through the British Council in Saudi Arabia. We prepare them for the syllabus and the exam, and help families plan the timeline.</p>
      <div class="cta-row"><a class="btn btn-ghost" href="{B}/online-tuition-saudi-arabia/private-candidate-guide/">Read the Private Candidate Guide</a></div>
    </div>
  </div>
</section>
''' if cc == 'SA' else ''
    main = page_hero(f'Tuition in {c["the"]}', f'Online Tuition · {c["adj"]} families', f'O Level, IGCSE and A Level Tuition in {c['title']}, <em>in {c["short"]}.</em>',
        f"One-to-one live classes with vetted teachers, scheduled after school in {c['tz']}.",
        '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
        [('i-user', 'One-to-one'), ('i-play', 'Free demo'), ('i-clock', c['short'])], 'hero.webp', 'A student giving a thumbs up beside her laptop during an online class') + f'''
<section id="timings" class="gulf">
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
# PRIVATE CANDIDATE GUIDE (Saudi Arabia)
# =====================================================================
url = f'{B}/online-tuition-saudi-arabia/private-candidate-guide/'
q = [("", [
    ("Can my child sit O Level or IGCSE exams privately in Saudi Arabia?", "Yes. Students who can't enter through their school can register as private candidates. In Saudi Arabia this is usually done through the British Council, which registers private candidates for Cambridge, Pearson Edexcel and OxfordAQA exams."),
    ("When are the Cambridge exams?", "Cambridge IGCSE, O Level and AS & A Level exams are held in two main series each year: May/June and October/November. Registration closes months before each series, so plan early."),
    ("What documents are needed to register?", "A valid passport or national ID (Iqama for residents). If the candidate is under 18, a parent or guardian completes the registration. Check the British Council Saudi Arabia website for the current requirements and fees."),
    ("Does Valeem register students for exams?", "No. Families register directly with the British Council. Valeem prepares the student: we teach the syllabus, practise past papers and plan the timeline to the exam series."),
    ("Can a homeschooled child take O Levels?", "Yes. Many homeschooled children sit O Levels or IGCSEs as private candidates. Our Homeschool Pathways programme prepares younger children for that step.", ("Homeschool Pathways", B + "/homeschool-pathways/")),
])]
fs, ld = faq(q, title='Private Candidates: Your Questions Answered.')
article = {"@context": "https://schema.org", "@type": "Article", "headline": "Sitting O Level, IGCSE or A Level exams as a private candidate in Saudi Arabia",
           "description": "How families in Saudi Arabia register children as private candidates for Cambridge O Level, IGCSE and A Level exams, and how to prepare.",
           "url": url, "author": ORG, "publisher": ORG, "dateModified": "2026-11-24", "inLanguage": "en"}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"},
    {"@type": "ListItem", "position": 2, "name": "Tuition in Saudi Arabia", "item": B + "/online-tuition-saudi-arabia/"},
    {"@type": "ListItem", "position": 3, "name": "Private candidate guide", "item": url}]}
main = page_hero(f'<a href="{B}/online-tuition-saudi-arabia/">Tuition in Saudi Arabia</a> / Private candidate guide', 'Guide · Families in Saudi Arabia',
    'Sitting O Levels, IGCSEs or A Levels as a <em>Private Candidate in Saudi Arabia.</em>',
    'If your child isn\'t entered through a school, they can still sit Cambridge exams. Here is how it works, and how to prepare.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
    [('i-file', 'Register privately'), ('i-calendar', 'Two exam series'), ('i-user', '1:1 preparation')], 'a-level.webp', 'A student revising for her exams at home') + f'''
<section id="steps">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Step by step</p>
      <h2>From Choosing Subjects to Exam Day.</h2>
      <p class="lede">Dates, fees and rules change every series. Always confirm them with the British Council in Saudi Arabia before you register.</p>
    </div>
    <ol class="steps-plain">
      <li><b>Choose the qualification and subjects</b>Decide between O Level and IGCSE (or AS and A Level), and check the syllabus code for each subject, for example O Level Mathematics 4024 or IGCSE Pakistan Studies 0448.</li>
      <li><b>Pick the exam series</b>Cambridge exams run in May/June and October/November. Work back from the series to make sure there is enough time to finish the syllabus and practise past papers.</li>
      <li><b>Register with the British Council</b>Register online as a private candidate during the registration window, with a valid passport or Iqama. A parent or guardian registers candidates under 18.</li>
      <li><b>Pay the exam fees</b>The British Council lists the fees for each subject. Registration isn't complete until payment is received, and late entries cost more.</li>
      <li><b>Prepare with a plan</b>Cover the full syllabus, then switch to timed past papers. Science subjects may include practical papers, so plan for those too.</li>
      <li><b>Exam day and results</b>The British Council confirms the exam venue and timetable. Results are released by Cambridge after each series.</li>
    </ol>
    <p class="note">Official information: <a href="https://saudiarabia.britishcouncil.org/en/exam/igcse-school/register/private" rel="noopener">British Council Saudi Arabia, private candidate registration</a>.</p>
  </div>
</section>

<section id="prepare" class="wash">
  <div class="wrap feat">
    <figure class="photo"><img src="images/o-level.webp" alt="A student in a live online class" width="900" height="945" loading="lazy"></figure>
    <div>
      <div class="head" style="margin-bottom:24px">
        <p class="kicker">How Valeem helps</p>
        <h2>Private Candidates Need a Teacher and a Plan.</h2>
        <p class="lede">Without a school timetable, it's easy to fall behind. A one-to-one teacher keeps your child on track to the exam series.</p>
      </div>
      <ul class="feature-list">
        <li><span class="badge"><svg class="icon"><use href="#i-calendar"/></svg></span><div><h3>A timeline to the series</h3><p>Syllabus first, then past papers, with time for revision.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-user"/></svg></span><div><h3>A vetted subject teacher</h3><p>Proven subject expertise, interviewed and trained.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-clock"/></svg></span><div><h3>Classes in Saudi time</h3><p>Booked in AST (UTC+3), around your family's week.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-clip"/></svg></span><div><h3>Exam-style practice</h3><p>Past papers marked the way examiners mark them.</p></div></li>
      </ul>
    </div>
  </div>
</section>

<section id="subjects">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Popular subjects</p>
      <h2>Subjects Private Candidates Choose Most.</h2>
    </div>
{subj_links()}
  </div>
</section>

''' + testimonials(keys=('fatima', 'aiza', 'zynah'), title='Students in Saudi Arabia, in Their Words.', lede='Private candidates and school students who prepared with Valeem from the Kingdom.') + form_section([], title='Plan Your Child\'s Exams With Us.', lede='Tell us the subjects and the exam series. A counsellor will call you to arrange a free demo and a study plan.', form_title='Register for a free trial lesson', wash=True) + fs
h = head('O Level and IGCSE as a Private Candidate in Saudi Arabia | Valeem Guide',
         'How to sit Cambridge O Level, IGCSE and A Level exams as a private candidate in Saudi Arabia: subjects, exam series, British Council registration and how to prepare.',
         url, 'Private Candidate Guide: Saudi Arabia | Valeem', 'Sitting O Levels or IGCSEs privately in Saudi Arabia, step by step.',
         B + '/online-tuition-saudi-arabia/images/share.jpg', [article, ld, crumbs])
html_ = page(h, ' data-lead="SAUDI PRIVATE CANDIDATE GUIDE" data-country="SA"', 'tuition', main)
write(f'{R}/online-tuition-saudi-arabia/private-candidate-guide/index.html', absimg(html_, 'online-tuition-saudi-arabia'))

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
  var n = 0, t = setInterval(function(){ n++; if (typeof window.fbq === 'function') { window.fbq('track', 'Lead', data); clearInterval(t); } else if (n > 20) clearInterval(t); }, 300);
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
