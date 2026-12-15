# =====================================================================
# GUIDES, 15 Dec 2026: British Council exam fees; Alternative to Practical; A Levels without a school;
# moving back to Pakistan from the Gulf. Exec'd from guides_block.py (same helpers, same page layout).
# Sources read 15 Dec 2026:
# - British Council Pakistan registration, refunds and remarks pages; UAE, Bahrain and Kuwait refund pages; British Council
#   international registration page. No office publishes a 2027 per-subject list openly, so no amounts are given. The fee PDFs
#   for Kuwait (undated) and Qatar (2015) are old and not used. The Saudi refund page covers Cambridge English only, not O Level.
#   British Council Pakistan's two pages differ on the deduction before the deadline (PKR 1,500 per subject vs 25%): both shown.
# - Cambridge syllabuses 5054, 5070, 5090 (2026-2028), 9709 (2026-2027), 9700/9701/9702 (2025-2027), 9708 (2026-2028).
# - Cambridge Handbook 2027 s2.1 and private candidate help pages; British Council Pakistan guide to making entries (Nov 2026).
# - IBCC form E2 (British), British system page, equivalence FAQs and US High School Diploma page.
# =====================================================================
GUIDE_DATE, GUIDE_ISO = '15 December 2026', '2026-12-15'
HERO_CTA = '<a class="btn btn-primary" href="#demo" data-cta="hero" data-prog="Online Tuition: IGCSE, O Level or A Level">Book a Free Demo</a>' + WA_BTN


def g_table(headers, rows):
    tr = ''.join('<tr><td><b>' + r_[0] + '</b></td>' + ''.join(f'<td data-label="{h_}">{c_}</td>' for h_, c_ in zip(headers[1:], r_[1:])) + '</tr>' for r_ in rows)
    return '<div class="dates-wrap"><table class="dates stack"><thead><tr>' + ''.join(f'<th>{h_}</th>' for h_ in headers) + f'</tr></thead><tbody>{tr}</tbody></table></div>'


def g_sec(sid, kicker, h2, body, lede='', wash=False):
    return f'''
<section id="{sid}"{' class="wash"' if wash else ''}>
  <div class="wrap">
    <div class="head"><p class="kicker">{kicker}</p><h2>{h2}</h2>{f'<p class="lede">{lede}</p>' if lede else ''}</div>
    {body}
  </div>
</section>
'''


def g_steps(items):
    return '<ol class="steps-plain">' + ''.join(f'<li><b>{a}</b>{b_}</li>' for a, b_ in items) + '</ol>'


def g_cards(items):
    return '<div class="guide-cards">' + ''.join(f'<div class="guide-card"><h3>{a}</h3><p>{b_}</p></div>' for a, b_ in items) + '</div>'


def g_page(slug, crumb, h1, answer, pills, sections, qs, faq_title, headline, desc, lead, quotes, form_title, form_lede, related, alt):
    url = f'{B}/guides/{slug}/'
    fs, ld = faq([("", qs)], title=faq_title)
    article = {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc, "url": url,
               "author": ORG, "publisher": ORG, "datePublished": GUIDE_ISO, "dateModified": GUIDE_ISO, "inLanguage": "en"}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Valeem", "item": B + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": B + "/guides/"},
        {"@type": "ListItem", "position": 3, "name": crumb, "item": url}]}
    rel = ''.join(f'<li><a href="{B}{u}">{t}</a></li>' for t, u in related)
    main = page_hero(f'<a href="{B}/guides/">Guides</a> / {crumb}', f'Guide · Updated {GUIDE_DATE}', h1, answer, HERO_CTA, pills, 'a-level.webp', alt) \
        + sections + testimonials(keys=quotes) \
        + form_section([], title=form_title, lede=form_lede, form_title='Register for a free trial lesson', wash=False) + fs \
        + g_sec('other-guides', 'More guides', 'Read Next.', f'<ul class="subj">{rel}<li><a href="{B}/guides/">All guides</a></li></ul>', wash=True)
    h = head(f'{crumb} | Valeem', desc, url, f'{crumb} | Valeem', desc, B + '/online-tuition-saudi-arabia/images/share.jpg', [article, ld, crumbs])
    write(f'{R}/guides/{slug}/index.html', absimg(page(h, f' data-lead="{lead}"', 'tuition', main), 'online-tuition-saudi-arabia'))
    print('built guide', slug)


REL = {
    'fees': ('British Council exam fees explained', '/guides/british-council-exam-fees/'),
    'time': ('June 2027 exam timeline, month by month', '/guides/o-level-a-level-exam-timeline-2027/'),
    'atp': ('Alternative to Practical for O Level sciences', '/guides/alternative-to-practical-o-level-science/'),
    'alev': ('A Levels without a school', '/guides/a-levels-without-school/'),
    'move': ('Moving back to Pakistan from the Gulf', '/guides/moving-back-to-pakistan-from-the-gulf/'),
    'ibcc': ('IBCC equivalence for students abroad', '/guides/ibcc-equivalence-o-level-a-level/'),
    'pk': ('Private candidates in Pakistan', '/guides/o-level-private-candidate-pakistan/'),
    'sa': ('Private candidates in Saudi Arabia', '/online-tuition-saudi-arabia/private-candidate-guide/'),
    'ae': ('Private candidates in the UAE', '/online-tuition-uae/private-candidate-guide/'),
    'g4': ('Private candidates in Qatar, Kuwait, Bahrain and Oman', '/guides/private-candidates-qatar-kuwait-bahrain-oman/'),
}
BCPK = 'https://www.britishcouncil.pk/exam/international-schools-igcse-a-levels/private-candidates'

# ---------- 1. British Council exam fees ----------
BC = dict(reg=BCPK + '/registration', ref=BCPK + '/results/refunds', rem=BCPK + '/results/retakes-remarking',
          ae='https://www.britishcouncil.ae/en/exam/igcse-school/register/refund-policy',
          bh='https://www.britishcouncil.bh/en/exam/school/register/withdrawals-refunds',
          kw='https://www.britishcouncil.com.kw/en/exam/school/how-register/withdrawal-and-refunds')
sec = g_sec('cost', 'What you pay for', 'Five Things That Change the Total.', g_steps([
        ('The subject and level', 'Each subject is charged separately. O Level, IGCSE, AS and A Level entries have their own prices, and so do different exam boards.'),
        ('The exam board fee and the local fee', "The price covers the exam board's charge and the British Council's own local fee for running the exam. This matters for refunds, because the two parts can be treated differently."),
        ('When you register', 'The normal stage is the cheapest. A late stage adds a late fee to each entry, and in Pakistan a payment that arrives after the deadline counts as late even if you registered on time.'),
        ('Changes after the deadline', 'Adding a subject or correcting an entry after registration closes also brings a late fee.'),
        ('How you pay', 'In Pakistan, banks take advance tax on card payments for international transactions: 1% for tax filers and 3% for non-filers, according to the British Council. It is not returned if you later claim a refund.')]),
        'No British Council page we checked publishes an open price list for the 2027 exams. The exact amount appears in the registration system once you pick your subjects.') \
    + g_sec('see', 'Finding the amount', 'How to See Your Exact Fee Before You Commit.', g_steps([
        ('Open the School Registration System (SRS)', 'British Council Pakistan says exact exam fees are shown inside the SRS. Other offices that use the SRS work in the same way.'),
        ('Choose the series, board, level and subjects', 'Check each syllabus code. A wrong code is an amendment later, and an amendment can cost a late fee.'),
        ('Write down the total and the closing date', 'For Cambridge in Pakistan, the normal stage for May/June 2027 closes on Thursday 4 February 2027.'),
        ('Pay so that it arrives in time', 'Pakistan accepts cards, ATM or IBFT transfer to a virtual account, and bank deposit at listed Standard Chartered branches. Leave a few working days.')])
        + f'<p class="note">Old price PDFs still turn up in searches, including an undated one for Kuwait and a 2015 one for Qatar. Do not budget from them. Source: <a href="{BC["reg"]}" rel="noopener">British Council Pakistan, registration and fees</a>, checked {GUIDE_DATE}.</p>', wash=True) \
    + g_sec('refunds', 'If plans change', 'Refund Rules Differ by Country.', g_table(('Office', 'Withdraw before the deadline', 'Withdraw after it'), [
        ('Pakistan', 'A deduction applies. The registration page says PKR 1,500 per subject, while the general refund page mentions 25%. Ask which applies to your entry.', 'Normally none. Serious illness, bereavement and similar cases can be considered, with documents. Late penalty fees are not returned.'),
        ('UAE', 'Refund less 25%, paid after the exam period ends', 'Normally none. Medical cases are up to the exam board.'),
        ('Bahrain', '75% back, if you withdraw from everything. There is no refund for dropping only some subjects.', '25% back until the late closing date, then normally none'),
        ('Kuwait', 'A refund can be considered, processed within 21 days', 'Medical cases only, less KWD 20 per exam board'),
        ])
        + f'<p class="note">Sources, checked {GUIDE_DATE}: British Council refund pages for <a href="{BC["ref"]}" rel="noopener">Pakistan</a>, <a href="{BC["ae"]}" rel="noopener">the UAE</a>, <a href="{BC["bh"]}" rel="noopener">Bahrain</a> and <a href="{BC["kw"]}" rel="noopener">Kuwait</a>. We found no school-exam refund page for Saudi Arabia, so ask the office before you pay. Every withdrawal has to be made in writing.</p>',
        'Read your own office\'s rule before you pay. Most of the money is at risk once the normal stage closes.') \
    + g_sec('save', 'Spending less', 'Where Families Lose Money.', g_cards([
        ('Entering too early in doubt', 'A subject that is not ready in February rarely is in May. Ask a teacher for an honest view before the normal stage closes.'),
        ('Leaving it to the late stage', 'Late fees are usually charged on each entry, so four late subjects can mean four late fees.'),
        ('Entering the wrong syllabus', 'O Level and IGCSE versions of a subject have different codes. Match the code to the books your child studied from.'),
        ('Skipping a fair remark', 'British Council Pakistan says the remark fee is refunded if the overall grade improves. Ask a teacher to look at the marks first.')]), wash=True)
g_page('british-council-exam-fees', 'British Council exam fees', 'British Council Exam Fees for <em>O Level, IGCSE and A Level,</em> Explained.',
    "Private candidates pay the British Council per subject, and the price depends on the board, the level and when you register. The exact 2027 amount is shown in the registration system, not on a public list. Late entries cost more, and most offices keep part of the fee if you withdraw.",
    [('i-file', 'Per-subject fees'), ('i-calendar', 'Late stages'), ('i-globe', 'Refunds by country')], sec, [
    ("How much does one O Level subject cost at the British Council in 2027?", "The British Council does not publish an open list of 2027 prices on the pages we checked. The amount for each subject appears in the School Registration System when you choose your entries. Prices change by country, board and series, so check the system and not an old PDF."),
    ("Why do late entries cost more?", "The normal stage is the standard price. Entries, changes and payments made after it closes carry a late fee, and a second late stage can cost more again. The registration system shows the total before you pay."),
    ("Can we get the exam fee back if our child is ill?", "Possibly. Offices generally pass medical cases to the exam board, which decides. You need a medical certificate or report and a written request, and a deduction usually applies."),
    ("Can a fee be moved to the next exam series?", "Do not count on it. The British Council in Bahrain and in Kuwait both say the local fee cannot be transferred to another session. If your child is not ready, it is safer to withdraw before the normal deadline."),
    ("Is there a fee for a remark?", "Yes, and it depends on the board and the service you choose. British Council Pakistan says it is refunded if the overall grade improves."),
    ("Does Valeem collect exam fees?", "No. Exam fees go straight to the British Council or your exam centre. Valeem's tuition is separate, on a monthly plan that a counsellor explains after the free demo."),
    ], 'Exam Fees: Your Questions Answered.', 'British Council exam fees for O Level, IGCSE and A Level explained (2027)',
    'How British Council exam fees work for O Level, IGCSE and A Level private candidates: what you pay for, where to see 2027 amounts, late fees and refunds.',
    'BC FEES GUIDE', ('affan', 'ansari', 'zynah'), 'Be Ready Before You Pay for the Entry.', 'Tell us the subjects and the exam series. A teacher can check how ready your child is in a free demo, before the closing date.',
    [REL[k] for k in ('time', 'pk', 'sa', 'ae', 'g4')], 'A student checking her exam entry details at home')

# ---------- 2. Alternative to Practical ----------
SY = dict(p='https://www.cambridgeinternational.org/Images/697324-2026-2028-syllabus.pdf', c='https://www.cambridgeinternational.org/Images/697326-2026-2028-syllabus.pdf', b='https://www.cambridgeinternational.org/Images/697330-2026-2028-syllabus.pdf')
sec = g_sec('paper', 'The paper', 'Paper 3 or Paper 4: What Is the Difference?', g_table(('', 'Paper 3: Practical Test', 'Paper 4: Alternative to Practical'), [
        ('Time', '1 hour 30 minutes', '1 hour'),
        ('Marks', '40 marks, 20% of the grade', '40 marks, 20% of the grade'),
        ('What you do', 'Carry out experiments in a laboratory', 'Answer written questions about experiments. No apparatus.'),
        ('Skills tested', 'Planning, measuring, recording, interpreting and evaluating', 'The same skills, on paper'),
        ('Question choice', 'Answer everything', 'Answer everything')])
        + f'<p class="note">Sources: Cambridge syllabuses for <a href="{SY["p"]}" rel="noopener">Physics 5054</a>, <a href="{SY["c"]}" rel="noopener">Chemistry 5070</a> and <a href="{SY["b"]}" rel="noopener">Biology 5090</a>, for exams in 2026, 2027 and 2028. Checked {GUIDE_DATE}.</p>',
        'The structure is the same for O Level Physics, Chemistry and Biology. Your exam centre decides which of the two papers it offers.') \
    + g_sec('subjects', 'By subject', 'What Comes Up in Each Science.', g_table(('Subject', 'Experiments to know', 'Skills that decide marks'), [
        ('Physics 5054', 'Springs and loads, timing a pendulum, cooling curves, electric circuits, reflection and refraction, density', 'Reading scales, choosing graph axes, best-fit lines, gradients, and saying whether two results agree within experimental limits'),
        ('Chemistry 5070', 'Titration, rates of reaction, salt preparation, electrolysis, chromatography, separation methods', 'Tests for ions and gases, recording observations, and choosing apparatus. Notes for qualitative analysis are printed in the paper.'),
        ('Biology 5090', 'Food tests, osmosis, enzymes, photosynthesis, transpiration, heart and breathing rate, germination', 'Large clear drawings with no shading, magnification, controls and variables')]), wash=True) \
    + g_sec('plan', 'How to prepare', 'A Six-Step Routine Without a Lab.', g_steps([
        ('Learn the experiments alongside the theory', 'When your child studies osmosis or resistance, cover the experiment that week. Watch it done on video and write down the variables.'),
        ('Practise the planning answer', 'Say what you change, what you measure, what you keep the same, how many values you take, how you stay safe and how the results will be shown.'),
        ('Draw graphs by hand, every week', 'Label both axes with the quantity and unit, use more than half the grid, plot small neat crosses and draw one thin best-fit line. For a gradient, use a triangle that covers at least half the line.'),
        ('Set out tables properly', 'Quantity and unit go in the heading, for example time / s. No units in the body, and the same number of decimal places down a column.'),
        ('Memorise the chemistry tests in pairs', 'Test and result together: the reagent, the colour and whether a precipitate dissolves in excess.'),
        ('Finish with timed papers', 'One hour, 40 marks, then mark it strictly against the mark scheme. Keep a list of every lost mark and what would have earned it.')])) \
    + g_sec('mistakes', 'Easy marks', 'Mistakes That Cost the Most.', g_cards([
        ('"Human error" as a reason', 'It scores nothing. Name the exact problem: reaction time on the stopwatch, heat lost to the air, or the angle you read the scale from.'),
        ('"Repeat the experiment"', 'Only half an answer. Add that you calculate a mean and leave out anomalous results.'),
        ('Joining the dots', 'A best-fit line is a smooth curve or a straight line, not a zigzag between points.'),
        ('Left until April', 'Paper 4 is a fifth of the grade. Starting it after the theory is finished leaves too little time.')])
        + f'<div class="cta-row"><a class="btn btn-ghost" href="{B}/online-tuition/o-level-physics-5054/">O Level Physics</a> <a class="btn btn-ghost" href="{B}/online-tuition/o-level-chemistry-5070/">O Level Chemistry</a> <a class="btn btn-ghost" href="{B}/online-tuition/o-level-biology-5090/">O Level Biology</a></div>', wash=True)
g_page('alternative-to-practical-o-level-science', 'Alternative to Practical', 'Alternative to Practical: <em>How to Prepare</em> for O Level Physics, Chemistry and Biology.',
    "The Alternative to Practical is Paper 4 in O Level Physics, Chemistry and Biology: a one-hour written paper worth 40 marks and 20% of the grade. Students answer questions about experiments and do not work in a lab. Private candidates usually take it, and it can be prepared fully at home.",
    [('i-file', 'Paper 4'), ('i-clock', 'One hour'), ('i-clip', '20% of the grade')], sec, [
    ("Is the Alternative to Practical easier than the Practical Test?", "Neither is easier by design: both carry 40 marks and test the same skills. Paper 4 removes the risk of an experiment going wrong on the day. It also asks students to picture an experiment they may never have done, which is why practice matters."),
    ("Do private candidates have to take Paper 4?", "Usually, because it needs no laboratory. Confirm with the British Council or your centre when you register, since the paper number is part of the entry."),
    ("Can my child prepare for Paper 4 without ever using a lab?", "Yes. The paper is written, and the skills behind it are planning, reading scales, graphs, tables and evaluating a method. Videos of the standard experiments and regular past papers cover it."),
    ("Are the chemical tests given in the exam?", "For Chemistry 5070, the syllabus includes notes for use in qualitative analysis, which are provided in the practical papers. Students who already know the tests still work much faster."),
    ("When should we start practising Paper 4?", "From the first term of the course, a little each week. At the latest, begin timed papers three months before the exam."),
    ("Is there an Alternative to Practical at A Level?", "No. Cambridge AS and A Level Physics, Chemistry and Biology include a two-hour laboratory exam (Paper 3). Our guide to A Levels without a school explains what that means for private candidates.", ("guide to A Levels without a school", B + "/guides/a-levels-without-school/")),
    ], 'Alternative to Practical: Your Questions Answered.', 'Alternative to Practical for O Level Physics, Chemistry and Biology: what it is and how to prepare',
    'What the Alternative to Practical (Paper 4) asks for in O Level Physics 5054, Chemistry 5070 and Biology 5090, and how to prepare for it without a lab.',
    'ATP GUIDE', ('aiza', 'mahrukh', 'nabiha'), 'Practise Paper 4 With a Science Teacher.', "Tell us which science your child is taking. A counsellor will arrange a free demo, and the teacher can work through a Paper 4 question with your child.",
    [REL[k] for k in ('time', 'alev', 'pk', 'sa', 'fees')], 'A student working through a science paper at home')

# ---------- 3. A Levels without a school ----------
CH = dict(hand='https://www.cambridgeinternational.org/Images/766724-cambridge-handbook-2027.pdf', help='https://help.cambridgeinternational.org/hc/en-gb/articles/203475992-How-do-I-register-for-Cambridge-exams-as-a-private-candidate',
          pk='https://www.britishcouncil.pk/sites/default/files/pakistan_british_council_guide_to_making_entries_-_november_2026.pdf')
sec = g_sec('subjects', 'Choosing subjects', 'Which A Levels Work Well From Home.', g_table(('Subject', 'Exams', 'From home?'), [
        ('Mathematics 9709', 'Four written papers', 'Suits private study well. No lab and no coursework.'),
        ('Economics 9708', 'Four papers: multiple choice, data response and essays', 'Suits private study well, if someone marks the essays.'),
        ('Physics 9702', 'Four written papers and a two-hour lab exam', 'Possible, if your centre runs the practical for private candidates'),
        ('Chemistry 9701', 'Four written papers and a two-hour lab exam', 'Possible, with the same condition. Bench practice is needed.'),
        ('Biology 9700', 'Four written papers and a two-hour lab exam', 'Possible, with the same condition. Microscope practice is needed.')])
        + f'<p class="note">In the sciences, the lab exam (Paper 3) is 11.5% of the full A Level and 23% of the AS. From Cambridge\'s 2027 syllabuses, checked {GUIDE_DATE}.</p>',
        'Cambridge lets private candidates enter all five of these subjects. What decides it in practice is the laboratory exam.') \
    + g_sec('how', 'How it works', 'From O Level Results to A Level Entry.', g_steps([
        ('Find your centre first', 'Cambridge accepts entries only through a registered centre. For most families that is the British Council, though some schools also take private candidates. Ask before you buy a single book.'),
        ('Ask three questions', 'Do you accept private candidates for this syllabus? Do you run the science practical for them? What ID or school letter do you need?'),
        ('Choose AS first, or everything together', 'You can sit AS in one series and finish in a later one, or take all the papers in one series. An AS result can count towards the A Level for 13 months, so plan the second sitting inside that window.'),
        ('Set a weekly timetable', 'A school gives a student deadlines. At home you have to create them: fixed class times, a topic plan for each term and a mock before each entry.'),
        ('Register and pay on time', 'For the June series, centres close entries around February. Our timeline guide lists the dates.')])
        + f'<p class="note">Sources: <a href="{CH["hand"]}" rel="noopener">Cambridge Handbook 2027</a>, <a href="{CH["help"]}" rel="noopener">Cambridge help: private candidates</a> and the <a href="{CH["pk"]}" rel="noopener">British Council Pakistan guide to making entries</a>.</p>', wash=True) \
    + g_sec('fit', 'Be honest about fit', 'Who It Suits, and Who It Doesn\'t.', g_cards([
        ('It suits', 'Students who already study without being chased, families who move between countries, students retaking one or two subjects, and those whose local school does not offer A Levels.'),
        ('Think twice', 'If your child needs three sciences with lab work, struggled to keep up at O Level, or relies on classmates to stay motivated.'),
        ('A middle way', 'Stay at school for the sciences and take one extra subject privately, such as Maths or Economics.')])) \
    + g_sec('after', 'What comes after', 'Check the University Side Early.', g_steps([
        ('Universities in Pakistan', 'IBCC converts A Levels to HSSC, and it needs your O Level equivalence first. Pre-medical needs Physics, Chemistry and Biology. Pre-engineering needs Physics, Chemistry and Mathematics. Plan the lab exam into either route.'),
        ('Universities abroad', 'The certificate does not name the school a private candidate entered through. Some universities ask for predicted grades or a teacher\'s reference, so ask each one what it accepts from a private candidate.'),
        ('Families in the UAE', "The British Council notes that private candidates' certificates are not endorsed by the UAE Ministry of Education. Check this before you choose the private route there.")])
        + f'<div class="cta-row"><a class="btn btn-ghost" href="{B}/guides/ibcc-equivalence-o-level-a-level/">IBCC Equivalence Guide</a> <a class="btn btn-ghost" href="{PROG_URL}">Private Candidate Programme</a></div>', wash=True)
g_page('a-levels-without-school', 'A Levels without a school', 'Can You Do A Levels <em>Without Going to School?</em>',
    "Yes. Cambridge lets students who don't attend a school sit A Levels as private candidates, entered through a centre such as the British Council, and it sets no age limit. Maths and Economics suit this route best. Physics, Chemistry and Biology include a lab exam, so confirm that your centre offers it before you start.",
    [('i-user', 'Private candidates'), ('i-file', 'Subjects that fit'), ('i-cap', 'AS and A2')], sec, [
    ("Is an A Level taken privately worth the same?", "Yes. Private candidates sit the same papers on the same days and receive the same Cambridge qualification. The name of the centre does not appear on a private candidate's certificate."),
    ("Is there an age limit for A Levels?", "Cambridge's handbook sets no age restrictions. Some British Council offices have their own rules. In Qatar, for example, private candidates must be 18 unless the Ministry approves. Check with your local office."),
    ("Do I need O Levels before A Levels?", "We found no Cambridge rule that requires them. Universities and IBCC are a different matter: IBCC needs O Level or equivalent results before it will convert A Levels."),
    ("How long does it take to study A Levels at home?", "Most students take two years: AS in the first and A2 in the second. A student who has left school and can study full time may go faster, but three A Levels in one year is hard."),
    ("Can a private tutor sign off coursework?", "No. Cambridge says only the centre making the entry can authenticate coursework, and coursework options are usually closed to private candidates. Choose subjects that are examined by written papers."),
    ("Can Valeem teach all my A Level subjects?", "Yes. We teach every A Level subject one-to-one online, with a teacher for each. You register for the exams yourself with the British Council or your centre, and we plan the year around them.", ("every A Level subject", B + "/online-tuition/")),
    ], 'Private A Levels: Your Questions Answered.', 'Can you do A Levels without going to school? How private A Level entry works',
    'How to take Cambridge A Levels without attending a school: private entry, subjects that work from home, lab exams, AS and A2 timing, and university plans.',
    'A LEVELS WITHOUT SCHOOL GUIDE', ('fatima', 'dua', 'zynah'), 'Plan Your A Levels With Us.', 'Tell us your subjects and when you want to finish. A counsellor will call you to arrange a free demo and talk through a realistic plan.',
    [REL[k] for k in ('time', 'fees', 'ibcc', 'pk', 'sa')] + [('A Level Maths 9709', '/online-tuition/a-level-mathematics-9709/'), ('A Level Economics 9708', '/online-tuition/a-level-economics-9708/')], 'An A Level student studying at home')

# ---------- 4. Moving back to Pakistan ----------
IB = dict(e2='https://ibcc.edu.pk/wp-content/uploads/2024/08/E2-British.pdf', brit='https://ibcc.edu.pk/equivalence-intro/british-system/', faq='https://ibcc.edu.pk/faqs/equivalence-faqs/', us='https://ibcc.edu.pk/equivalence-intro/us-high-school-diploma/')
sec = g_sec('when', 'By grade', 'What to Do Depends on When You Move.', g_table(('Your child is in', 'Usual options', 'Watch out for'), [
        ('Grade 7 or below', 'Any board: Cambridge, Matric or a private school\'s own system', 'Urdu reading and writing. Start them before the move.'),
        ('Grade 8', 'The easiest point to change board. Choose O Level or Matric now.', 'Pakistan Studies and Islamiyat, which Gulf schools may not have taught'),
        ('Grade 9 to 11, part-way through O Level or IGCSE', 'Stay with the same board and syllabus codes, at a new school or as a private candidate', 'Sitting exams in Pakistan brings in the eight-subject rule. Ask IBCC about your exact mix before you move.'),
        ('O Level or IGCSE finished', 'A Level in Pakistan, or Intermediate with an IBCC equivalence', 'Urdu, Islamiyat and Pakistan Studies at O Level'),
        ('Part-way through A Level', 'Finish the same syllabus at a school or privately', 'AS results count for 13 months, so do not let the gap run on')])
        + f'<p class="note">IBCC rules from its <a href="{IB["e2"]}" rel="noopener">British system form</a>, <a href="{IB["brit"]}" rel="noopener">guidance page</a> and <a href="{IB["faq"]}" rel="noopener">FAQs</a>, checked {GUIDE_DATE}. They can change, so confirm with IBCC.</p>',
        'A move in the middle of Grade 10 is far harder than one after Grade 8. If you can choose the date, choose it around the exams.') \
    + g_sec('rule', 'The rule that surprises families', 'Urdu, Islamiyat and Pakistan Studies.', g_table(('Where exams are taken', 'What IBCC asks for at O Level'), [
        ('All in the Gulf', 'Five subjects, including English and Mathematics'),
        ('All in Pakistan', 'Eight subjects: English, Mathematics, Urdu, Islamiyat and Pakistan Studies, plus three electives'),
        ('O Level in the Gulf, A Level in Pakistan', 'Urdu, Islamiyat and Pakistan Studies must be passed at O Level'),
        ('Dual or foreign nationals', 'Exempt from the three subjects, with the nationality noted on the certificate')])
        + '<p class="note">Each subject needs at least a grade E. IBCC does not accept F or G, which matters for IGCSE students, since IGCSE grades run down to G.</p>',
        'Many students reach Pakistan with strong grades in Maths and the sciences and find out only then that three subjects are missing.', wash=True) \
    + g_sec('boards', 'Choosing a system', 'Cambridge, Matric or American: What Changes.', g_cards([
        ('Stay with Cambridge', 'The syllabus codes are the same in Riyadh and Karachi, so your child carries on from the same page. The British Council in Pakistan also registers private candidates.'),
        ('Switch to Matric or Intermediate', 'Sensible before Grade 9. After that your child faces a new syllabus, new textbooks and often more Urdu. Speak to the board before you withdraw from the old school.'),
        ('Coming from an American school', 'IBCC bases SSC on Grades 9 and 10 and HSSC on Grades 11 and 12, from an accredited school with the right credits. Bring sealed transcripts and proof of accreditation.')])
        + f'<p class="note">Source for American diplomas: <a href="{IB["us"]}" rel="noopener">IBCC, US High School Diploma</a>.</p>') \
    + g_sec('before', 'Before you fly', 'Six Things to Finish in the Gulf.', g_steps([
        ('Collect every original certificate', 'IBCC wants originals. Statements of results are accepted for six months only, and downloaded results are not accepted.'),
        ('Keep the old passports', "IBCC asks for a passport with visas that cover the whole period of study abroad. Don't hand in or lose the expired one."),
        ('Check that names match', 'Name and date of birth have to be the same on certificates and on the passport or CNIC. Corrections are easier while you are still near the school.'),
        ('Get school papers stamped', 'Ask the school for a leaving certificate and report cards, and ask which ministry and embassy stamps they need for use in Pakistan.'),
        ('Sit what you can before you leave', 'If O Levels are a few months away, finishing them first is usually simpler than moving centre.'),
        ('Start the missing subjects early', 'Urdu 3247 is examined in June only. A student who decides in September has one chance a year, so leave time.')]), wash=True) \
    + g_sec('help', 'How we help', 'The Same Teacher, Before and After the Move.', f'''<p class="lede" style="max-width:760px">Online classes don't change when your address does. A student can begin Urdu or Pakistan Studies in Dammam and finish the course in Lahore with the same teacher, at a new time.</p>
    <div class="cta-row"><a class="btn btn-ghost" href="{B}/online-tuition/o-level-urdu-3247/">O Level Urdu</a> <a class="btn btn-ghost" href="{B}/online-tuition/o-level-islamiyat-2058/">O Level Islamiyat</a> <a class="btn btn-ghost" href="{B}/online-tuition/o-level-pakistan-studies-2059/">O Level Pakistan Studies</a></div>''')
g_page('moving-back-to-pakistan-from-the-gulf', 'Moving back to Pakistan', 'Moving Back to Pakistan From the Gulf: <em>School, Board and Exam Options.</em>',
    "The smoothest times to move are before Grade 9 or straight after O Level exams. Students on Cambridge can continue the same syllabus in Pakistan, at a school or privately. Those who take O Levels in the Gulf and A Levels in Pakistan must also pass Urdu, Islamiyat and Pakistan Studies for IBCC equivalence.",
    [('i-globe', 'Gulf to Pakistan'), ('i-cap', 'Options by grade'), ('i-file', 'IBCC rules')], sec, [
    ("Which grade is best for moving a child back to Pakistan?", "Grade 8 or earlier gives the most choice, because O Level and Matric courses start in Grade 9. The next good point is after O Level exams. Moving in the middle of Grade 10 or 11 is possible but needs careful planning."),
    ("Will a Pakistani school accept IGCSE from Saudi Arabia or the UAE?", "Cambridge schools know the qualification well, and each sets its own admission test and grades. For Matric or Intermediate boards and for universities, you need an IBCC equivalence certificate."),
    ("Can my child continue the same Cambridge subjects in Pakistan?", "Yes, if the new school or centre offers them. Check each syllabus code. Where a subject is missing, your child can study it online and sit it as a private candidate through the British Council."),
    ("My child never studied Urdu. What now?", "Start as early as you can. IBCC says it accepts both Urdu A and Urdu B at O Level, so ask which one suits your child. With regular one-to-one classes, a child who speaks Urdu at home can learn to read and write it for the exam.", ("regular one-to-one classes", B + "/online-tuition/o-level-urdu-3247/")),
    ("Does a split between Gulf and Pakistan exams cause problems?", "It can. IBCC's rules depend on where exams were taken, and they do not spell out every mix. If some O Level subjects will be sat in the Gulf and others in Pakistan, write to IBCC with the details and keep the reply."),
    ("Can classes continue during the move?", "Yes. Classes are online, so only the time changes. We rebook them from Saudi or UAE time to Pakistan time, and the teacher stays the same wherever possible."),
    ], 'Moving Back: Your Questions Answered.', 'Moving back to Pakistan from the Gulf: school, board and exam options',
    'Moving back to Pakistan from Saudi Arabia, the UAE or the Gulf: best grade to move, O Level or Matric, IBCC subject rules and documents to collect first.',
    'MOVING BACK GUIDE', ('nabiha', 'affan', 'taha'), 'Plan the Move With a Counsellor.', "Tell us your child's grade, board and when you expect to move. A counsellor will call you to arrange a free demo and a subject plan.",
    [REL[k] for k in ('ibcc', 'pk', 'alev', 'time', 'sa', 'ae')], 'A student preparing for a new school')
