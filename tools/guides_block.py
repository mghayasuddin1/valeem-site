# =====================================================================
# PRIVATE CANDIDATE GUIDES (Saudi Arabia, UAE, Pakistan), /guides/ hub, Private Candidate Programme
# Exec'd from build_landing.py (shares its helpers). Dates checked 13 Dec 2026 against Cambridge
# "Key dates for June 2027 series" and the British Council Pakistan registration page.
# =====================================================================
CAM = dict(final='21 February 2027', exams_end='11 June 2027', res_as='28 July 2027', res_ol='17 August 2027', certs='late October 2027')
CAM_SRC = 'https://www.cambridgeinternational.org/Images/766683-key-dates-for-june-2027-series-uk-.pdf'
PROG_URL = f'{B}/private-candidate-programme/'
PC = {
 'SA': dict(slug='online-tuition-saudi-arabia/private-candidate-guide', img='online-tuition-saudi-arabia', the='Saudi Arabia', The='Saudi Arabia', adj='Saudi',
     parent=('Tuition in Saudi Arabia', '/online-tuition-saudi-arabia/'), tz='Saudi time (AST, UTC+3)', id_doc='a valid passport or Iqama',
     centre='the British Council in Saudi Arabia', currency='Saudi riyals',
     deadline="The British Council in Saudi Arabia sets its own closing date for private candidates, a few weeks before Cambridge's final entries deadline of 21 February 2027. Expect normal entries for May/June 2027 to close in early to mid February 2027, and confirm the exact date on the registration system.",
     rows=[('Registration opens', 'Usually December to January, on the British Council registration system'),
           ('Normal entries close', 'Early to mid February 2027 (confirm with the British Council)'),
           ('Late entries', 'After the normal date, with a late fee, while places last')],
     link=('British Council Saudi Arabia: private candidate registration', 'https://saudiarabia.britishcouncil.org/en/exam/igcse-school/register/private'),
     contact='Questions about registration go to the British Council in Saudi Arabia (KSAinfo@sa.britishcouncil.org).',
     extra_q=[("Can a student at a school in Saudi Arabia also sit exams as a private candidate?", "Often, yes. Students who take an extra subject, or whose school doesn't offer it, register privately for that exam. Check with the British Council first.")],
     lead='SAUDI PRIVATE CANDIDATE GUIDE', cc='SA', quotes=('fatima', 'affan', 'nabiha')),
 'AE': dict(slug='online-tuition-uae/private-candidate-guide', img='online-tuition-uae', the='the UAE', The='the UAE', adj='UAE',
     parent=('Tuition in the UAE', '/online-tuition-uae/'), tz='UAE time (GST, UTC+4)', id_doc='a valid passport or Emirates ID',
     centre='the British Council in the UAE (Dubai and Abu Dhabi), or a school that accepts external candidates', currency='UAE dirhams',
     deadline="Private candidate deadlines in the UAE are set by the British Council or your exam centre, a few weeks before Cambridge's final entries deadline of 21 February 2027. Expect normal entries for May/June 2027 to close in early to mid February 2027, and confirm the exact date with your centre.",
     rows=[('Registration opens', 'Usually December to January'),
           ('Normal entries close', 'Early to mid February 2027 (confirm with your centre)'),
           ('Late entries', 'After the normal date, with a late fee, while places last')],
     link=('British Council: private candidate registration', 'https://internationalschools.britishcouncil.org/students/private-candidates/registration'),
     contact='If your child is enrolled in a school, ask the centre whether it needs a letter from the school.',
     extra_q=[("Can a child at a UAE school sit an extra IGCSE privately?", "Usually, yes. Students often sit an extra subject, such as Urdu or Pakistan Studies, as private candidates when their school doesn't offer it. Ask the centre which documents it needs.")],
     lead='UAE PRIVATE CANDIDATE GUIDE', cc='AE', quotes=('mahrukh', 'taha', 'akifa')),
 'PK': dict(slug='guides/o-level-private-candidate-pakistan', img='online-tuition-saudi-arabia', the='Pakistan', The='Pakistan', adj='Pakistan',
     parent=('Guides', '/guides/'), tz='Pakistan time (PKT, UTC+5)', id_doc='a B-Form, CNIC or passport',
     centre="the British Council in Pakistan, through its online School Registration System (SRS)", currency='Pakistani rupees',
     deadline='The British Council in Pakistan has published its May/June 2027 dates: the normal stage closes on Thursday 4 February 2027, and late stage 1 closes on Wednesday 17 March 2027. Registering late costs more.',
     rows=[('Registration', 'Open now on the British Council SRS'),
           ('Normal stage closes', 'Thursday 4 February 2027'),
           ('Late stage 1 closes', 'Wednesday 17 March 2027 (late fee applies)')],
     link=('British Council Pakistan: private candidate registration', 'https://www.britishcouncil.pk/exam/international-schools-igcse-a-levels/private-candidates/registration'),
     contact='After paying, follow the SRS instructions for sending your registration summary and payment slip to the British Council before the deadline.',
     extra_q=[("Can I sit O Levels privately after leaving school in Pakistan?", "Yes. Many students in Pakistan sit O Levels and A Levels as private candidates, to retake a subject, add one, or study at their own pace. You register on the British Council SRS and pay a fee per subject.")],
     lead='PAKISTAN PRIVATE CANDIDATE GUIDE', cc='PK', quotes=('ansari', 'aiza', 'dua')),
}


def dates_table(rows):
    tr = ''.join(f'<tr><td>{a}</td><td>{b_}</td></tr>' for a, b_ in rows)
    return f'<div class="dates-wrap"><table class="dates"><thead><tr><th>What</th><th>When</th></tr></thead><tbody>{tr}</tbody></table></div>'


CAM_ROWS = [('Cambridge final entries deadline', CAM['final'] + ' (for exam centres; private candidates register earlier)'),
            ('Exams', 'Late April to ' + CAM['exams_end']),
            ('AS and A Level results', CAM['res_as']),
            ('IGCSE and O Level results', CAM['res_ol']),
            ('Certificates', 'Sent from ' + CAM['certs'])]


def pc_guide(k):
    c = PC[k]
    url = f"{B}/{c['slug']}/"
    q = [("", [
        (f"Can my child sit O Level or IGCSE exams as a private candidate in {c['the']}?", f"Yes. Students who aren't entered through a school register as private candidates. In {c['the']} this is done through {c['centre']}, which enters private candidates for Cambridge, Pearson Edexcel and OxfordAQA exams."),
        ("When is the deadline for the May/June 2027 exams?", c['deadline']),
        (f"How much are the exam fees in {c['the']}?", f"Fees are charged per subject, in {c['currency']}, and are shown on the British Council registration system when you choose your subjects. Late entries cost more, and fees are usually not refunded once paid."),
        ("What documents are needed?", f"Usually {c['id_doc']} for the candidate, and a parent or guardian's details if the candidate is under 18. Bring the same ID to every exam. {c['contact']}"),
        ("When are the results?", f"Cambridge releases IGCSE and O Level results for the June 2027 series on {CAM['res_ol']}, and AS and A Level results on {CAM['res_as']}."),
        ("Does Valeem register students for exams?", "No. Families register directly with the British Council or the exam centre. Valeem prepares the student: a one-to-one teacher for each subject, a plan to the exam series and past-paper practice."),
        ("Can a homeschooled child sit O Levels or IGCSEs?", "Yes. Homeschooled children sit the same exams as private candidates. Our Homeschool Pathways programme prepares younger children for that step.", ("Homeschool Pathways", B + "/homeschool-pathways/")),
    ] + c['extra_q'])]
    fs, ld = faq(q, title=f"Private Candidates in {c['The']}: Your Questions Answered.")
    desc = f"How to register as a private candidate in {c['the']} for Cambridge O Level, IGCSE and A Level exams: May/June 2027 deadlines, fees, documents and how to prepare."
    article = {"@context": "https://schema.org", "@type": "Article", "headline": f"Sitting O Level, IGCSE or A Level exams as a private candidate in {c['the']} (2027)",
               "description": desc, "url": url, "author": ORG, "publisher": ORG, "datePublished": "2026-11-24", "dateModified": "2026-12-13", "inLanguage": "en"}
    pname, ppath = c['parent']
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": pname, "item": B + ppath},
        {"@type": "ListItem", "position": 3, "name": "Private candidate guide", "item": url}]}
    others = ''.join(f'<li><a href="{B}/{PC[o]["slug"]}/">Private candidates in {PC[o]["the"]}</a></li>' for o in PC if o != k)
    main = page_hero(f'<a href="{B}{ppath}">{pname}</a> / Private candidate guide', 'Guide · Updated 13 December 2026',
        f"Sitting O Levels, IGCSEs or A Levels as a <em>Private Candidate in {c['The']}.</em>",
        f"How registration works in {c['the']}, the May/June 2027 deadlines, fees, documents and how to prepare in time.",
        '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
        [('i-file', 'Register privately'), ('i-calendar', 'June 2027 dates'), ('i-user', '1:1 preparation')], 'a-level.webp', 'A student revising for her exams at home') + f'''
<section id="dates">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Key dates</p>
      <h2>May/June 2027: The Dates That Matter.</h2>
      <p class="lede">{c['deadline']}</p>
    </div>
    <h3 class="subj-h">Registering in {c['the']}</h3>
    {dates_table(c['rows'])}
    <h3 class="subj-h">Cambridge June 2027 series</h3>
    {dates_table(CAM_ROWS)}
    <p class="note">Sources: <a href="{CAM_SRC}" rel="noopener">Cambridge key dates for the June 2027 series</a> and <a href="{c['link'][1]}" rel="noopener">{c['link'][0]}</a>. Dates and fees can change, so confirm them before you register. October/November is the other exam series each year.</p>
  </div>
</section>

<section id="steps" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Step by step</p>
      <h2>From Choosing Subjects to Results Day.</h2>
    </div>
    <ol class="steps-plain">
      <li><b>Choose the qualification and subjects</b>O Level or IGCSE (or AS and A Level), with the syllabus code for each subject, for example O Level Mathematics 4024, Islamiyat 2058 or IGCSE Pakistan Studies 0448. Not every subject is open to private candidates, so check the list first.</li>
      <li><b>Pick the exam series</b>May/June or October/November. Work back from it: aim to finish the syllabus about three months before the exams, leaving time for past papers.</li>
      <li><b>Register as a private candidate</b>Through {c['centre']}, with {c['id_doc']}. A parent or guardian registers candidates under 18.</li>
      <li><b>Pay the fees</b>Each subject has its own fee, in {c['currency']}. Registration only counts once payment is received. {c['contact']}</li>
      <li><b>Prepare with a plan</b>Cover the syllabus, then switch to timed past papers. Science subjects include a practical or alternative-to-practical paper, so practise that too.</li>
      <li><b>Exam day and results</b>The centre confirms your venue and timetable. IGCSE and O Level results for June 2027 come out on {CAM['res_ol']}.</li>
    </ol>
  </div>
</section>

<section id="prepare">
  <div class="wrap feat">
    <figure class="photo"><img src="images/o-level.webp" alt="A student in a live online class" width="900" height="945" loading="lazy"></figure>
    <div>
      <div class="head" style="margin-bottom:24px">
        <p class="kicker">Valeem Private Candidate Programme</p>
        <h2>A Teacher and a Plan for Every Subject.</h2>
        <p class="lede">Without a school timetable, it's easy to fall behind. We plan backwards from your exam series and keep your child on track.</p>
      </div>
      <ul class="feature-list">
        <li><span class="badge"><svg class="icon"><use href="#i-calendar"/></svg></span><div><h3>A timeline to the series</h3><p>Syllabus first, then past papers, with time to revise.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-user"/></svg></span><div><h3>A vetted teacher per subject</h3><p>Proven subject expertise, interviewed and trained.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-clock"/></svg></span><div><h3>Classes in {c['adj']} time</h3><p>Booked in {c['tz']}, around your family's week.</p></div></li>
        <li><span class="badge"><svg class="icon"><use href="#i-clip"/></svg></span><div><h3>Exam-style practice</h3><p>Past papers marked the way examiners mark them.</p></div></li>
      </ul>
      <div class="cta-row"><a class="btn btn-ghost" href="{PROG_URL}">About the Private Candidate Programme</a></div>
    </div>
  </div>
</section>

<section id="subjects" class="wash">
  <div class="wrap">
    <div class="head">
      <p class="kicker">Popular subjects</p>
      <h2>Subjects Private Candidates Choose Most.</h2>
    </div>
{subj_links()}
  </div>
</section>

''' + testimonials(keys=c['quotes']) + form_section([], title="Plan Your Child's Exams With Us.", lede='Tell us the subjects and the exam series. A counsellor will call you to arrange a free demo and a study plan.', form_title='Register for a free trial lesson', wash=False) + fs + f'''
<section id="other-guides" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">More guides</p><h2>Private Candidate Guides by Country.</h2></div>
    <ul class="subj">{others}<li><a href="{B}/guides/">All guides</a></li></ul>
  </div>
</section>
'''
    h = head(f"Private Candidate Guide: {c['The']} | Valeem", desc, url, f"Private Candidate Guide: {c['The']} | Valeem", desc,
             B + f"/{c['img']}/images/share.jpg", [article, ld, crumbs])
    html_ = page(h, f' data-lead="{c["lead"]}" data-country="{c["cc"]}"', 'tuition', main)
    write(f"{R}/{c['slug']}/index.html", absimg(html_, c['img']))


for _k in PC:
    pc_guide(_k)

# ---------- /guides/ hub ----------
url = f'{B}/guides/'
GUIDES = [
  (f"{B}/online-tuition-saudi-arabia/private-candidate-guide/", "Private candidates in Saudi Arabia", "Registering with the British Council in the Kingdom: June 2027 dates, fees and documents."),
  (f"{B}/online-tuition-uae/private-candidate-guide/", "Private candidates in the UAE", "Sitting IGCSEs or O Levels privately in Dubai, Abu Dhabi or Sharjah, step by step."),
  (f"{B}/guides/o-level-private-candidate-pakistan/", "Private candidates in Pakistan", "The British Council SRS, the 4 February 2027 deadline, fees and how to prepare."),
  (PROG_URL, "The Valeem Private Candidate Programme", "One-to-one teachers and a plan to the exam series for students sitting exams privately."),
  (f"{B}/homeschool-pathways/", "Homeschooling towards IGCSE and O Level", "A structured online programme for ages 7 to 14, leading to Cambridge exams."),
  (f"{B}/online-tuition/", "Subjects and syllabus codes", "Every O Level, IGCSE and A Level subject we teach, with its syllabus code."),
]
cards = ''.join(f'<a class="guide-card" href="{u}"><h3>{t}</h3><p>{d}</p><span class="more">Read more</span></a>' for u, t, d in GUIDES)
q = [("", [
    ("When are the Cambridge O Level and IGCSE results for June 2027?", f"Cambridge releases IGCSE and O Level results on {CAM['res_ol']}, and AS and A Level results on {CAM['res_as']}."),
    ("What is the Cambridge entry deadline for June 2027?", f"Cambridge's final entries deadline for exam centres is {CAM['final']}. Private candidates register with the British Council or another centre, which closes earlier: in Pakistan the normal stage closes on 4 February 2027."),
    ("Can you sit O Levels without going to school?", "Yes. Anyone can register as a private candidate through an approved centre, usually the British Council, and sit the same exams as school students."),
    ("Which is better, O Level or IGCSE?", "Both are Cambridge qualifications at the same level, and universities treat them alike. O Level is common in Pakistan; IGCSE is more common in Gulf international schools. Choose the one your next school or university route expects, and check which syllabuses are open to private candidates where you live."),
])]
fs, ld = faq(q, title='Exams and Registration: Quick Answers.')
coll = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Valeem guides", "url": url, "publisher": ORG,
        "hasPart": [{"@type": "Article", "headline": t, "url": u} for u, t, d in GUIDES[:3]]}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": url}]}
main = page_hero('Guides', 'Guides for parents and students', 'Clear Answers on <em>Exams, Registration and Study.</em>',
    'Practical guides for families sitting O Level, IGCSE and A Level exams, at school or as private candidates, in Saudi Arabia, the UAE and Pakistan.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero">Book a Free Demo</a>' + WA_BTN,
    [('i-file', 'Private candidates'), ('i-calendar', 'Key dates'), ('i-globe', 'Gulf and Pakistan')], 'a-level.webp', 'A student revising at home') + f'''
<section id="all-guides">
  <div class="wrap">
    <div class="head"><p class="kicker">All guides</p><h2>Start Here.</h2></div>
    <div class="guide-cards">{cards}</div>
  </div>
</section>
<section id="june-2027" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">Key dates</p><h2>Cambridge June 2027 Series at a Glance.</h2>
    <p class="lede">The dates every O Level, IGCSE and A Level family needs. Private candidates must register earlier than the centre deadline.</p></div>
    {dates_table(CAM_ROWS)}
    <p class="note">Source: <a href="{CAM_SRC}" rel="noopener">Cambridge key dates for the June 2027 series</a>, checked 13 December 2026.</p>
  </div>
</section>
''' + form_section([], title='Need Help Planning Exams?', lede='Tell us the subjects and the exam series. A counsellor will call you to arrange a free demo and a study plan.', form_title='Register for a free trial lesson', wash=False) + fs
h = head('Guides | Valeem', 'Guides', url, 'Guides | Valeem', 'Guides', B + '/online-tuition/images/share.jpg', [coll, ld, crumbs])
write(f'{R}/guides/index.html', absimg(page(h, ' data-lead="GUIDES HUB"', 'tuition', main), 'online-tuition-saudi-arabia'))

# ---------- Private Candidate Programme ----------
url = PROG_URL
q = [("", [
    ("What is the Valeem Private Candidate Programme?", "One-to-one online preparation for students who sit O Level, IGCSE or A Level exams privately. Each subject gets a vetted teacher, and the plan works back from your exam series so the syllabus is finished in time for past papers."),
    ("Who is it for?", "Students who don't sit exams through a school: homeschoolers, students whose school doesn't offer Cambridge exams, students adding or retaking a subject, and students far from a Cambridge school. Many of our families are in Saudi Arabia."),
    ("Does Valeem register my child for the exams?", "No. You register with the British Council or another approved centre. Our guides explain the steps and dates, and the counsellor helps you keep track of them."),
    ("How much does it cost?", "It's a monthly plan per subject. The fee depends on the level, classes per week and class length. A counsellor shares it after the free demo."),
    ("Can we start in the middle of the year?", "Yes. We look at how much time is left before the series you choose and build the plan around it. If the time is too short, we say so and suggest the next series."),
])]
fs, ld = faq(q, title='Private Candidate Programme: Your Questions Answered.')
svc = {"@context": "https://schema.org", "@type": "Service", "name": "Valeem Private Candidate Programme", "serviceType": "Online exam preparation",
       "description": "One-to-one online preparation for private candidates sitting Cambridge O Level, IGCSE and A Level exams.", "provider": ORG, "url": url,
       "areaServed": [{"@type": "Country", "name": n} for n in ("Saudi Arabia", "United Arab Emirates", "Pakistan", "Qatar", "Kuwait", "Oman", "Bahrain")]}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Online Tuition", "item": B + "/online-tuition/"},
    {"@type": "ListItem", "position": 3, "name": "Private Candidate Programme", "item": url}]}
main = page_hero(f'<a href="{B}/online-tuition/">Online Tuition</a> / Private Candidate Programme', 'Online Tuition · Private candidates',
    'Sitting Exams Privately? <em>We Prepare You for Every Subject.</em>',
    'One-to-one teachers for each O Level, IGCSE or A Level subject, and a plan that works back from your exam series.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
    [('i-user', 'One teacher per subject'), ('i-calendar', 'Plan to the series'), ('i-globe', 'Gulf and Pakistan')], 'a-level.webp', 'A student preparing for exams at home') + f'''
<section id="how">
  <div class="wrap">
    <div class="head"><p class="kicker">How it works</p><h2>From First Call to Exam Day.</h2></div>
    <ol class="steps-plain">
      <li><b>Free demo and a subject check</b>We meet your child, see where they stand in each subject and agree the exam series.</li>
      <li><b>A plan that works backwards</b>We map the syllabus to the weeks left, keeping the last stretch for timed past papers.</li>
      <li><b>A vetted teacher for each subject</b>Live one-to-one classes in your time zone, with materials on our learning platform.</li>
      <li><b>Monthly progress meetings</b>You meet the teacher every month. The counsellor is there for anything in between, including registration dates.</li>
      <li><b>Exam practice</b>Timed past papers, marked the way examiners mark them, in the weeks before the exams.</li>
    </ol>
    <p class="note">Registering for the exams? Read our guides for <a href="{B}/online-tuition-saudi-arabia/private-candidate-guide/">Saudi Arabia</a>, <a href="{B}/online-tuition-uae/private-candidate-guide/">the UAE</a> and <a href="{B}/guides/o-level-private-candidate-pakistan/">Pakistan</a>.</p>
  </div>
</section>
''' + vet_section(title='Every Teacher Passes Four Checks.') + fees_section() + testimonials(keys=('fatima', 'aiza', 'zynah')) + form_section([], title='Book a Free Demo.', lede='Tell us the subjects and the exam series. A counsellor will call you to arrange a free demo and a study plan.', form_title='Register for a free trial lesson', wash=True) + fs
h = head('Private Candidate Programme | Valeem', 'Programme', url, 'Private Candidate Programme | Valeem', 'Programme', B + '/online-tuition/images/share.jpg', [svc, ld, crumbs])
write(f'{R}/private-candidate-programme/index.html', absimg(page(h, ' data-lead="PRIVATE CANDIDATE PROGRAMME" data-wa-text="Hello, I would like a free demo for the Private Candidate Programme."', 'tuition', main), 'online-tuition-saudi-arabia'))
print('built 3 private candidate guides, guides hub, private candidate programme')
