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
     # Dates checked 24 Dec 2026 on British Council Saudi Arabia "Registration dates and deadlines" (May/June 2027).
     deadline="The British Council in Saudi Arabia has published its May/June 2027 dates: for Cambridge exams, normal entries close on Friday 12 February 2027 and late stage 1 closes on Friday 9 April 2027. Registering after the normal date costs more.",
     rows=[('Registration', 'Open now on the British Council registration system'),
           ('Cambridge normal entries close', 'Friday 12 February 2027'),
           ('Cambridge late stage 1 closes', 'Friday 9 April 2027 (late fee applies)'),
           ('Pearson Edexcel', 'Normal 12 March 2027; late stage 1 13 April 2027'),
           ('OxfordAQA', 'Normal 22 February 2027; late stage 1 14 April 2027')],
     link=('British Council Saudi Arabia: registration dates and deadlines', 'https://saudiarabia.britishcouncil.org/en/exam/igcse-school/register/dates-deadlines'),
     contact='Questions about registration go to the British Council in Saudi Arabia (KSAinfo@sa.britishcouncil.org).',
     extra_q=[("Can a student at a school in Saudi Arabia also sit exams as a private candidate?", "Often, yes. Students who take an extra subject, or whose school doesn't offer it, register privately for that exam. Check with the British Council first.")],
     updated='24 December 2026', updated_iso='2026-12-24',
     lead='SAUDI PRIVATE CANDIDATE GUIDE', cc='SA', quotes=('fatima', 'affan', 'nabiha')),
 'AE': dict(slug='online-tuition-uae/private-candidate-guide', img='online-tuition-uae', the='the UAE', The='the UAE', adj='UAE',
     parent=('Tuition in the UAE', '/online-tuition-uae/'), tz='UAE time (GST, UTC+4)', id_doc='a valid passport or Emirates ID',
     centre='the British Council in the UAE (Dubai and Abu Dhabi), or a school that accepts external candidates', currency='UAE dirhams',
     # Dates checked 24 Dec 2026 on British Council UAE "Registration dates and deadlines" (May/June 2027).
     deadline="The British Council in the UAE has published its May/June 2027 dates: for Cambridge exams, regular registration runs from 7 December 2026 to Friday 12 February 2027, and low late stage registration from 13 February to Friday 9 April 2027. A school that takes external candidates may set its own dates.",
     rows=[('Cambridge regular registration', '7 December 2026 to Friday 12 February 2027'),
           ('Cambridge low late stage', '13 February to Friday 9 April 2027 (late fee applies)'),
           ('Pearson Edexcel and OxfordAQA IGCSE', 'Regular to 12 March 2027; low late stage to 13 April 2027'),
           ('Other centres', 'Schools taking external candidates set their own dates')],
     link=('British Council UAE: registration dates and deadlines', 'https://www.britishcouncil.ae/en/exam/igcse-school/register/registration-dates-deadlines'),
     contact='If your child is enrolled in a school, ask the centre whether it needs a letter from the school.',
     extra_q=[("Can a child at a UAE school sit an extra IGCSE privately?", "Usually, yes. Students often sit an extra subject, such as Urdu or Pakistan Studies, as private candidates when their school doesn't offer it. Ask the centre which documents it needs.")],
     updated='24 December 2026', updated_iso='2026-12-24',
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
     extra_q=[("Can I sit O Levels privately after leaving school in Pakistan?", "Yes. Many students in Pakistan sit O Levels and A Levels as private candidates, to retake a subject, add one, or study at their own pace. You register on the British Council SRS and pay a fee per subject."),
              ("How much does Valeem's online tuition cost in Pakistan?", "One-to-one online tuition for families in Pakistan starts from Rs 2,499 per hour, billed monthly. The exact fee depends on the level, classes per week and class length, and a counsellor shares it after the free demo. British Council exam fees are separate.")],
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
               "description": desc, "url": url, "author": ORG, "publisher": ORG, "datePublished": "2026-11-24", "dateModified": c.get("updated_iso", "2026-12-13"), "inLanguage": "en"}
    pname, ppath = c['parent']
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"},
        {"@type": "ListItem", "position": 2, "name": pname, "item": B + ppath},
        {"@type": "ListItem", "position": 3, "name": "Private candidate guide", "item": url}]}
    others = ''.join(f'<li><a href="{B}/{PC[o]["slug"]}/">Private candidates in {PC[o]["the"]}</a></li>' for o in PC if o != k) + f'<li><a href="{B}/guides/private-candidates-qatar-kuwait-bahrain-oman/">Private candidates in Qatar, Kuwait, Bahrain and Oman</a></li><li><a href="{B}/guides/o-level-a-level-exam-timeline-2027/">June 2027 exam timeline, month by month</a></li><li><a href="{B}/guides/british-council-exam-fees/">British Council exam fees explained</a></li><li><a href="{B}/guides/a-levels-without-school/">A Levels without a school</a></li><li><a href="{B}/guides/moving-back-to-pakistan-from-the-gulf/">Moving back to Pakistan from the Gulf</a></li><li><a href="{B}/guides/o-level-igcse-results-2027/">O Level and IGCSE results 2027</a></li>'
    main = page_hero(f'<a href="{B}{ppath}">{pname}</a> / Private candidate guide', 'Guide · Updated ' + c.get('updated', '13 December 2026'),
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
  (f"{B}/guides/private-candidates-qatar-kuwait-bahrain-oman/", "Private candidates in Qatar, Kuwait, Bahrain and Oman", "How each British Council office handles private entries, the ID and school letters it asks for, and the June 2027 dates."),
  (f"{B}/guides/o-level-a-level-exam-timeline-2027/", "June 2027 exam timeline, month by month", "What to do and when, from registration in December to certificates in October."),
  (f"{B}/guides/o-level-igcse-results-2027/", "O Level and IGCSE results 2027", "Release dates in January and August, how to check, what the marks mean, remarks and retakes."),
  (f"{B}/guides/british-council-exam-fees/", "British Council exam fees explained", "Where the exact 2027 amount is shown, what late entry means and each office's refund rules."),
  (f"{B}/guides/a-levels-without-school/", "Can you do A Levels without a school?", "How private entry works, which subjects suit it and where lab exams get in the way."),
  (f"{B}/guides/alternative-to-practical-o-level-science/", "Alternative to Practical: O Level sciences", "What Paper 4 asks for in Physics, Chemistry and Biology, and how to prepare without a lab."),
  (f"{B}/guides/moving-back-to-pakistan-from-the-gulf/", "Moving back to Pakistan from the Gulf", "School, board and exam options by grade, and what to sort out before you leave."),
  (f"{B}/guides/o-level-vs-igcse/", "O Level or IGCSE for Pakistani families", "How the two compare on grades, tiers and subjects, what IBCC accepts, and which O Levels Cambridge is moving to IGCSE."),
  (f"{B}/guides/igcse-vs-gcse/", "IGCSE or GCSE: the difference", "Who sets each, how 9 to 1 lines up with A* to G, and what UK universities and IBCC accept."),
  (f"{B}/guides/distance-education-saudi-arabia/", "Distance education in Saudi Arabia", "International schools, British Council private entry and Federal Board matric, with 2027 dates and official sources."),
  (f"{B}/guides/online-school-vs-homeschool-vs-tuition/", "Online school, homeschool or tuition?", "How each route works, how exams are sat, and how to check an online school is Cambridge-approved."),
  (f"{B}/guides/cambridge-homeschool-curriculum/", "A Cambridge homeschool curriculum", "The Cambridge stages from age 5 to IGCSE and O Level, why Checkpoint is closed to private candidates, and a plan by age."),
  (f"{B}/guides/ibcc-equivalence-o-level-a-level/", "IBCC equivalence for students abroad", "Which O and A Level subjects Pakistani students in the Gulf need, including Urdu, Islamiyat and Pakistan Studies."),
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
    'Practical guides for families sitting O Level, IGCSE and A Level exams, at school or as private candidates, in Saudi Arabia, the UAE, Pakistan and the rest of the Gulf.',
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
    ("How much does it cost?", "One-to-one tuition starts from $9 per hour, billed as a monthly plan per subject. The exact fee depends on the level, classes per week and class length. A counsellor shares it after the free demo."),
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
    <p class="note">Registering for the exams? Read our guides for <a href="{B}/online-tuition-saudi-arabia/private-candidate-guide/">Saudi Arabia</a>, <a href="{B}/online-tuition-uae/private-candidate-guide/">the UAE</a>, <a href="{B}/guides/o-level-private-candidate-pakistan/">Pakistan</a>, and <a href="{B}/guides/private-candidates-qatar-kuwait-bahrain-oman/">Qatar, Kuwait, Bahrain and Oman</a>. The <a href="{B}/guides/o-level-a-level-exam-timeline-2027/">June 2027 timeline</a> shows what to do each month, and our guide to <a href="{B}/guides/a-levels-without-school/">A Levels without a school</a> covers the route after O Level.</p>
  </div>
</section>
''' + vet_section(title='Every Teacher Passes Four Checks.') + fees_section() + testimonials(keys=('fatima', 'aiza', 'zynah')) + form_section([], title='Book a Free Demo.', lede='Tell us the subjects and the exam series. A counsellor will call you to arrange a free demo and a study plan.', form_title='Register for a free trial lesson', wash=True) + fs
h = head('Private Candidate Programme | Valeem', 'Programme', url, 'Private Candidate Programme | Valeem', 'Programme', B + '/online-tuition/images/share.jpg', [svc, ld, crumbs])
write(f'{R}/private-candidate-programme/index.html', absimg(page(h, ' data-lead="PRIVATE CANDIDATE PROGRAMME" data-wa-text="Hello, I would like a free demo for the Private Candidate Programme."', 'tuition', main), 'online-tuition-saudi-arabia'))
print('built 3 private candidate guides, guides hub, private candidate programme')

# ---------- IBCC equivalence guide for Pakistani students abroad ----------
url = f'{B}/guides/ibcc-equivalence-o-level-a-level/'
IBCC_SRC = 'https://ibcc.edu.pk/wp-content/uploads/2024/08/E2-British.pdf'
CAM_PK = 'https://www.cambridgeinternational.org/Images/505904-destination-pakistan-brochure.pdf'
q = [("", [
    ("What is IBCC equivalence?", "The Inter Boards Coordination Commission (IBCC) in Pakistan converts O Level and A Level results into their local equivalents: O Level to the Secondary School Certificate (Matric) and A Level to the Higher Secondary School Certificate (Intermediate). Pakistani universities and medical and engineering admissions ask for it."),
    ("How many O Level subjects are needed for IBCC equivalence?", "Students who sit O Levels in Pakistan need eight subjects, including English, Mathematics, Urdu, Islamiyat and Pakistan Studies as compulsory subjects, plus three electives. Students who sit O Levels abroad need five subjects, including English and Mathematics."),
    ("Does a Pakistani student in Saudi Arabia or the UAE need Urdu, Islamiyat and Pakistan Studies?", "It depends on where they sit A Levels. If O Level is taken abroad and A Level in Pakistan, or the other way round, IBCC requires Urdu, Islamiyat and Pakistan Studies at O Level. Families planning a move back to Pakistan for A Level or university should plan these three subjects early."),
    ("Are dual or foreign nationals exempt?", "Yes. IBCC exempts dual and foreign nationals from Urdu, Islamiyat and Pakistan Studies, and notes the foreign nationality on the equivalence certificate."),
    ("Which A Level subjects are needed for medicine or engineering in Pakistan?", "For the pre-medical group: Physics, Chemistry and Biology. For pre-engineering: Physics, Chemistry and Mathematics. For computer science: Physics, Computer Science and Mathematics. The matching science subjects are also expected at O Level."),
    ("What documents does IBCC ask for?", "The fee receipt, original O and A Level certificates with attested copies, the candidate's CNIC, B-Form or birth certificate, a parent's CNIC and, for studies abroad, a passport copy with visas covering the study period. Statements of results older than six months and downloaded results are not accepted."),
    ("Can my child take Urdu, Islamiyat or Pakistan Studies online from abroad?", "Yes. Valeem teaches O Level Urdu, Islamiyat and Pakistan Studies one-to-one online for families in Saudi Arabia, the UAE and across the Gulf, and students can sit the exams as private candidates through the British Council.", ("Islamiyat", B + "/online-tuition/o-level-islamiyat-2058/")),
])]
fs, ld = faq(q, title='IBCC Equivalence: Your Questions Answered.')
article = {"@context": "https://schema.org", "@type": "Article", "headline": "IBCC equivalence for O Level and A Level students abroad: which subjects you need",
           "description": "Which O Level and A Level subjects Pakistani students in Saudi Arabia, the UAE and the Gulf need for IBCC equivalence, including when Urdu, Islamiyat and Pakistan Studies are required.",
           "url": url, "author": ORG, "publisher": ORG, "datePublished": "2026-12-13", "dateModified": "2026-12-13", "inLanguage": "en"}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": B + "/guides/"},
    {"@type": "ListItem", "position": 3, "name": "IBCC equivalence", "item": url}]}
rows = [('O Level in Pakistan', 'Eight subjects: English, Mathematics, Urdu, Islamiyat and Pakistan Studies, plus three electives'),
        ('O Level abroad', 'Five subjects, including English and Mathematics'),
        ('O Level abroad, A Level in Pakistan (or the reverse)', 'Urdu, Islamiyat and Pakistan Studies must be passed at O Level'),
        ('Dual or foreign nationals', 'Exempt from Urdu, Islamiyat and Pakistan Studies'),
        ('A Level, pre-medical', 'Physics, Chemistry and Biology'),
        ('A Level, pre-engineering', 'Physics, Chemistry and Mathematics')]
main = page_hero(f'<a href="{B}/guides/">Guides</a> / IBCC equivalence', 'Guide · Pakistani families abroad',
    'IBCC Equivalence for O and A Levels: <em>Which Subjects You Need.</em>',
    'Planning university in Pakistan after O or A Levels in Saudi Arabia or the Gulf? The subjects your child takes now decide whether IBCC equivalence is straightforward later.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
    [('i-file', 'IBCC rules'), ('i-globe', 'Gulf families'), ('i-user', 'Urdu, Islamiyat, Pak Studies')], 'a-level.webp', 'A student planning her subjects') + f'''
<section id="rules">
  <div class="wrap">
    <div class="head"><p class="kicker">The rules at a glance</p><h2>What IBCC Asks For.</h2>
    <p class="lede">The single most common surprise: a student who takes O Levels in Riyadh or Dubai and then moves to Pakistan for A Levels must have passed Urdu, Islamiyat and Pakistan Studies.</p></div>
    {dates_table(rows).replace('<th>What</th><th>When</th>', '<th>Situation</th><th>What IBCC requires</th>')}
    <p class="note">Sources: <a href="{IBCC_SRC}" rel="noopener">IBCC, equivalence of British system qualifications</a> and <a href="{CAM_PK}" rel="noopener">Cambridge, Destination Pakistan</a>. Rules can change, so check <a href="https://ibcc.edu.pk" rel="noopener">ibcc.edu.pk</a> before you choose subjects.</p>
  </div>
</section>
<section id="plan" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">Planning ahead</p><h2>Three Questions to Settle in Grade 8 or 9.</h2></div>
    <ol class="steps-plain">
      <li><b>Where will your child sit A Levels?</b>If there is any chance it will be in Pakistan, plan Urdu, Islamiyat and Pakistan Studies at O Level now.</li>
      <li><b>Which university route?</b>Medicine needs Physics, Chemistry and Biology; engineering needs Physics, Chemistry and Mathematics. Choose the O Level sciences to match.</li>
      <li><b>Does the school offer the subjects?</b>Many Gulf schools don't teach Urdu, Islamiyat or Pakistan Studies. Students can study them online and sit them as private candidates. O Level or IGCSE versions both count: see <a href="{B}/guides/o-level-vs-igcse/">O Level or IGCSE</a>.</li>
    </ol>
    <div class="cta-row"><a class="btn btn-ghost" href="{B}/online-tuition/o-level-islamiyat-2058/">O Level Islamiyat</a> <a class="btn btn-ghost" href="{B}/online-tuition/o-level-urdu-3247/">O Level Urdu</a> <a class="btn btn-ghost" href="{B}/online-tuition/o-level-pakistan-studies-2059/">O Level Pakistan Studies</a> <a class="btn btn-ghost" href="{B}/guides/moving-back-to-pakistan-from-the-gulf/">Moving Back to Pakistan</a></div>
  </div>
</section>
''' + testimonials(keys=('affan', 'nabiha', 'fatima')) + form_section([], title='Plan the Right Subjects With Us.', lede='Tell us your child\'s grade and plans. A counsellor will call you to arrange a free demo and a subject plan.', form_title='Register for a free trial lesson', wash=False) + fs
h = head('IBCC Equivalence | Valeem', 'IBCC', url, 'IBCC Equivalence | Valeem', 'IBCC', B + '/online-tuition-saudi-arabia/images/share.jpg', [article, ld, crumbs])
write(f'{R}/guides/ibcc-equivalence-o-level-a-level/index.html', absimg(page(h, ' data-lead="IBCC GUIDE"', 'tuition', main), 'online-tuition-saudi-arabia'))
print('built IBCC guide')

# ---------- Private candidates in Qatar, Kuwait, Bahrain and Oman (one guide) ----------
# Checked 14 Dec 2026 against the British Council private candidate pages for Qatar, Kuwait, Bahrain and Oman,
# the British Council international schools registration page (generic June windows) and Cambridge key dates (CAM_SRC).
# No office had published May/June 2027 closing dates on 14 Dec 2026, so the page says "confirm" instead of giving dates.
url = f'{B}/guides/private-candidates-qatar-kuwait-bahrain-oman/'
G4 = dict(
    qa='https://www.britishcouncil.qa/en/exam/igcse-school/register/private-candidates',
    kw='https://www.britishcouncil.com.kw/en/exam/school/how-register/private-candidates',
    bh='https://www.britishcouncil.bh/en/exam/school/register/private-candidates',
    om='https://www.britishcouncil.om/en/exam/school-exams/register/private-candidates',
    gen='https://internationalschools.britishcouncil.org/students/private-candidates/registration')
q = [("", [
    ("Can my child sit IGCSE or O Level exams as a private candidate in Qatar, Kuwait, Bahrain or Oman?", "Yes. The British Council office in each country enters private candidates for Cambridge exams, and for Pearson Edexcel too. Qatar, Kuwait and Oman also list OxfordAQA. The rules on age, ID and school letters differ from country to country, so read your own office's page before you register."),
    ("Is there an age rule for private candidates in Qatar?", "Yes. The British Council in Qatar says private candidates for school exams must be 18 or over. A younger student needs approval, or a No Objection Letter, from the Ministry of Education and Higher Education first, and the office does not process a minor's entry without it."),
    ("What does the British Council in Kuwait ask for?", "A private candidate must be at least 16 at the time of the exam. Along with a Civil ID or passport, you submit three passport photos and either a school leaving certificate or a No Objection Letter from the school, signed and stamped by the principal. The British Council notes that equivalence from Kuwait's Ministry of Private Education needs 11 years of schooling."),
    ("How do I register in Bahrain?", "Cambridge entries are made online on the British Council School Registration System. Pearson Edexcel entries use a printed form. You then take the form, two recent passport photos and a copy of your passport or CPR card to the British Council office and pay there. Your entry is only processed once you have paid."),
    ("How do I register in Oman?", "Start your entry on the British Council School Registration System, then contact the British Council call centre or customer service in Muscat to register and pay. A parent or guardian creates the account for a candidate under 18 and gives consent. Bring your original ID and Statement of Entry to every exam."),
    ("When do entries close for the May/June 2027 exams?", f"Each office sets its own closing date, a few weeks before Cambridge's final entries deadline of {CAM['final']}. On 14 December 2026 none of the four offices had published its May/June 2027 dates. Expect normal entries to close in February 2027, with late entries after that for an extra fee, and confirm with your office."),
    ("When are the June 2027 results?", f"Cambridge releases IGCSE and O Level results on {CAM['res_ol']}, and AS and A Level results on {CAM['res_as']}."),
    ("Does Valeem register students for exams?", "No. Families register directly with the British Council. Valeem prepares the student: a one-to-one teacher for each subject, with classes booked in your local time and a plan that works back from the exam series."),
])]
fs, ld = faq(q, title='Private Candidates in Qatar, Kuwait, Bahrain and Oman: Your Questions Answered.')
desc = "How private candidate entries for IGCSE, O Level and A Level work at the British Council in Qatar, Kuwait, Bahrain and Oman: age rules, ID, school letters and June 2027 dates."
article = {"@context": "https://schema.org", "@type": "Article", "headline": "Private candidates in Qatar, Kuwait, Bahrain and Oman: IGCSE, O Level and A Level (2027)",
           "description": desc, "url": url, "author": ORG, "publisher": ORG, "datePublished": "2026-12-14", "dateModified": "2026-12-14", "inLanguage": "en"}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": B + "/guides/"},
    {"@type": "ListItem", "position": 3, "name": "Private candidates in Qatar, Kuwait, Bahrain and Oman", "item": url}]}
cmp_rows = [
    ('Qatar', 'Cambridge, Pearson Edexcel, OxfordAQA', 'Online on the SRS, then pay in person at Customer Services, Al Sadd', 'Valid Qatar ID; signed declaration form', '18 and over, or Ministry approval / No Objection Letter for younger students'),
    ('Kuwait', 'Cambridge, Pearson Edexcel, OxfordAQA', 'Online on the SRS (British Council Kuwait City); pay online, or by cash or KNET at the office within one working day', 'Civil ID or passport; three photos; school leaving certificate or No Objection Letter', 'At least 16 on exam day; a parent registers under-18s'),
    ('Bahrain', 'Cambridge, Pearson Edexcel', 'Cambridge online on the SRS; Edexcel on a printed form; pay at the office', 'Passport or CPR card copy; two recent photos', 'Ask the office'),
    ('Oman', 'Cambridge, Pearson Edexcel, OxfordAQA', 'Start on the SRS, then register and pay with the Muscat call centre or customer service', 'Valid ID, used again on exam day', 'A parent creates the account and consents for under-18s'),
]
cmp_tr = ''.join(f'<tr><td><b>{a}</b></td><td data-label="Boards">{b_}</td><td data-label="How you register">{c_}</td><td data-label="ID and papers">{d_}</td><td data-label="Age">{e_}</td></tr>' for a, b_, c_, d_, e_ in cmp_rows)
cmp_table = f'<div class="dates-wrap"><table class="dates stack"><thead><tr><th>Country</th><th>Boards</th><th>How you register</th><th>ID and papers</th><th>Age</th></tr></thead><tbody>{cmp_tr}</tbody></table></div>'
win_rows = [('Registration opens', 'Around late November to January'),
            ('Normal entries close', f"February 2027, set by each office before Cambridge's {CAM['final']} deadline (not yet published on 14 December 2026)"),
            ('Late entries', 'After the normal date, for an extra fee, until the office closes late entries'),
            ('Exams', 'Late April to ' + CAM['exams_end']),
            ('IGCSE and O Level results', CAM['res_ol']),
            ('AS and A Level results', CAM['res_as'])]
main = page_hero(f'<a href="{B}/guides/">Guides</a> / Qatar, Kuwait, Bahrain and Oman', 'Guide · Updated 14 December 2026',
    'Private Candidates in <em>Qatar, Kuwait, Bahrain and Oman.</em>',
    'Yes, your child can sit IGCSE, O Level or A Level exams privately in all four countries, through the British Council. The steps differ: Qatar sets an 18+ rule unless the Ministry approves, Kuwait asks for a school letter, Bahrain takes papers at its office and Oman registers by phone. Entries for June 2027 close around February.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
    [('i-globe', 'Four countries'), ('i-file', 'ID and school letters'), ('i-calendar', 'June 2027 dates')], 'a-level.webp', 'A student revising for her exams at home') + f'''
<section id="compare">
  <div class="wrap">
    <div class="head"><p class="kicker">Country by country</p><h2>How Each British Council Office Handles Private Entries.</h2>
    <p class="lede">Every office uses the British Council School Registration System (SRS) for Cambridge entries, but what happens next, and who is allowed to enter, is set locally.</p></div>
    {cmp_table}
    <p class="note">Sources, checked 14 December 2026: British Council <a href="{G4['qa']}" rel="noopener">Qatar</a>, <a href="{G4['kw']}" rel="noopener">Kuwait</a>, <a href="{G4['bh']}" rel="noopener">Bahrain</a> and <a href="{G4['om']}" rel="noopener">Oman</a> private candidate pages. Rules can change, so read your office's page before you register.</p>
  </div>
</section>

<section id="dates" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">Key dates</p><h2>The June 2027 Series in the Gulf.</h2>
    <p class="lede">None of the four offices had published May/June 2027 closing dates on 14 December 2026. Plan on registering in January and early February, and check your office's dates page every week from January.</p></div>
    {dates_table(win_rows)}
    <p class="note">Sources: <a href="{CAM_SRC}" rel="noopener">Cambridge key dates for the June 2027 series</a> and the <a href="{G4['gen']}" rel="noopener">British Council private candidate registration page</a>. Fees are charged per subject in local currency, late entries cost more, and each office has its own withdrawal and refund rules.</p>
  </div>
</section>

<section id="watch">
  <div class="wrap">
    <div class="head"><p class="kicker">Before you register</p><h2>Four Things Families Get Caught On.</h2></div>
    <ol class="steps-plain">
      <li><b>The Qatar age rule</b>A Grade 9 or 10 student in Doha can't simply enter online. Ask for the Ministry of Education and Higher Education approval or No Objection Letter early, because the British Council won't process a minor's entry without it.</li>
      <li><b>The Kuwait school letter</b>A student still enrolled at a Kuwait school needs a No Objection Letter on the school's letterhead, signed and stamped by the principal, or a school leaving certificate. Ask the school weeks before the deadline.</li>
      <li><b>Paying on time</b>No office processes an entry until it is paid. In Kuwait, offline payment is due within one working day; in Qatar and Bahrain you pay in person at the office.</li>
      <li><b>Boards and subjects</b>Not every board or subject is offered in every country: Bahrain's page lists Cambridge and Pearson Edexcel only. Check that your subject, for example O Level Urdu 3247 or Islamiyat 2058, is on your office's list before you plan the year.</li>
    </ol>
    <div class="cta-row"><a class="btn btn-ghost" href="{PROG_URL}">About the Private Candidate Programme</a></div>
  </div>
</section>

<section id="subjects" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">Popular subjects</p><h2>What Pakistani Families in the Gulf Study Privately.</h2>
    <p class="lede">Many Gulf schools don't teach Urdu, Islamiyat or Pakistan Studies, which IBCC can require for a later move to Pakistan. Students study them online and sit them privately. Our <a href="{B}/guides/ibcc-equivalence-o-level-a-level/">IBCC guide</a> explains when they are needed.</p></div>
{subj_links()}
  </div>
</section>

''' + testimonials(keys=('fatima', 'mahrukh', 'aiza')) + form_section([], title="Plan Your Child's Exams With Us.", lede='Tell us the country, subjects and exam series. A counsellor will call you to arrange a free demo and a study plan.', form_title='Register for a free trial lesson', wash=False) + fs + f'''
<section id="other-guides" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">More guides</p><h2>Private Candidate Guides by Country.</h2></div>
    <ul class="subj">{''.join(f'<li><a href="{B}/{PC[o]["slug"]}/">Private candidates in {PC[o]["the"]}</a></li>' for o in PC)}<li><a href="{B}/guides/o-level-a-level-exam-timeline-2027/">June 2027 exam timeline, month by month</a></li><li><a href="{B}/guides/">All guides</a></li></ul>
  </div>
</section>
'''
h = head('Private Candidates: Qatar, Kuwait, Bahrain, Oman | Valeem', desc, url, 'Private Candidates: Qatar, Kuwait, Bahrain, Oman | Valeem', desc,
         B + '/online-tuition-uae/images/share.jpg', [article, ld, crumbs])
write(f'{R}/guides/private-candidates-qatar-kuwait-bahrain-oman/index.html', absimg(page(h, ' data-lead="GULF4 PRIVATE CANDIDATE GUIDE"', 'tuition', main), 'online-tuition-uae'))
print('built Qatar/Kuwait/Bahrain/Oman guide')

# ---------- Month-by-month timeline, registration to results (June 2027 series) ----------
# Checked 15 Dec 2026: Cambridge key dates June 2027 (international) and November 2027, Cambridge monthly calendar 2027,
# British Council Pakistan registration, exam-day, FAQ and results pages.
# The British Council Pakistan page gives the Pearson Edexcel normal stage as "Monday, 12 March 2027", but 12 March 2027
# is a Friday, so this page says "March, confirm" for Edexcel. Recheck after the British Council corrects it.
url = f'{B}/guides/o-level-a-level-exam-timeline-2027/'
TL = dict(
    cal='https://www.cambridgeinternational.org/Images/766690-monthly-calendar-2027-international-.pdf',
    jun='https://www.cambridgeinternational.org/Images/766680-key-dates-for-june-2027-series-international-.pdf',
    nov='https://www.cambridgeinternational.org/Images/766681-key-dates-for-november-2027-series-international-.pdf',
    reg='https://www.britishcouncil.pk/exam/international-schools-igcse-a-levels/private-candidates/registration',
    day='https://www.britishcouncil.pk/exam/international-schools-igcse-a-levels/private-candidates/exam-day')
q = [("", [
    ("When do the May/June 2027 O Level and A Level exams start and finish?", f"Cambridge's timetabled exams run from 26 April to {CAM['exams_end']}. Your child's own dates depend on the subjects, the papers and the timetable for your country, so use the timetable your exam centre gives you."),
    ("What is the last date to register for O Levels in Pakistan for June 2027?", "For Cambridge exams, the British Council in Pakistan closes its normal stage on Thursday 4 February 2027 and late stage 1 on Wednesday 17 March 2027. The payment has to arrive by the deadline too. A payment made after it counts as late."),
    ("When will we get the Statement of Entry?", "The British Council in Pakistan issues the Statement of Entry and venue letter two to three weeks before the series starts, so expect them in the first half of April 2027. Check the name, date of birth, subjects and paper numbers the day they arrive."),
    ("When are the O Level and A Level results in 2027?", f"AS and A Level results come out on {CAM['res_as']}. IGCSE and O Level results come out on {CAM['res_ol']}."),
    ("Can we ask for a paper to be checked again?", "Yes, through the centre that entered your child. Cambridge's deadline for enquiries about June 2027 results is 20 September 2027. Your centre needs the request before that, so ask for its own closing date in results week."),
    ("If a result is disappointing, can my child retake in October/November 2027?", f"Yes, if the subject is offered in that series. Cambridge's entry deadline for students retaking a syllabus they sat in June 2027 is 21 September 2027, about five weeks after O Level results. Private candidates register earlier than that. For a subject your child is sitting for the first time, normal entries close on 16 August 2027, the day before O Level results, and late entries cost more."),
    ("Is it too late to start preparing in January?", "It depends on the subject and how much of the syllabus is already covered. Ask a teacher to check your child against the syllabus before you pay for the entry. With a large gap, the October/November series or fewer subjects in June can be the better plan."),
])]
fs, ld = faq(q, title='The June 2027 Series: Your Questions Answered.')
desc = "A month-by-month timeline for the Cambridge June 2027 O Level, IGCSE and A Level series: registration, entries, exams, results, remarks, retakes and certificates."
article = {"@context": "https://schema.org", "@type": "Article", "headline": "June 2027 O Level, IGCSE and A Level timeline: registration to results, month by month",
           "description": desc, "url": url, "author": ORG, "publisher": ORG, "datePublished": "2026-12-15", "dateModified": "2026-12-24", "inLanguage": "en"}
crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": B + "/guides/"},
    {"@type": "ListItem", "position": 3, "name": "June 2027 exam timeline", "item": url}]}
mrows = [
    ('December 2026', 'Private registration is already open in Pakistan on the British Council system.', 'Settle the subjects and syllabus codes. Check that the ID is valid: a CNIC or B-Form in Pakistan, a passport or residence ID elsewhere.'),
    ('January 2027', 'Other British Council offices publish their own closing dates.', 'Register early. If your child needs extra time or other exam support, tell the centre now, with the medical or school evidence.'),
    ('February 2027', "4 February: normal stage closes in Pakistan (Cambridge). 12 February: normal entries close with British Council Saudi Arabia and the UAE (Cambridge). 21 February: Cambridge's final entries and access arrangements deadline for centres.", 'Pay before the closing date, not on it. Finish the last new topics and start timed papers.'),
    ('March 2027', '17 March: late stage 1 closes in Pakistan (Cambridge). Some speaking and practical tests begin.', 'Sit one full mock per subject. Ask the centre about any practical or speaking test dates.'),
    ('April 2027', '17 April: Cambridge stops taking late entries from centres. 26 April: exams begin.', 'Get the Statement of Entry and check every line. Print the timetable and mark any two papers on the same day.'),
    ('May 2027', 'Main run of written papers.', 'Keep revision to the next paper. Bring the original ID and a printed Statement of Entry each time.'),
    ('June 2027', f"{CAM['exams_end'].replace(' 2027', '')}: last timetabled exam.", 'If illness affected a paper, tell the centre at once. It has only seven days after the last exam in that syllabus to apply for special consideration.'),
    ('July 2027', f"{CAM['res_as'].replace(' 2027', '')}: AS and A Level results.", 'Have the online results login ready before the day.'),
    ('August 2027', f"16 August: Cambridge's normal entries close for new subjects in the November series. {CAM['res_ol'].replace(' 2027', '')}: IGCSE and O Level results.", 'Compare the result with what the next school or university needs. Decide on remarks and retakes in the first week.'),
    ('September 2027', '20 September: last day for enquiries about results. 21 September: last day for November retake entries. Both are for centres.', 'Send requests to your centre well before these dates.'),
    ('October 2027', 'Late October: Cambridge sends out certificates.', 'Ask your centre how certificates are delivered, and keep them safe for IBCC or university applications.'),
]
mtr = ''.join(f'<tr><td><b>{a}</b></td><td data-label="What happens">{b_}</td><td data-label="What to do">{c_}</td></tr>' for a, b_, c_ in mrows)
mtable = f'<div class="dates-wrap"><table class="dates stack"><thead><tr><th>Month</th><th>What happens</th><th>What your family does</th></tr></thead><tbody>{mtr}</tbody></table></div>'
brows = [('Cambridge', 'Thursday 4 February 2027', 'Wednesday 17 March 2027'),
         ('OxfordAQA', 'Monday 22 February 2027', 'Wednesday 14 April 2027'),
         ('Pearson Edexcel', 'March 2027 (confirm the day with the British Council)', 'Tuesday 13 April 2027')]
btr = ''.join(f'<tr><td><b>{a}</b></td><td data-label="Normal stage closes">{b_}</td><td data-label="Late stage closes">{c_}</td></tr>' for a, b_, c_ in brows)
btable = f'<div class="dates-wrap"><table class="dates stack"><thead><tr><th>Board</th><th>Normal stage closes</th><th>Late stage closes</th></tr></thead><tbody>{btr}</tbody></table></div>'
main = page_hero(f'<a href="{B}/guides/">Guides</a> / June 2027 timeline', 'Guide · Updated 24 December 2026',
    'O Level, IGCSE and A Level <em>June 2027 Timeline,</em> Month by Month.',
    'Register by early February 2027, sit the exams between 26 April and 11 June, and collect results on 28 July (AS and A Level) or 17 August (IGCSE and O Level). Remark and November retake requests close around 20 September. Here is what happens each month for Cambridge students, and what to do about it.',
    '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN,
    [('i-calendar', 'December to October'), ('i-file', 'Official dates'), ('i-clip', 'What to do each month')], 'a-level.webp', 'A student planning her revision at home') + f'''
<section id="timeline">
  <div class="wrap">
    <div class="head"><p class="kicker">The whole series</p><h2>From Registration to Certificates.</h2>
    <p class="lede">School students are entered by their school, so ask the exams officer for the internal cut-off, which comes before Cambridge's. Private candidates register themselves.</p></div>
    {mtable}
    <p class="note">Sources, checked 15 December 2026: Cambridge key dates for the <a href="{TL['jun']}" rel="noopener">June 2027</a> and <a href="{TL['nov']}" rel="noopener">November 2027</a> series, its <a href="{TL['cal']}" rel="noopener">2027 monthly calendar</a>, and British Council Pakistan pages on <a href="{TL['reg']}" rel="noopener">registration</a> and <a href="{TL['day']}" rel="noopener">exam day</a>. Cambridge's dates are for exam centres, and your centre will need things from you sooner.</p>
  </div>
</section>

<section id="boards" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">Private candidates in Pakistan</p><h2>Closing Dates Differ by Exam Board.</h2>
    <p class="lede">A student mixing boards, such as Cambridge Urdu with Edexcel Maths, has more than one deadline to meet. These are the British Council Pakistan dates for May/June 2027.</p></div>
    {btable}
    <p class="note">Living in the Gulf? Each office sets its own dates. See the guides for <a href="{B}/online-tuition-saudi-arabia/private-candidate-guide/">Saudi Arabia</a>, <a href="{B}/online-tuition-uae/private-candidate-guide/">the UAE</a> and <a href="{B}/guides/private-candidates-qatar-kuwait-bahrain-oman/">Qatar, Kuwait, Bahrain and Oman</a>.</p>
  </div>
</section>

<section id="pinch">
  <div class="wrap">
    <div class="head"><p class="kicker">Plan around these</p><h2>Three Tight Spots in the Calendar.</h2></div>
    <ol class="steps-plain">
      <li><b>Entries close before mock results settle</b>The normal stage in Pakistan ends in early February, when many students are still finishing the syllabus. Get an honest view of each subject in January, so you enter only what your child can be ready for.</li>
      <li><b>Normal entries for new November subjects close a day before O Level results</b>First-time November entries are on time until 16 August, and O Level results arrive on 17 August. After that they count as late until Cambridge stops taking them on 21 September. If your child might add a new subject in November, decide before results day.</li>
      <li><b>Retakes have about five weeks</b>The later 21 September deadline is only for a syllabus your child sat in June. Remark requests close a day earlier, so you may have to choose a retake before a remark comes back.</li>
    </ol>
    <div class="cta-row"><a class="btn btn-ghost" href="{PROG_URL}">About the Private Candidate Programme</a></div>
  </div>
</section>

<section id="subjects" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">By subject</p><h2>Plan Each Subject's Papers.</h2>
    <p class="lede">See what each syllabus covers and where students need the most help.</p></div>
{subj_links()}
  </div>
</section>

''' + testimonials(keys=('ansari', 'nabiha', 'dua')) + form_section([], title='Start With a Free Demo.', lede='Tell us the subjects and the exam series. A counsellor will call you to arrange a free demo and a plan that fits the months you have left.', form_title='Register for a free trial lesson', wash=False) + fs + f'''
<section id="other-guides" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">More guides</p><h2>Read Next.</h2></div>
    <ul class="subj">{''.join(f'<li><a href="{B}/{PC[o]["slug"]}/">Private candidates in {PC[o]["the"]}</a></li>' for o in PC)}<li><a href="{B}/guides/o-level-igcse-results-2027/">O Level and IGCSE results 2027</a></li><li><a href="{B}/guides/ibcc-equivalence-o-level-a-level/">IBCC equivalence for students abroad</a></li><li><a href="{B}/guides/o-level-vs-igcse/">O Level or IGCSE for Pakistani families</a></li><li><a href="{B}/guides/igcse-vs-gcse/">IGCSE or GCSE: the difference</a></li><li><a href="{B}/guides/">All guides</a></li></ul>
  </div>
</section>
'''
h = head('June 2027 Exam Timeline | Valeem', desc, url, 'June 2027 Exam Timeline | Valeem', desc,
         B + '/online-tuition-saudi-arabia/images/share.jpg', [article, ld, crumbs])
write(f'{R}/guides/o-level-a-level-exam-timeline-2027/index.html', absimg(page(h, ' data-lead="JUNE 2027 TIMELINE GUIDE"', 'tuition', main), 'online-tuition-saudi-arabia'))
print('built June 2027 timeline guide')

exec(open(os.path.join(HERE, 'guides_more.py')).read())
