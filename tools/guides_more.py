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
    'res': ('O Level and IGCSE results 2027', '/guides/o-level-igcse-results-2027/'),
    'atp': ('Alternative to Practical for O Level sciences', '/guides/alternative-to-practical-o-level-science/'),
    'alev': ('A Levels without a school', '/guides/a-levels-without-school/'),
    'move': ('Moving back to Pakistan from the Gulf', '/guides/moving-back-to-pakistan-from-the-gulf/'),
    'ibcc': ('IBCC equivalence calculator and rules', '/guides/ibcc-equivalence-o-level-a-level/'),
    'pk': ('Private candidates in Pakistan', '/guides/o-level-private-candidate-pakistan/'),
    'sa': ('Private candidates in Saudi Arabia', '/online-tuition-saudi-arabia/private-candidate-guide/'),
    'ae': ('Private candidates in the UAE', '/online-tuition-uae/private-candidate-guide/'),
    'g4': ('Private candidates in Qatar, Kuwait, Bahrain and Oman', '/guides/private-candidates-qatar-kuwait-bahrain-oman/'),
    'oi': ('O Level or IGCSE for Pakistani families', '/guides/o-level-vs-igcse/'),
    'ig': ('IGCSE or GCSE: the difference for families abroad', '/guides/igcse-vs-gcse/'),
    'dsa': ('Distance education options in Saudi Arabia', '/guides/distance-education-saudi-arabia/'),
    'os': ('Online school, homeschool or tuition?', '/guides/online-school-vs-homeschool-vs-tuition/'),
    'hc': ('A Cambridge homeschool curriculum, age 5 to IGCSE', '/guides/cambridge-homeschool-curriculum/'),
}
BCPK = 'https://www.britishcouncil.pk/exam/international-schools-igcse-a-levels/private-candidates'

# ---------- 1. British Council exam fees ----------
BC = dict(reg=BCPK + '/registration', faq='https://www.britishcouncil.pk/exam/international-schools-igcse-a-levels/faqs', ref=BCPK + '/results/refunds', rem=BCPK + '/results/retakes-remarking',
          ae='https://www.britishcouncil.ae/en/exam/igcse-school/register/refund-policy',
          bh='https://www.britishcouncil.bh/en/exam/school/register/withdrawals-refunds',
          kw='https://www.britishcouncil.com.kw/en/exam/school/how-register/withdrawal-and-refunds')
sec = g_sec('cost', 'What you pay for', 'What the British Council Says About Fees.', g_steps([
        ('Fees are shown in the registration system', 'British Council Pakistan says you can find the exact exam fees for Pakistan within its School Registration System (SRS).'),
        ('Late stages cost more', "Payment has to be made by the deadline. A payment made after it is treated as late, with the extra late fee for that stage."),
        ('Changes after the deadline cost more', 'Amendments made in the SRS after the registration deadline also bring a late fee.'),
        ('Card payments carry advance tax in Pakistan', 'The British Council says banks deduct advance tax on international card transactions: 1% for filers and 3% for non-filers. It is not refunded if you claim a refund.'),
        ('How to pay in Pakistan', 'By credit or debit card, by ATM or IBFT transfer into a virtual account, or by bank draft or deposit at a designated Standard Chartered branch.')])
        + f'<p class="note">Source: <a href="{BC["reg"]}" rel="noopener">British Council Pakistan, registration and fees</a>, and its <a href="{BC["faq"]}" rel="noopener">FAQs</a>, checked {GUIDE_DATE}.</p>',
        'None of the British Council pages we checked publishes a price list for the 2027 exams, so we do not quote amounts per subject.') \
    + g_sec('dates', 'When to pay', 'Pakistan Closing Dates for May/June 2027.', g_table(('Board', 'Normal stage closes', 'Late stage closes'), brows)
        + f'<p class="note">Source: <a href="{BC["reg"]}" rel="noopener">British Council Pakistan</a>, checked {GUIDE_DATE}. Our <a href="{B}/guides/o-level-a-level-exam-timeline-2027/">June 2027 timeline</a> has the dates that follow.</p>', wash=True) \
    + g_sec('refunds', 'If plans change', 'Refund Rules Differ by Country.', g_table(('Office', 'Withdraw before the deadline', 'Withdraw after it'), [
        ('Pakistan', 'A deduction applies. The registration page says PKR 1,500 per subject. The refund page also mentions 25%. Ask which applies to your entry.', 'Only for serious causes such as illness or bereavement, with a deduction. Late-stage refunds leave out the penalty fee.'),
        ('UAE', 'Refund less 25%, paid after the exam period ends', 'Not normally. Medical cases are decided by the exam board.'),
        ('Bahrain', '75% of the total fee. No refund for withdrawing from only some subjects.', '25% of the total fee until the late closing date. Not normally after that.'),
        ('Kuwait', 'A refund can be considered, and is processed within 21 days', 'Medical grounds only, with exam board approval, less KWD 20 per board'),
        ])
        + f'<p class="note">Sources, checked {GUIDE_DATE}: British Council refund pages for <a href="{BC["ref"]}" rel="noopener">Pakistan</a>, <a href="{BC["ae"]}" rel="noopener">the UAE</a>, <a href="{BC["bh"]}" rel="noopener">Bahrain</a> and <a href="{BC["kw"]}" rel="noopener">Kuwait</a>. We found no refund page for school exams in Saudi Arabia, so ask that office.</p>',
        'These are the rules each office publishes. Read your own office\'s page before you pay, because rules can change.')
g_page('british-council-exam-fees', 'British Council exam fees', 'British Council Exam Fees for <em>O Level, IGCSE and A Level,</em> Explained.',
    "The British Council does not publish an open price list for 2027 on the pages we checked. In Pakistan, the exact fee for each entry is shown in its School Registration System. Registering or paying late costs more, and refunds after the deadline are rare. This guide sets out what each office says publicly.",
    [('i-file', 'Official sources only'), ('i-calendar', 'Late stages'), ('i-globe', 'Refunds by country')], sec, [
    ("How much does one O Level subject cost at the British Council in 2027?", "We found no public 2027 price list. British Council Pakistan says the exact fees are in its School Registration System. Older price PDFs still appear in searches, including a 2015 list for Qatar and an undated one for Kuwait, so don't rely on them."),
    ("What happens if we register on time but pay late?", "British Council Pakistan treats a payment made after the deadline as late, and the extra late fee applies."),
    ("Can we get the exam fee back if our child is ill?", "Sometimes. The UAE, Bahrain and Kuwait pages say medical refunds are decided by the exam board. Pakistan lists serious illness among the causes it considers, with documents."),
    ("Can a fee be moved to the next exam series?", "The British Council in Bahrain and in Kuwait both say the local fee cannot be transferred to another session. For other countries, ask the office."),
    ("Is the fee for a remark returned if the grade goes up?", "British Council Pakistan says the remark fee is refunded if the overall grade improves."),
    ("Does Valeem collect exam fees?", "No. Families register and pay the British Council directly. Valeem's tuition is separate, on a monthly plan that a counsellor explains after the free demo."),
    ], 'Exam Fees: Your Questions Answered.', 'British Council exam fees for O Level, IGCSE and A Level explained (2027)',
    'What the British Council says publicly about O Level, IGCSE and A Level exam fees: where 2027 amounts are shown, late fees and refunds.',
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
    [REL[k] for k in ('time', 'alev', 'os', 'pk', 'sa', 'fees')], 'A student working through a science paper at home')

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
    [REL[k] for k in ('dsa', 'time', 'os', 'res', 'fees', 'ibcc', 'pk', 'sa')] + [('A Level Maths 9709', '/online-tuition/a-level-mathematics-9709/'), ('A Level Economics 9708', '/online-tuition/a-level-economics-9708/')], 'An A Level student studying at home')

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
    [REL[k] for k in ('dsa', 'ibcc', 'oi', 'ig', 'os', 'pk', 'alev', 'time', 'res', 'sa', 'ae')], 'A student preparing for a new school')


# ---------- 5. O Level and IGCSE results 2027 ----------
# Sources read 16 Dec 2026:
# - Cambridge help article "When will November 2026 results be released" (7 and 14 Jan 2027, 06:00 GMT); June 2027 dates as in CAM.
# - Cambridge monthly calendar 2027 (enquiry deadlines 26 Feb and 20 Sep; November entries 16 Aug and 21 Sep). Its July and August
#   pages print "28 June" and "17 June" for the results days: typos, the key dates PDF has 28 July and 17 August.
# - Cambridge enquiries about results guide (services 1, 1S, 2, 2S; outcome normally within 30 days), PUM guide, O Level grading article.
# - British Council Pakistan results, retakes-remarking and FAQ pages. Its pages disagree on certificates (sent by courier vs collected)
#   and on timing (2-3 weeks vs about 4), so the guide says ask. Its remark deadline for the November 2026 series was not published.
# No amounts for remarks on purpose (fees rule).
GUIDE_DATE, GUIDE_ISO = '16 December 2026', '2026-12-16'
RS = dict(nov='https://help.cambridgeinternational.org/hc/en-gb/articles/29567611785234-When-will-November-2026-results-be-released',
          get='https://www.britishcouncil.pk/exam/school/results/getting', rem=BCPK + '/results/retakes-remarking',
          login='https://myresults.cie.org.uk/cie-candidate-results/login',
          ear='https://www.cambridgeinternational.org/Images/174737-enquiries-about-results-guide-international-a-guide-for-exams-officers.pdf',
          pum='https://www.cambridgeinternational.org/Images/209304-a-guide-to-percentage-uniform-marks.pdf',
          grade='https://help.cambridgeinternational.org/hc/en-gb/articles/20755654658962-How-is-this-syllabus-graded')
sec = g_sec('dates', 'Release dates', 'When Cambridge Results Come Out in 2027.', g_table(('Exams sat in', 'AS and A Level results', 'O Level and IGCSE results'), [
        ('October/November 2026', 'Thursday 7 January 2027', 'Thursday 14 January 2027'),
        ('May/June 2027', 'Wednesday 28 July 2027', 'Tuesday 17 August 2027')])
        + f'<p style="margin:18px 0">The January results are released at 06:00 GMT. That is 9 am in Saudi Arabia, Qatar, Kuwait and Bahrain, 10 am in the UAE and Oman, and 11 am in Pakistan. We found no release time for the June 2027 series yet.</p>'
        + f'<p class="note">Sources, checked {GUIDE_DATE}: Cambridge on <a href="{RS["nov"]}" rel="noopener">November 2026 results</a> and its <a href="{TL["jun"]}" rel="noopener">June 2027 key dates</a>. Other boards differ: <a href="{RS["get"]}" rel="noopener">British Council Pakistan</a> lists 7 January for OxfordAQA GCSE and 21 January for Pearson Edexcel International GCSE.</p>') \
    + g_sec('check', 'On the day', 'How to See the Result.', g_steps([
        ('School students: ask the school', 'The school issues the login for the Cambridge results website. Ask the exams officer for it before the term break, not on the morning itself.'),
        ('Private candidates: use the login from the British Council', f'British Council Pakistan says its office gives you the login for the <a href="{RS["login"]}" rel="noopener">Cambridge candidate results site</a>. Cambridge does not send results to private candidates directly.'),
        ('Save the statement of results', 'This is the provisional record, and you need a copy for a remark or a retake. The British Council keeps a printed copy for collection. Bring valid ID. A parent collecting it also needs an authorisation letter and the Statement of Entry.'),
        ('If it says Pending or No Result', 'Pending means the result will follow. No Result means Cambridge could not issue one, for example because a paper was missed. Contact your centre the same day.')])
        + f'<p class="note">Source: <a href="{RS["get"]}" rel="noopener">British Council Pakistan, getting your results</a>, checked {GUIDE_DATE}. Other offices may work differently, so check with yours.</p>', wash=True) \
    + g_sec('read', 'Grades and marks', 'What the Numbers on the Statement Mean.', g_table(('Grade', 'Percentage uniform mark', 'O Level', 'IGCSE'), [
        ('A*', '90 to 100', 'Yes', 'Yes'), ('A', '80 to 89', 'Yes', 'Yes'), ('B', '70 to 79', 'Yes', 'Yes'), ('C', '60 to 69', 'Yes', 'Yes'),
        ('D', '50 to 59', 'Yes', 'Yes'), ('E', '40 to 49', 'Yes, the lowest grade', 'Yes'), ('F', '30 to 39', 'Not used', 'Yes'), ('G', '20 to 29', 'Not used', 'Yes')])
        + '<p style="margin:18px 0">The percentage uniform mark shows where your child sits inside the grade. It is not the percentage of marks scored in the papers. A uniform mark of 78 is a B close to an A, whatever the raw total was. It is printed on the statement of results and not on the certificate.</p>'
        + '<p style="margin:18px 0">O Level stops at E. Work below that is reported as Ungraded on the statement and left off the certificate.</p>'
        + f'<p class="note">Sources: Cambridge guides to <a href="{RS["pum"]}" rel="noopener">percentage uniform marks</a> and <a href="{RS["grade"]}" rel="noopener">O Level grades</a>, checked {GUIDE_DATE}. Some statements leave the uniform mark out.</p>') \
    + g_sec('remark', 'If a grade looks wrong', 'Asking for a Remark.', g_table(('Cambridge service', 'What it does', 'When it helps'), [
        ('Service 1: clerical re-check', 'Checks the marks and the totals again', 'You suspect an adding-up or recording mistake'),
        ('Service 2: review of marking', 'Looks at the marking again against the mark scheme, and includes the Service 1 checks', 'The grade is far from the mocks, or very close to the next boundary'),
        ('Service 1S or 2S', 'The same service plus a copy of the marked script', 'You want to see where marks went before a retake')])
        + '<p style="margin:18px 0">The request goes through the school or the British Council, never from the family to Cambridge. The grade can go up, go down or stay the same, so ask the subject teacher first. Multiple-choice papers cannot have a review of marking. Cambridge normally sends the outcome within 30 days of receiving the request.</p>'
        + g_table(('Results from', 'Cambridge stops taking requests', 'Your own deadline'), [
        ('January 2027', '26 February 2027', 'Earlier. Ask your centre in results week.'),
        ('July and August 2027', '20 September 2027', 'Earlier. For June 2026 results, British Council Pakistan stopped on 10 September.')])
        + f'<p class="note">Sources, checked {GUIDE_DATE}: <a href="{RS["ear"]}" rel="noopener">Cambridge enquiries about results guide</a>, <a href="{TL["cal"]}" rel="noopener">Cambridge 2027 calendar</a> and <a href="{RS["rem"]}" rel="noopener">British Council Pakistan, retakes and remarking</a>.</p>', wash=True) \
    + g_sec('next', 'What next', 'Retake Dates Come Quickly After Results.', g_steps([
        ('January results, June retake', "O Level results arrive on 14 January, and British Council Pakistan's normal Cambridge registration closes on 4 February. That leaves exactly three weeks to decide, gather the documents and pay. The late stage runs to 17 March."),
        ('August results, November retake', "Cambridge takes retake entries from centres until 21 September 2027, for a syllabus your child sat in June. A subject new to your child has an earlier normal deadline, 16 August, which is the day before O Level results."),
        ('What a retake needs', 'British Council Pakistan asks for the previous centre and candidate numbers and a copy of the latest statement of results. It counts an entry as a retake when the same syllabus was sat within the past year, and says the highest grade counts.'),
        ('Remark and retake together', 'A remark result may come back after the retake deadline. If the grade matters for a school place, register for the retake while you wait, and ask your centre first what happens to the entry if the grade changes.'),
        ('Going on to A Level', 'Choose A Level subjects from the final grades, and look hardest at the subjects the next course builds on. A thin B in Maths needs summer work before A Level Maths starts.')])
        + f'<p class="note">Full list of dates: <a href="{B}/guides/o-level-a-level-exam-timeline-2027/">June 2027 timeline, month by month</a>. Registering in the Gulf? Each British Council office sets its own closing date.</p>') \
    + g_sec('cert', 'The paper copy', 'Certificates, and What IBCC Accepts.',
        '<p style="margin:18px 0">The statement of results is provisional, and the certificate confirms it. Cambridge sends certificates to centres around late March for the November series, and in late October for June. British Council Pakistan keeps uncollected certificates for one year. Its pages mention both courier delivery and collection, so confirm your address and the method when results come out.</p>'
        + f'<p style="margin:18px 0">For equivalence in Pakistan, IBCC asks for original certificates. It does not accept downloaded results, or statements older than six months. Our <a href="{B}/guides/ibcc-equivalence-o-level-a-level/">IBCC guide</a> lists the documents and the subjects students abroad need.</p>', wash=True)
g_page('o-level-igcse-results-2027', 'O Level and IGCSE results 2027', 'O Level and IGCSE Results 2027: <em>Dates, Remarks and Next Steps.</em>',
    "Cambridge releases O Level and IGCSE results for the October/November 2026 exams on 14 January 2027, and for May/June 2027 on 17 August 2027. AS and A Level results come earlier, on 7 January and 28 July. Students see them online with a login from their school or the British Council.",
    [('i-calendar', 'January and August 2027'), ('i-clip', 'Remarks'), ('i-loop', 'Retakes')], sec, [
    ("When is the O Level result for October/November 2026?", "Thursday 14 January 2027 at 06:00 GMT, which is 11 am in Pakistan, 9 am in Saudi Arabia and 10 am in the UAE. IGCSE results come out at the same time."),
    ("When will the May/June 2027 O Level results be announced?", "Tuesday 17 August 2027 for Cambridge O Level and IGCSE. AS and A Level results come out on Wednesday 28 July 2027."),
    ("How can a private candidate check the result online?", "Use the Cambridge candidate results website with the login your British Council office gives you. If it hasn't reached you a week before results day, contact that office."),
    ("Can a grade go down after a remark?", "Yes. British Council Pakistan says a grade may increase, decrease or stay the same. Ask the subject teacher to look at the uniform mark before you apply."),
    ("Is 78 on the statement the same as 78% in the exam?", "No. It is a uniform mark, which places the student within a grade. B runs from 70 to 79, so 78 is a high B. The raw marks needed for each grade change from one series to the next."),
    ("Can my child retake O Levels in June 2027 after January results?", "Yes, if the subject is offered in June. In Pakistan the normal stage for Cambridge closes on 4 February 2027, three weeks after O Level results, and the late stage on 17 March."),
    ("Which grade counts if a subject is taken twice?", "British Council Pakistan says the highest grade counts. Universities and schools can have their own rules on retakes, so check with the one your child is applying to."),
    ], 'Results 2027: Your Questions Answered.', 'O Level and IGCSE results 2027: release dates, how to check, remarks and retakes',
    'Cambridge O Level and IGCSE results dates for January and August 2027, how to check them, what the marks mean, and the remark and retake deadlines.',
    'RESULTS 2027 GUIDE', ('aiza', 'dua', 'nabiha'), 'Planning a Retake or the Next Level?', 'Send us the subject and the grade. A counsellor will arrange a free demo, and the teacher can see which topics need work first.',
    [REL[k] for k in ('time', 'ibcc', 'oi', 'ig', 'alev', 'pk', 'sa', 'ae')], 'A student planning her next exams after results')


# ---------- 6. O Level or IGCSE for Pakistani families ----------
# Sources read 18 Dec 2026:
# - Cambridge help: "What is the difference between Cambridge IGCSE and Cambridge O Levels" (equivalent grade for grade; O Level A*-E,
#   IGCSE A*-G; IGCSE core/extended in some subjects; fewer coursework and practical options at O Level; local-need O Level syllabuses).
# - Cambridge IGCSE 9-1 grading factsheet (A*-G is Cambridge's own scale; 9-1 is an option).
# - Cambridge "Moving to Cambridge IGCSE" transition page for Administrative Zones 3 and 5: subject list (7707->0452, 4037->0606,
#   7115/7081->0264, 2281->0455, 2010->0475; phase 2: 5014->0680, 6065->0648, 4024->0580); O Level continues in Zone 4; the page gives
#   both 2028 and June 2029 for the first phase, so the guide gives no exact first date. It names no countries, so the guide does not
#   say which zone Pakistan or the Gulf is in.
# - IBCC British system page, equivalence FAQs and conversion page (GCSE/IGCSE/O Level all count for SSC; minimum E, F and G not accepted;
#   8 subjects for exams in Pakistan, 5 abroad; 9-1 grades: 1 not accepted).
# - 19 Dec 2026: British Council Pakistan guide to making entries (MJ25) cover: 'Pakistan (administrative zone 4)'; British Council UAE
#   Oct/Nov 2026 candidate flyer lists 'Timetable (Zone 4)'. Cambridge's zone lookup was unavailable; no official zone found for Saudi Arabia.
# - 28 Dec 2026: British Council Saudi Arabia private candidate page (saudiarabia.britishcouncil.org/en/exam/igcse-school/register/private)
#   links 'Cambridge Final Exam Timetable June 2027 Administrative zone 3'. Cambridge transition page rechecked: applies to Zones 3 and 5.
#   No page read says in words that Saudi Arabia is in Zone 3, so the guide reports only what the British Council page offers.
# - Subject facts (4024, 0580, 3247, 0539, 2058, 0493, 2059, 0448) as in subject_detail.py, checked 15 Dec 2026.
GUIDE_DATE, GUIDE_ISO = '18 December 2026', '2026-12-18'
OI = dict(diff='https://help.cambridgeinternational.org/hc/en-gb/articles/115004449425-What-is-the-difference-between-Cambridge-IGCSE-and-Cambridge-O-Levels',
          g91='https://www.cambridgeinternational.org/Images/412121-igcse-9-1-grading-factsheet.pdf',
          tr='https://international.cambridge.org/cambridge-igcse-transition',
          ib='https://ibcc.edu.pk/equivalence-intro/british-system/', conv='https://ibcc.edu.pk/conversion-for-equivalence/',
          ibfaq='https://ibcc.edu.pk/faqs/equivalence-faqs/',
          pkz='https://britishcouncil.pk/sites/default/files/guide_to_making_entries_-mj25.pdf',
          aez='https://www.britishcouncil.ae/sites/default/files/candidate_information_flyer_-_oct_nov_2026.pdf',
          saz='https://saudiarabia.britishcouncil.org/en/exam/igcse-school/register/private')
sec = g_sec('compare', 'Side by side', 'O Level and IGCSE at a Glance.', g_table(('', 'Cambridge O Level', 'Cambridge IGCSE'), [
        ('Level', 'Equivalent to IGCSE, grade for grade', 'Equivalent to O Level, grade for grade'),
        ('Grades', 'A* to E. Below E is Ungraded.', 'A* to G. Some schools use 9 to 1 instead.'),
        ('Tiers', 'One paper set for everyone', 'Core and Extended in some subjects, such as Maths 0580'),
        ('Coursework and practicals', 'Fewer coursework options and more restricted practical options in the sciences', 'Coursework options in many syllabuses'),
        ('Local subjects', 'Some syllabuses were written for local needs, such as Urdu 3247 and Islamiyat 2058', 'Has its own versions, such as Urdu 0539, Islamiyat 0493 and Pakistan Studies 0448'),
        ('IBCC in Pakistan', 'Counts towards SSC equivalence', 'Counts the same way, with the same rules')])
        + f'<p class="note">Sources: <a href="{OI["diff"]}" rel="noopener">Cambridge, the difference between IGCSE and O Level</a>, <a href="{OI["g91"]}" rel="noopener">Cambridge IGCSE grading factsheet</a> and <a href="{OI["ib"]}" rel="noopener">IBCC, British system</a>, checked {GUIDE_DATE}.</p>',
        'Cambridge says the two are equivalent qualifications. Universities and IBCC do not rank one above the other. The real differences are in grades, tiers and the subjects on offer.') \
    + g_sec('pairs', 'Same subject, two codes', 'The Subjects Pakistani Families Ask About.', g_table(('Subject', 'O Level', 'IGCSE', 'What differs'), [
        ('Mathematics', '4024: two papers, one without a calculator', '0580: Core (grades C to G) or Extended (A* to E)', 'IGCSE makes you choose a tier. A Core entry cannot reach A or B.'),
        ('Urdu', '3247 First Language, June only', '0539 Second Language, June only', '3247 includes set poetry and prose. 0539 tests everyday reading, writing and listening.'),
        ('Islamiyat', '2058: two papers, answers in English', '0493: two papers, open to private candidates', 'Similar topics. Check which one your centre offers.'),
        ('Pakistan Studies', '2059: history and environment, two papers', '0448: the same two areas, June only', 'Both cover history and geography of Pakistan.')])
        + f'<p class="note">From the Cambridge syllabuses behind our subject pages, checked 15 December 2026. Exam detail: <a href="{B}/online-tuition/o-level-mathematics-4024/">O Level Maths</a>, <a href="{B}/online-tuition/igcse-mathematics-0580/">IGCSE Maths</a>, <a href="{B}/online-tuition/o-level-urdu-3247/">O Level Urdu</a>, <a href="{B}/online-tuition/igcse-urdu-0539/">IGCSE Urdu</a>.</p>', wash=True) \
    + g_sec('ibcc', 'Coming back to Pakistan', 'What IBCC Counts, and What It Doesn\'t.', g_table(('Rule', 'What IBCC says'), [
        ('Which qualifications', 'GCSE, IGCSE and O Level are all treated as equivalent to SSC, if the subject rules are met'),
        ('Lowest grade', 'E. Grades F and G are not accepted. On the 9 to 1 scale, grade 1 is not accepted.'),
        ('Exams taken abroad', 'Five subjects, including English and Mathematics'),
        ('Exams taken in Pakistan', 'Eight subjects, including English, Mathematics, Urdu, Islamiyat and Pakistan Studies'),
        ('Urdu', 'Both First Language and Second Language Urdu are accepted')])
        + '<p style="margin:18px 0">The F and G rule matters for IGCSE. A student in a Core tier who finishes with an F has a pass on the Cambridge certificate that IBCC will not count. If your child might need an equivalence later, aim for grades that IBCC accepts and choose Extended where your child can manage it.</p>'
        + f'<p class="note">Sources: <a href="{OI["ib"]}" rel="noopener">IBCC, British system</a>, <a href="{OI["conv"]}" rel="noopener">IBCC conversion for equivalence</a> and <a href="{OI["ibfaq"]}" rel="noopener">IBCC FAQs</a>, checked {GUIDE_DATE}. IBCC\'s rules can change, so confirm before you choose subjects.</p>') \
    + g_sec('change', 'Coming change', 'Cambridge Is Moving Some O Levels to IGCSE.', g_table(('O Level now', 'Becomes IGCSE'), [
        ('Accounting 7707', f'<a href="{B}/online-tuition/igcse-accounting-0452/">0452</a>'), ('Additional Mathematics 4037', '0606'), ('Business 7115 / 7081', '0264'), ('Economics 2281', f'<a href="{B}/online-tuition/igcse-economics-0455/">0455</a>'), ('Literature in English 2010', '0475'),
        ('Later phase: Mathematics 4024', '0580'), ('Later phase: Environmental Management 5014', '0680'), ('Later phase: Food and Nutrition 6065', '0648')])
        + '<p style="margin:18px 0">This applies to schools in Cambridge Administrative Zones 3 and 5. Cambridge says it will keep running O Levels in Zone 4, and Pakistan is in Zone 4: British Council Pakistan\'s entry guide is headed "Pakistan (administrative zone 4)". British Council UAE also sends its candidates the Zone 4 timetable. So, as things stand, O Level continues in Pakistan and through the British Council in the UAE. Saudi Arabia is different: British Council Saudi Arabia\'s private candidate page gives the Cambridge June 2027 timetable for Administrative Zone 3, and Zone 3 is one of the two zones where these subjects move to IGCSE. So Saudi families taking any of the subjects above should ask their school or the British Council which code their child will sit. For the other Gulf countries we found no official page giving the zone, so ask your school or British Council office there. Cambridge says the only change is the qualification name and syllabus code, and that the standard stays the same.</p>'
        + f'<p class="note">Sources: <a href="{OI["tr"]}" rel="noopener">Cambridge, Moving to Cambridge IGCSE</a>, <a href="{OI["pkz"]}" rel="noopener">British Council Pakistan guide to making entries</a>, <a href="{OI["aez"]}" rel="noopener">British Council UAE candidate information, Oct/Nov 2026</a>, checked 19 December 2026, and <a href="{OI["saz"]}" rel="noopener">British Council Saudi Arabia, private candidates</a>, checked 28 December 2026. Cambridge says a student cannot enter the O Level and IGCSE versions of the same subject in one series.</p>', wash=True) \
    + g_sec('choose', 'Making the choice', 'Which One Fits Your Family.', g_cards([
        ('Your Gulf school offers IGCSE', 'Stay with it. Changing board only to get O Level brings no advantage. Add Urdu, Islamiyat or Pakistan Studies as separate subjects if your child may study in Pakistan later.'),
        ('You expect to move back to Pakistan', 'Either works. What matters is passing Urdu, Islamiyat and Pakistan Studies if exams will be sat in Pakistan, and finishing at E or above in every subject.'),
        ('A private candidate', 'Ask your British Council office which syllabus codes it takes for private candidates before you buy books. Pick the codes first, then plan the teaching.'),
        ('A child who finds Maths hard', 'IGCSE Core is a realistic route to a pass in Maths 0580, but the top grade is C. For A Level Maths later, aim for Extended.')])
        + f'<div class="cta-row"><a class="btn btn-ghost" href="{B}/guides/ibcc-equivalence-o-level-a-level/">IBCC Equivalence Guide</a> <a class="btn btn-ghost" href="{B}/online-tuition/">All Subjects</a></div>')
g_page('o-level-vs-igcse', 'O Level or IGCSE', 'O Level or IGCSE: <em>Which Is Right</em> for Pakistani Families?',
    "Cambridge treats O Level and IGCSE as equivalent, grade for grade, and IBCC counts both for SSC equivalence in Pakistan. The differences are practical: IGCSE grades run to G and some subjects have Core and Extended tiers, while O Level stops at E. For most families, the right choice is the one their school or centre offers.",
    [('i-file', 'Equivalent qualifications'), ('i-globe', 'Pakistan and the Gulf'), ('i-cap', 'IBCC rules')], sec, [
    ("Is O Level harder than IGCSE?", "Cambridge says they are equivalent, grade for grade. An A in O Level Maths and an A in IGCSE Extended Maths are the same standard. IGCSE looks easier only because Core tiers and grades F and G exist for students working at a lower level."),
    ("Do universities in Pakistan accept IGCSE?", "IBCC treats IGCSE, GCSE and O Level as equivalent to SSC when the subject rules are met, and universities and boards use the IBCC certificate. Grades F and G are not accepted."),
    ("Can my child mix O Level and IGCSE subjects?", "Yes, many students do, for example IGCSE sciences with O Level Urdu and Islamiyat. The one limit Cambridge sets is that a student cannot enter the O Level and IGCSE versions of the same subject in the same series."),
    ("Is IGCSE 9 to 1 the same as A* to G?", "Same qualification, different scale. Cambridge's own scale is A* to G, and some schools use 9 to 1. IBCC converts both. On the 9 to 1 scale, grade 1 does not count for equivalence."),
    ("Is Cambridge stopping O Levels in Pakistan?", "No. Cambridge is moving some O Level subjects to IGCSE in Administrative Zones 3 and 5, and says O Levels will continue in Zone 4. Pakistan is in Zone 4, and British Council UAE uses the Zone 4 timetable too. British Council Saudi Arabia gives its private candidates the Zone 3 timetable, so families there should check which code applies to subjects such as Accounting, Add Maths, Business and Economics. For the rest of the Gulf, ask your school or British Council office which zone applies."),
    ("Does Valeem teach both?", "Yes. Our teachers teach O Level and IGCSE one-to-one online, matched to the exact syllabus code your child is sitting. A counsellor helps you check the codes in the free demo.", ("O Level and IGCSE", B + "/online-tuition/")),
    ], 'O Level or IGCSE: Your Questions Answered.', 'O Level or IGCSE: which is right for Pakistani families in Pakistan and the Gulf',
    'O Level vs IGCSE for Pakistani families: grades, Core and Extended tiers, IBCC equivalence rules, and the Cambridge move from O Level to IGCSE.',
    'O LEVEL VS IGCSE GUIDE', ('aiza', 'taha', 'nabiha'), 'Not Sure Which Codes to Take?', "Tell us your child's grade, school and country. A counsellor will arrange a free demo and help you check the syllabus codes before you register.",
    [REL[k] for k in ('dsa', 'ig', 'ibcc', 'move', 'time', 'res', 'pk', 'sa', 'ae')], 'A parent and student comparing exam options')


# ---------- 7. IGCSE or GCSE ----------
# Sources read 21 Dec 2026:
# - Cambridge help: "Is Cambridge IGCSE equivalent to the UK GCSE?" (developed as a GCSE for international use; equivalent subject for
#   subject, grade for grade; UK NARIC found it comparable; UK NARIC became UK ENIC on 1 March 2021).
# - Cambridge "Cambridge IGCSE standards and GCSE" (Nov 2019): standard aligned with equivalent qualifications in England; Ofqual has
#   regulated many Cambridge IGCSEs as Level 1/Level 2; IGCSE stays distinct from GCSE.
# - Ofqual, GOV.UK "GCSE 9 to 1 grade scale explained" (applies to England; 9 to 1 since 2017) and Ofqual GCSE factsheet for parents
#   (bottom of 7 = bottom of A, bottom of 4 = bottom of C, bottom of 1 = bottom of G; 9 highest; 4 = DfE 'standard pass'; not directly equivalent).
# - Pearson "About International GCSEs" (designed for international students; 9-1; over 80 countries; modular route only outside the UK;
#   Pakistan Studies and Islamic Studies) and Pearson "International GCSE and GCSE: guidance for universities" (GCSE regulated by Ofqual,
#   International GCSE regulated by Pearson; both two-year, mainly exam based; accepted grade for grade by UK universities incl. Oxford and Cambridge).
# - IBCC rules as in the O Level or IGCSE guide (checked 18 Dec 2026). Tier grade ranges for UK GCSE were not on any page read: not stated.
GUIDE_DATE, GUIDE_ISO = '21 December 2026', '2026-12-21'
IG = dict(eq='https://help.cambridgeinternational.org/hc/en-gb/articles/115004310889-Is-Cambridge-IGCSE-equivalent-to-the-UK-GCSE',
          std='https://www.cambridgeinternational.org/Images/476025-cambridge-igcse-standards-and-gcse.pdf',
          ofq='https://www.gov.uk/government/publications/gcse-9-to-1-grade-scale-explained',
          fact='https://assets.publishing.service.gov.uk/media/5cd2ea00e5274a3fd33baa6f/GCSE_factsheet_for_parents__final_.pdf',
          pe='https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/about-international-gcses.html',
          peu='https://qualifications.pearson.com/content/dam/pdf/Support/services/progress-to-university/international-gcse-and-gcse-guidance-for-universities.pdf')
sec = g_sec('compare', 'Three names, one level', 'GCSE, Cambridge IGCSE and Pearson International GCSE.', g_table(('', 'GCSE (England)', 'Cambridge IGCSE', 'Pearson Edexcel International GCSE'), [
        ('Written for', 'Schools in England', 'Students outside the UK. Cambridge says it was developed as a GCSE for international use.', 'International students, with international topics and local contexts'),
        ('Who sets the rules', 'Ofqual, the qualifications regulator in England', 'Cambridge. Ofqual has regulated many Cambridge IGCSEs too.', 'Pearson, with its standard benchmarked against GCSE'),
        ('Grades', '9 to 1 since 2017', 'A* to G. Some schools use 9 to 1 instead.', '9 to 1'),
        ('How it is assessed', 'Two-year course, mainly exams at the end', 'One set of exams at the end of the course', 'Two-year course, mainly exams. A modular route exists, only for schools outside the UK.'),
        ('Pakistan-related subjects', 'Check the board\'s current subject list', 'Urdu 0539, Islamiyat 0493, Pakistan Studies 0448', 'Includes Pakistan Studies and Islamic Studies')])
        + f'<p class="note">Sources: <a href="{IG["eq"]}" rel="noopener">Cambridge, is IGCSE equivalent to GCSE</a>, <a href="{IG["std"]}" rel="noopener">Cambridge, IGCSE standards and GCSE</a>, <a href="{IG["ofq"]}" rel="noopener">Ofqual, GCSE 9 to 1 grade scale</a>, <a href="{IG["pe"]}" rel="noopener">Pearson, about International GCSEs</a> and <a href="{IG["peu"]}" rel="noopener">Pearson guidance for universities</a>, checked {GUIDE_DATE}.</p>',
        'GCSE is England\'s qualification. IGCSE and International GCSE are the versions exam boards sell to schools abroad. All three sit at the same level; the differences are who writes them and how they are graded.') \
    + g_sec('grades', 'Reading the grades', 'How 9 to 1 Lines Up With Letter Grades.', g_table(('Number grade', 'Lines up with', 'Why it matters'), [
        ('9', 'Above the old A*', 'The highest grade. Fewer students get it than got A*.'),
        ('7', 'The bottom of 7 is the bottom of A', 'A 7 is what most families mean by "an A".'),
        ('4', 'The bottom of 4 is the bottom of C', 'England calls 4 a "standard pass". Pearson says most universities use 4 where they used to ask for C.'),
        ('1', 'The bottom of 1 is the bottom of G', 'A pass on the certificate, but IBCC does not count grade 1 for equivalence in Pakistan.')])
        + '<p style="margin:18px 0">Ofqual says the new scale is not directly equivalent to the old letters: it gives anchor points only for 7, 4 and 1. A school report that says "a 5 is a B" is a rough guide, not a rule.</p>'
        + f'<p class="note">Source: <a href="{IG["fact"]}" rel="noopener">Ofqual, GCSE factsheet for parents</a>, checked {GUIDE_DATE}. IBCC rule: <a href="{OI["ib"]}" rel="noopener">IBCC, British system</a>, checked 18 December 2026.</p>', wash=True) \
    + g_sec('accepted', 'Will it count?', 'Universities, IBCC and Schools.', g_table(('Who', 'What they say'), [
        ('UK universities', 'Cambridge and Pearson both say their IGCSEs are accepted as GCSE equivalents, grade for grade. Pearson names all UK universities, including Oxford and Cambridge.'),
        ('UK ENIC', 'Benchmarked Cambridge IGCSE (as UK NARIC) and found it comparable to the GCSE standard'),
        ('IBCC in Pakistan', 'GCSE, IGCSE and O Level all count towards SSC equivalence, with the same subject rules. Grades F, G and 1 are not accepted.'),
        ('Schools and A Level entry', 'Each school sets its own entry grades. Ask for them in the board and scale your child will sit.')])
        + '<p style="margin:18px 0">The university statements come from the exam boards themselves. They are a fair guide, but if your child is aiming for a particular course, read that university\'s own entry page.</p>'
        + f'<p class="note">Sources: <a href="{IG["eq"]}" rel="noopener">Cambridge</a>, <a href="{IG["peu"]}" rel="noopener">Pearson guidance for universities</a>, checked {GUIDE_DATE}; <a href="{OI["ib"]}" rel="noopener">IBCC</a>, checked 18 December 2026. More on Pakistan: <a href="{B}/guides/ibcc-equivalence-o-level-a-level/">IBCC equivalence guide</a>.</p>') \
    + g_sec('choose', 'Your situation', 'What This Means for Your Child.', g_cards([
        ('At a British school in the Gulf', 'Follow the school\'s board. Whether it says GCSE or International GCSE, ask which awarding body and which grade scale, so tutors teach the right papers.'),
        ('Aiming for a UK university', 'Either route is fine. Check each course\'s own entry grades, and aim higher in the subjects that course builds on.'),
        ('Moving back to Pakistan', 'Any of the three counts for IBCC. If exams will be sat in Pakistan, plan for Urdu, Islamiyat and Pakistan Studies as well.'),
        ('Studying privately', 'Ask your British Council office which boards it takes private entries for before you choose. Pick the board, then the syllabus codes, then the teacher.')])
        + f'<div class="cta-row"><a class="btn btn-ghost" href="{B}/guides/o-level-vs-igcse/">O Level or IGCSE</a> <a class="btn btn-ghost" href="{B}/online-tuition/">All Subjects</a></div>', wash=True)
g_page('igcse-vs-gcse', 'IGCSE or GCSE', 'IGCSE or GCSE: <em>What\'s the Difference</em> for Families Abroad?',
    "GCSE is the qualification for schools in England, regulated by Ofqual and graded 9 to 1. IGCSE is the international version, from Cambridge or Pearson Edexcel, written for students outside the UK. Both boards say their IGCSEs match GCSE grade for grade, and IBCC counts GCSE and IGCSE the same way in Pakistan.",
    [('i-file', 'Official sources only'), ('i-globe', 'Gulf and Pakistan'), ('i-cap', '9 to 1 explained')], sec, [
    ("Is IGCSE the same as GCSE?", "Not the same exam, but the same level. Cambridge says IGCSE is equivalent to GCSE subject for subject and grade for grade, and Pearson says the same of its International GCSE. GCSE is written for schools in England; IGCSE is written for students elsewhere."),
    ("Is IGCSE harder than GCSE?", "Neither board says so. Cambridge aligns its IGCSE standard with the equivalent qualifications in England, and UK ENIC found it comparable. Difficulty depends more on the subject, the tier and the teaching than on the name."),
    ("What is a 4, a 7 and a 9 in GCSE?", "A 4 starts where a C used to start and is England's standard pass. A 7 starts where an A used to start. A 9 is the highest grade, above the old A*."),
    ("Can my child sit a UK GCSE from Saudi Arabia or Pakistan?", "Families abroad usually sit Cambridge IGCSE or Pearson International GCSE. If you specifically need a UK GCSE, ask your British Council office or school which boards and codes it offers."),
    ("Does IBCC accept GCSE?", "Yes. IBCC treats GCSE, IGCSE and O Level as equivalent to SSC when its subject rules are met. On the 9 to 1 scale, grade 1 is not accepted, and on letter scales F and G are not."),
    ("Does Valeem teach both?", "Yes. Our teachers teach Cambridge IGCSE, Pearson Edexcel International GCSE and O Level one-to-one online, matched to the exact board and syllabus code. The free demo is a good time to check the codes.", ("IGCSE and O Level subjects", B + "/online-tuition/")),
    ], 'IGCSE or GCSE: Your Questions Answered.', 'IGCSE or GCSE: the difference for Pakistani families in the Gulf and Pakistan',
    'IGCSE vs GCSE explained for families abroad: who sets each, 9 to 1 and A* to G grades, what UK universities and IBCC accept, and how to choose.',
    'IGCSE VS GCSE GUIDE', ('dua', 'taha', 'aiza'), 'Which Board Is Your Child Sitting?', "Tell us the board, the grade and your country. A counsellor will arrange a free demo with a teacher who knows that syllabus.",
    [REL[k] for k in ('oi', 'ibcc', 'move', 'res', 'time', 'ae', 'sa')], 'A student comparing exam boards at home')


# ---------- 8. Distance education options in Saudi Arabia ----------
# Ghayas OK'd 22 Dec 2026: no legality statement, no lawyer's wording; point families to the Saudi Ministry of Education. Anisa reviews.
# Sources read 23 Dec 2026:
# - Saudi MoE "Regulations for private and international schools" (page last updated 14 Sep 2026): private and international schools
#   may use e-learning platforms; Madrasati open to private, international and foreign schools.
# - Saudi MoE International Schools Regulations (PDF, undated): international schools use curricula other than the Saudi curricula,
#   serve communities residing in the Kingdom so children can continue on return home; licensed and supervised by the Ministry;
#   at least one hour a week of basic Arabic and Islamic culture.
# - Saudi MoE Minimum Standards for Learning Management Systems in private and international schools (2020): virtual classes as an
#   alternative for students who encounter difficulties; attendance monitored; parents recommended to have accounts.
# - British Council Saudi Arabia private candidate registration page (Cambridge, Pearson Edexcel, OxfordAQA; SRS, pay, statement of
#   entry one to two weeks before) and dates page (Cambridge 12 Feb / 9 Apr 2027; Pearson 12 Mar / 13 Apr; OxfordAQA 22 Feb / 14 Apr),
#   British Council international registration page (passport or national ID; under 18 registered by a parent or guardian).
# - FBISE SSC regulations s2.4 (private candidates resident abroad; certified by the head of an affiliated institution; affidavit signed
#   by the Education Counselor of Pakistan for abroad candidates; Nazira Quran; practical certificate) and FBISE fee notification
#   SSC abroad 2027 (SSC annual exam 2027 tentatively from 18 March 2027). No fee amounts used.
GUIDE_DATE, GUIDE_ISO = '23 December 2026', '2026-12-23'
DS = dict(moe='https://moe.gov.sa/en/education/general-education/reg-priv-inte-sch',
          isr='https://moe.gov.sa/en/aboutus/nationaltransformation/RPRLibrary/International%20Schools%20Regulations.pdf',
          lms='https://moe.gov.sa/en/education/generaleducation/Documents/TheMinimum-Standards-for-Learning-Management-System-f.pdf',
          guide='https://moe.gov.sa/en/ministry/help-center/findyourway',
          bc='https://saudiarabia.britishcouncil.org/en/exam/igcse-school/register/private',
          bcd='https://saudiarabia.britishcouncil.org/en/exam/igcse-school/register/dates-deadlines',
          bci='https://internationalschools.britishcouncil.org/students/private-candidates/registration',
          fbr='https://mail.fbise.edu.pk/regulations_new/2-SECONDARY%20SCHOOL%20CERTIFICATE%20EXAMINATION.pdf',
          fbn='https://www.fbise.edu.pk/notifications/Fee_Notification_SSC_Abroad_2027.pdf')
sec = g_sec('routes', 'Your options', 'Four Routes Pakistani Families Use in Saudi Arabia.', g_table(('Route', 'What it is', 'Leads to', 'Who to ask'), [
        ('International or community school', 'A school licensed by the Ministry of Education that teaches a curriculum other than the Saudi one, for families living in the Kingdom', 'The school\'s own board: Cambridge, Pearson, FBISE or another', 'The school'),
        ('Private candidate, British Council', 'Your child studies outside a school, then sits the exams at a British Council venue', 'IGCSE, International GCSE, AS and A Level (Cambridge, Pearson Edexcel, OxfordAQA)', 'British Council Saudi Arabia'),
        ('Private candidate, Federal Board', 'Matric (SSC) for Pakistani students living abroad, entered through a school affiliated with FBISE', 'SSC from the Federal Board, Islamabad', 'An FBISE-affiliated school, and Pakistan\'s Education Counsellor'),
        ('Online tuition alongside', 'Live teaching in the subjects your child needs, at Saudi-friendly times', 'Nothing by itself: it prepares your child for one of the routes above', 'A tutor or tuition provider')])
        + f'<p class="note">Sources: <a href="{DS["isr"]}" rel="noopener">Saudi Ministry of Education, International Schools Regulations</a>, <a href="{DS["bc"]}" rel="noopener">British Council Saudi Arabia, private candidates</a> and <a href="{DS["fbr"]}" rel="noopener">FBISE SSC regulations</a>, checked {GUIDE_DATE}.</p>',
        '"Distance education" means different things to different families. For most, it is one of these four, or a mix of them.') \
    + g_sec('ministry', 'Official rules', 'What the Saudi Ministry of Education Says.', g_steps([
        ('International schools serve resident communities', 'The Ministry\'s International Schools Regulations describe these schools as teaching curricula other than the Saudi curricula, so that children can continue their education when they return to their own countries. The Ministry licenses and supervises them.'),
        ('They may teach online', 'The Ministry\'s regulations page for private and international schools says they are allowed to use e-learning platforms, and that the Madrasati platform is open to private, international and foreign schools.'),
        ('Online classes have minimum standards', 'The Ministry\'s standards for school learning systems include virtual classes as an alternative for students who face difficulties, attendance checks, and parent accounts.'),
        ('Arabic and Islamic culture are taught', 'International schools must give at least one hour a week to basic Arabic and Islamic culture.')])
        + '<p style="margin:18px 0"><b>Studying at home without a school:</b> this guide does not say whether that is allowed for your family. The Ministry of Education sets the rules for residents. Read its guidance for residents, or ask the Ministry or your child\'s school, before you decide.</p>'
        + f'<p class="note">Sources: <a href="{DS["moe"]}" rel="noopener">Ministry of Education, private and international schools</a> (page updated 14 September 2026), <a href="{DS["isr"]}" rel="noopener">International Schools Regulations</a>, <a href="{DS["lms"]}" rel="noopener">minimum standards for learning management systems</a> and the <a href="{DS["guide"]}" rel="noopener">Ministry\'s beneficiary guide</a>, checked {GUIDE_DATE}.</p>', wash=True) \
    + g_sec('british-council', 'Sitting Cambridge or Pearson exams privately', 'The British Council Route, Step by Step.', g_steps([
        ('Choose the board and syllabus codes', 'The British Council in Saudi Arabia takes private entries for Cambridge International, Pearson Edexcel and OxfordAQA. Pick the codes before you plan the teaching.'),
        ('Register online', 'Use the British Council School Registration System with a valid email. You need a valid passport or national ID, and a parent or guardian registers a child under 18.'),
        ('Pay', 'Registration is not processed until you pay: online, by bank draft to the British Council, or in cash at its customer services. Fees are shown in the registration system.'),
        ('Get your statement of entry', 'It arrives with your exam venue one to two weeks before the exams start.')])
        + g_table(('Board', 'Normal stage closes', 'Late stage 1 closes'), [
            ('Cambridge International', '12 February 2027', '9 April 2027'),
            ('Pearson Edexcel', '12 March 2027', '13 April 2027'),
            ('OxfordAQA', '22 February 2027', '14 April 2027')])
        + '<p style="margin:18px 0">Registering after the normal stage costs more. The table does not name the exam series, so confirm with the British Council which series each date is for.</p>'
        + f'<p class="note">Sources: <a href="{DS["bc"]}" rel="noopener">British Council Saudi Arabia, private candidate registration</a>, <a href="{DS["bcd"]}" rel="noopener">dates and deadlines</a> and <a href="{DS["bci"]}" rel="noopener">British Council, private candidate registration</a>, checked {GUIDE_DATE}. Questions: KSAinfo@sa.britishcouncil.org. Our <a href="{B}/online-tuition-saudi-arabia/private-candidate-guide/">Saudi private candidate guide</a> has more on preparing.</p>') \
    + g_sec('federal-board', 'Pakistani matric from Saudi Arabia', 'The Federal Board (FBISE) Route.', g_steps([
        ('Who can apply privately', 'FBISE\'s SSC regulations open private entry to candidates living abroad who are certified by the head of an FBISE-affiliated institution and are not entered with any other board.'),
        ('Documents', 'An affidavit signed by Pakistan\'s Education Counsellor for candidates abroad, a copy of the passport or B-Form, photographs, and completion of Nazira Quran.'),
        ('Practicals', 'A practical certificate from an affiliated institution, or for candidates abroad an affidavit signed by the Education Counsellor.'),
        ('When', 'FBISE\'s notice for candidates abroad says the SSC annual exam 2027 will tentatively start on 18 March 2027. Deadlines and fees are in the notice; check them there.')])
        + f'<p class="note">Sources: <a href="{DS["fbr"]}" rel="noopener">FBISE SSC regulations, section 2.4</a> and <a href="{DS["fbn"]}" rel="noopener">FBISE notification for SSC abroad 2027</a>, checked {GUIDE_DATE}. Moving back later? See <a href="{B}/guides/ibcc-equivalence-o-level-a-level/">IBCC equivalence</a>.</p>', wash=True) \
    + g_sec('choose', 'Your situation', 'Which Route Fits Your Child?', g_cards([
        ('Your child is at a school in Saudi Arabia', 'Stay on the school\'s route. If the school does not offer a subject your child needs, such as Urdu or Pakistan Studies, ask about a private entry for that one subject.'),
        ('Your child is not in a school', 'Ask the Ministry of Education what applies to your family first. Then choose the board, and register as a private candidate before the normal stage closes.'),
        ('You may move back to Pakistan', 'Either board works for IBCC. Plan Urdu, Islamiyat and Pakistan Studies early if exams will later be sat in Pakistan.'),
        ('Your child is younger than Grade 8', 'There are no board exams yet. Keep a clear record of what was studied each year, so a school can place your child later.')])
        + f'<div class="cta-row"><a class="btn btn-ghost" href="{B}/homeschool-pathways/">Homeschool Pathways</a> <a class="btn btn-ghost" href="{B}/online-tuition-saudi-arabia/">Tuition in Saudi Arabia</a></div>')
g_page('distance-education-saudi-arabia', 'Distance education in Saudi Arabia', 'Distance Education in Saudi Arabia: <em>Options for Pakistani Families.</em>',
    "Pakistani families in Saudi Arabia usually choose one of three routes: a licensed international or community school, which may teach part of its work online; Cambridge, Pearson or OxfordAQA exams as a private candidate through the British Council; or Federal Board matric as a private candidate. For rules on studying at home, ask the Saudi Ministry of Education.",
    [('i-file', 'Official sources only'), ('i-globe', 'Saudi Arabia'), ('i-cap', 'British Council and FBISE')], sec, [
    ("Is homeschooling allowed in Saudi Arabia?", "This guide does not answer that question. The Saudi Ministry of Education sets the rules for residents, so ask the Ministry directly, or your child's school, before you decide."),
    ("Can my child sit IGCSE or A Level in Saudi Arabia without a school?", "The British Council in Saudi Arabia registers private candidates for Cambridge International, Pearson Edexcel and OxfordAQA exams. You register on its School Registration System, pay, and get a statement of entry with the venue one to two weeks before the exams."),
    ("When do 2027 entries close in Saudi Arabia?", "The British Council Saudi Arabia lists the normal stage closing on 12 February 2027 for Cambridge, 22 February for OxfordAQA and 12 March for Pearson Edexcel. Late stage 1 runs to 9, 14 and 13 April, with extra fees. Confirm the series with the British Council."),
    ("Can my child sit Federal Board matric from Saudi Arabia?", "FBISE's rules allow private candidates who live abroad, certified by the head of an FBISE-affiliated institution, with an affidavit signed by Pakistan's Education Counsellor. Its notice says the SSC annual exam 2027 for candidates abroad tentatively starts on 18 March 2027."),
    ("Can international schools in Saudi Arabia teach online?", "The Ministry of Education says private and international schools are allowed to use e-learning platforms, and its standards include virtual classes for students who face difficulties. How much a school teaches online is up to the school, so ask it."),
    ("How does Valeem help families in Saudi Arabia?", "Our teachers teach one-to-one online at Saudi-friendly times, matched to your child's board and syllabus code, alongside school or private study. For younger children, our Homeschool Pathways programme gives a structured plan towards Cambridge exams.", ("Homeschool Pathways", B + "/homeschool-pathways/")),
    ], 'Distance Education in Saudi Arabia: Your Questions Answered.', 'Distance education options in Saudi Arabia for Pakistani families',
    'Distance education options for Pakistani families in Saudi Arabia: international schools, British Council private entry, FBISE matric and 2027 dates.',
    'SAUDI DISTANCE EDUCATION GUIDE', ('aiza', 'affan', 'nabiha'), 'Planning Your Child\'s Route in Saudi Arabia?', "Tell us your child's grade, board and city. A counsellor will arrange a free demo and help you plan the subjects and exam dates.",
    [REL[k] for k in ('sa', 'os', 'hc', 'alev', 'ibcc', 'oi', 'move', 'time', 'pk')], 'A parent and child planning study at home in Saudi Arabia')


# ---------- Online school, homeschool or tuition (Work queue #23, built 25 Dec 2026) ----------
# Sources read 25 Dec 2026:
# - Cambridge "Cambridge online schools: a guide for parents" (PDF 659071): two kinds of online school (registered online school:
#   students sit exams as private candidates at an approved venue near them; school with premises approved to teach online:
#   exams at the school's premises, learners must live close enough); check the approved list at cambridgeinternational.org/online-schools,
#   a school not on it is not approved; all students sit exams in person; each venue chooses whether to accept private candidates;
#   coursework subjects (e.g. Global Perspectives, art and design, drama) may not be open to private candidates; Alternative to
#   Practical exists at IGCSE but not AS & A Level; things to weigh: live vs self-paced teaching, progress updates, time zones, social contact.
# - Cambridge Help Centre "Do we offer home schooling or distance learning courses?": Cambridge offers no home-schooling courses;
#   learners outside Cambridge schools enter as private candidates through a school that accepts them; some syllabuses are closed to them.
# - Cambridge "Recognise a Cambridge school": ask for the Cambridge centre number; a logo alone proves nothing.
# No statement on whether homeschooling or online schooling is allowed in any country (manual s2, s11). No fees. Anisa reviews.
GUIDE_DATE, GUIDE_ISO = '25 December 2026', '2026-12-25'
OS = dict(pdf='https://www.cambridgeinternational.org/Images/659071-online-schools-guide-for-parents.pdf',
          hs='https://help.cambridgeinternational.org/hc/en-gb/articles/115004342889-Do-we-offer-home-schooling-or-distance-learning-courses',
          rec='https://www.cambridgeinternational.org/why-choose-us/find-a-cambridge-school/recognise-a-cambridge-school/',
          pc='https://www.cambridgeinternational.org/exam-administration/private-candidates/')
sec = g_sec('compare', 'Three routes', 'Online School, Homeschool and Tuition Side by Side.', g_table(('', 'Online school', 'Homeschool', 'Tuition alongside school'), [
        ('Who is in charge', 'The online school sets the timetable, the teachers and the reports', 'You, the parent. You choose the curriculum, the pace and who teaches what.', 'Your child\'s school. Tuition fills gaps the school leaves.'),
        ('How exams are sat', 'In person. At a registered online school, as a private candidate at an approved venue; at a school with premises, at the school', 'As a private candidate at a centre that accepts private candidates', 'Through the school, as a school candidate'),
        ('Subject choice', 'What the online school offers. Some coursework subjects may not be open to private candidates.', 'Wide, but some syllabuses and coursework options are closed to private candidates', 'What the school offers, plus subjects studied with a tutor and sat privately'),
        ('Friends and routine', 'A class and a timetable online. Ask how students meet.', 'Built by the family: clubs, sport, co-ops', 'A normal school day'),
        ('Best when', 'There is no suitable school nearby, or the family moves often', 'The family wants full control of pace and values, and a parent can plan and supervise', 'The school is fine but one or two subjects need help')])
        + f'<p class="note">Sources: <a href="{OS["pdf"]}" rel="noopener">Cambridge, online schools: a guide for parents</a> and <a href="{OS["hs"]}" rel="noopener">Cambridge Help Centre</a>, checked {GUIDE_DATE}.</p>',
        'The three are not rivals: many families mix them. The real differences are who runs the learning, and how your child will sit the exams.') \
    + g_sec('check-school', 'Before you enrol', 'How to Check an Online School Is Really Cambridge.', g_steps([
        ('Look for it on Cambridge\'s approved list', 'Cambridge keeps a list of approved online schools. It says a school not on that list is not approved to offer its programmes and qualifications.'),
        ('Ask for the centre number', 'A registered Cambridge school can give you its Cambridge centre number and certificate. A logo on a website is not proof.'),
        ('Ask where your child will sit the exams', 'Every student sits Cambridge exams in person at a physical venue. Ask which venue, and whether there is a back-up, because a venue can stop taking private candidates at short notice.'),
        ('Ask how teaching works', 'Live lessons at set times, or self-paced work you check? Cambridge suggests asking, and checking time zones if the school is far away.'),
        ('Ask about practicals and coursework', 'Some coursework subjects may not be available to private candidates. In the sciences, Alternative to Practical exists at IGCSE but not at AS and A Level.')])
        + f'<p class="note">Sources: <a href="{OS["pdf"]}" rel="noopener">Cambridge, online schools: a guide for parents</a> and <a href="{OS["rec"]}" rel="noopener">Cambridge, recognise a Cambridge school</a>, checked {GUIDE_DATE}. More on lab papers: <a href="{B}/guides/alternative-to-practical-o-level-science/">Alternative to Practical</a>.</p>', wash=True) \
    + g_sec('homeschool', 'If you homeschool', 'What Homeschooling Families Should Know About Exams.', g_cards([
        ('Cambridge does not run homeschool courses', 'Cambridge says it offers no home-schooling or distance-learning courses. It writes the syllabuses and exams; the teaching comes from you or the people you choose.'),
        ('Your child enters as a private candidate', 'Learners who are not at a Cambridge school sit exams as private candidates, through a school or centre in their country that accepts them.'),
        ('Check the syllabus first', 'Some syllabuses and options are not open to private candidates. Each syllabus says so in its "Before you start" section.'),
        ('Check local rules yourself', 'Rules on home education differ by country. Ask your country\'s education ministry before you leave or skip school.')])
        + f'<p class="note">Source: <a href="{OS["hs"]}" rel="noopener">Cambridge Help Centre, home schooling and distance learning</a>, checked {GUIDE_DATE}. Country steps: <a href="{B}/guides/o-level-private-candidate-pakistan/">Pakistan</a>, <a href="{B}/online-tuition-saudi-arabia/private-candidate-guide/">Saudi Arabia</a>, <a href="{B}/online-tuition-uae/private-candidate-guide/">UAE</a>.</p>') \
    + g_sec('where-valeem', 'Where we fit', 'How Valeem Works With Each Route.', g_cards([
        ('With a school', 'One-to-one live classes for the subjects that need help, matched to your child\'s board and syllabus code, at a time that suits your family.'),
        ('With homeschooling', 'Homeschool Pathways gives children aged about 7 to 14 live small-group classes and a plan towards IGCSE and O Level, with a parent counsellor.'),
        ('As a private candidate', 'The Private Candidate Programme pairs your child with subject teachers and a plan to the exam series.'),
        ('Not sure yet', 'Book a free demo. A counsellor will talk through your child\'s grade, board and country, and which route fits.')])
        + f'<div class="cta-row"><a class="btn btn-ghost" href="{B}/homeschool-pathways/">Homeschool Pathways</a> <a class="btn btn-ghost" href="{B}/private-candidate-programme/">Private Candidate Programme</a> <a class="btn btn-ghost" href="{B}/online-tuition/">Online Tuition</a></div>', wash=True)
g_page('online-school-vs-homeschool-vs-tuition', 'Online school, homeschool or tuition', 'Online School, Homeschool or Tuition: <em>Which Fits Your Child?</em>',
    "An online school takes over your child's whole education and enters them for exams. Homeschooling puts you in charge, with your child sitting Cambridge exams as a private candidate. Tuition keeps your child in school and adds help in the subjects that need it. Whichever you choose, Cambridge exams are sat in person.",
    [('i-file', 'Cambridge sources'), ('i-globe', 'Gulf and Pakistan'), ('i-cap', 'IGCSE and O Level')], sec, [
    ("Is an online school the same as homeschooling?", "No. An online school runs the teaching, timetable and reports, and handles exam entry. In homeschooling the parent is in charge and chooses the teaching, and the child usually enters exams as a private candidate."),
    ("Can my child sit IGCSE or O Level exams online?", "No. Cambridge says all students sit their exams in person at a physical exam venue, even students of online schools."),
    ("How do I know an online school is approved by Cambridge?", "Check Cambridge's list of approved online schools and ask the school for its Cambridge centre number. Cambridge says a school not on the list is not approved to offer its qualifications."),
    ("Is homeschooling allowed in Saudi Arabia, the UAE or Pakistan?", "Rules on home education are set by each country, and they change. Ask the education ministry where you live; we do not give legal advice."),
    ("Can a homeschooled child do science practicals?", "At IGCSE and O Level, the sciences have a written Alternative to Practical paper instead of a lab exam. Cambridge notes that this option does not exist at AS and A Level, so check the syllabus early."),
    ("Can tuition replace a school?", "Tuition on its own is not a school. Many families combine it with homeschooling or a private-candidate entry. Valeem's Homeschool Pathways and Private Candidate Programme are built for that.", ("Homeschool Pathways", B + "/homeschool-pathways/")),
    ], 'Online School, Homeschool or Tuition: Your Questions.', 'Online school vs homeschool vs tuition for Cambridge IGCSE and O Level families',
    'Online school, homeschool or tuition? How each works, how exams are sat, how to check an online school is Cambridge-approved, and which fits your child.',
    'ONLINE SCHOOL VS HOMESCHOOL GUIDE', ('dua', 'taha', 'aiza'), 'Not Sure Which Route Fits?', "Tell us your child's grade, board and country. A counsellor will arrange a free demo and talk through the options with you.",
    [REL[k] for k in ('hc', 'alev', 'dsa', 'pk', 'sa', 'ae', 'atp', 'oi', 'move')] + [('Homeschool Pathways', '/homeschool-pathways/')], 'A child learning at home on a laptop')


# ---------- Cambridge homeschool curriculum to IGCSE / O Level (Work queue #29, built 31 Dec 2026) ----------
# Sources read 31 Dec 2026:
# - Cambridge Pathway factsheet for parents (PDF 420067): four stages, Primary age 5+, Lower Secondary 11+, Upper Secondary 14+,
#   Advanced 16+; "a clear path ... from age 5 to 19"; each stage "can also be offered separately"; IGCSE and AS & A Level at the
#   end of Upper Secondary and Advanced.
# - Cambridge Lower Secondary brochure (PDF 607719): typically ages 11 to 14, Stages 7, 8 and 9; 13 subjects; Checkpoint at the end of
#   the programme; "Registered Cambridge International Schools can download free teaching resources".
# - Cambridge Help Centre: Primary Checkpoint and Lower Secondary Checkpoint are "not available to private candidates" (feedback is
#   based on the teaching group); Lower Secondary Checkpoint subjects: English, English as a Second Language, Mathematics, Science,
#   Global Perspectives; schools must be registered for Cambridge Primary to enter Primary Checkpoint; Cambridge does not offer
#   home schooling or distance learning courses; private candidates register with a Cambridge school that accepts them; some
#   syllabuses or options are closed to private candidates ("Before you start" in each syllabus).
# No statement on whether home education is allowed anywhere (manual s2, s11). No fees. Anisa Saba Abbasi reviews.
GUIDE_DATE, GUIDE_ISO = '31 December 2026', '2026-12-31'
HC = dict(path='https://www.cambridgeinternational.org/Images/420067-cambridge-pathway-factsheet-for-parents-print-version.pdf',
          ls='https://www.cambridgeinternational.org/Images/607719-cambridge-lower-secondary-brochure.pdf',
          lsc='https://help.cambridgeinternational.org/hc/en-gb/articles/360000058017-Can-private-candidates-enter-for-Cambridge-Lower-Secondary-Checkpoint',
          pc='https://help.cambridgeinternational.org/hc/en-gb/articles/360000058197-Can-private-candidates-enter-for-Cambridge-Primary-Checkpoint',
          lss='https://help.cambridgeinternational.org/hc/en-gb/articles/23411560563602-Which-subjects-are-offered-for-Cambridge-Lower-Secondary-Checkpoint',
          hs=OS['hs'])
sec = g_sec('stages', 'The Cambridge Pathway', 'The Stages From Age 5 to IGCSE and O Level.', g_table(('Stage', 'Typical age', 'Cambridge test at the end', 'Open to a homeschooled child?'), [
        ('Cambridge Primary', '5 and up', 'Primary Checkpoint', 'Not for the Checkpoint test: only schools registered for Cambridge Primary can enter it.'),
        ('Cambridge Lower Secondary (Stages 7, 8, 9)', '11 to 14', 'Lower Secondary Checkpoint', 'The Checkpoint test is not open to private candidates.'),
        ('Cambridge Upper Secondary (IGCSE, O Level)', '14 and up', 'IGCSE or O Level exams, subject by subject', 'Yes, as a private candidate at a centre that accepts private candidates, for syllabuses open to them.'),
        ('Cambridge Advanced (AS and A Level)', '16 and up', 'AS and A Level exams', 'Yes, as a private candidate, with fewer lab and coursework options.')])
        + f'<p class="note">Sources: <a href="{HC["path"]}" rel="noopener">Cambridge Pathway factsheet for parents</a>, <a href="{HC["pc"]}" rel="noopener">Primary Checkpoint</a> and <a href="{HC["lsc"]}" rel="noopener">Lower Secondary Checkpoint</a> answers in the Cambridge Help Centre, checked {GUIDE_DATE}. A Level details: <a href="{B}/guides/a-levels-without-school/">A Levels without a school</a>.</p>',
        'Cambridge describes one path from age 5 to 19 in four stages. Each stage builds on the one before, and Cambridge says each can also be offered on its own, so a child can join at any point.') \
    + g_sec('no-checkpoint', 'Before age 14', 'No Checkpoint Test at Home: What That Means.', g_cards([
        ('Why Checkpoint is closed', 'Cambridge says Primary and Lower Secondary Checkpoint are not available to private candidates, because the feedback is built around the teaching group a child studies in.'),
        ('What Checkpoint covers', 'At Lower Secondary the tests are in English, English as a Second Language, Mathematics, Science and Global Perspectives. Those are the subjects to keep strongest at home too.'),
        ('Keep your own record', 'Without a Cambridge test before IGCSE, write down what your child covered each year, with marked work. A school that admits your child later will ask for it.'),
        ('Teaching resources', 'Cambridge\'s free Lower Secondary teaching resources are downloaded by registered Cambridge schools. Textbooks written for these stages are sold by publishers.')])
        + f'<p class="note">Sources: <a href="{HC["lss"]}" rel="noopener">Cambridge Help Centre, Lower Secondary Checkpoint subjects</a> and the <a href="{HC["ls"]}" rel="noopener">Cambridge Lower Secondary brochure</a>, checked {GUIDE_DATE}.</p>', wash=True) \
    + g_sec('plan', 'A plan by age', 'From Home Learning to the First IGCSE or O Level.', g_steps([
        ('Ages 5 to 11: build the basics', 'Reading, writing, number and science, at the pace of the Cambridge Primary stage. A steady daily routine matters more than covering every topic.'),
        ('Ages 11 to 14: follow Lower Secondary', 'Cambridge lists 13 Lower Secondary subjects, from English, Mathematics and Science to Computing, Humanities and Global Perspectives. Keep English, Maths and Science central, and start the subjects your child will later sit.'),
        ('Around age 13: choose boards and syllabus codes', 'Pick IGCSE or O Level codes subject by subject. Read each syllabus\'s "Before you start" section: Cambridge says some syllabuses and options are not open to private candidates.'),
        ('Plan for Pakistan if you may return', 'If your child may study in Pakistan later, plan Urdu, Islamiyat and Pakistan Studies early for IBCC equivalence.'),
        ('Age 14 and up: register as a private candidate', 'Find a Cambridge school or British Council office in your country that accepts private candidates, and register before the normal deadline. Exams are always sat in person.')])
        + f'<p class="note">Sources: <a href="{HC["ls"]}" rel="noopener">Cambridge Lower Secondary brochure</a> and <a href="{HC["hs"]}" rel="noopener">Cambridge Help Centre, home schooling</a>, checked {GUIDE_DATE}. Country steps: <a href="{B}/guides/o-level-private-candidate-pakistan/">Pakistan</a>, <a href="{B}/online-tuition-saudi-arabia/private-candidate-guide/">Saudi Arabia</a>, <a href="{B}/online-tuition-uae/private-candidate-guide/">UAE</a>, <a href="{B}/guides/ibcc-equivalence-o-level-a-level/">IBCC equivalence</a>.</p>') \
    + g_sec('where-valeem', 'Where we fit', 'Homeschool Pathways at Valeem.', g_cards([
        ('Three stages', 'Explorers (ages 7 to 9), Innovators (10 to 12) and Scholars (13 to 14), with guidance towards O Level, IGCSE and A Level.'),
        ('Live small groups', 'Live online classes in small batches of 8 to 12 students, with a parent counsellor.'),
        ('Exams stay with Cambridge', 'Valeem is not a Cambridge school or exam centre. When your child is ready, they register as a private candidate, and our Private Candidate Programme can prepare them one-to-one.'),
        ('Free parent orientation', f'Sunday 10 January 2027, 11:00 am Pakistan time, in Karachi or on Zoom. <a href="{B}/homeschool-orientation/">Details and sign-up</a>.')])
        + f'<div class="cta-row"><a class="btn btn-ghost" href="{B}/homeschool-pathways/">Homeschool Pathways</a> <a class="btn btn-ghost" href="{B}/private-candidate-programme/">Private Candidate Programme</a></div>', wash=True)
g_page('cambridge-homeschool-curriculum', 'Cambridge homeschool curriculum', 'A Cambridge Homeschool Curriculum: <em>From Age 5 to IGCSE and O Level.</em>',
    "Cambridge runs no homeschool course, but its curriculum has clear stages: Primary from age 5, Lower Secondary from 11 to 14, then IGCSE or O Level from about 14. A homeschooled child can follow these stages at home. The Checkpoint tests are not open to private candidates, so the first Cambridge exams are IGCSE or O Level, sat privately.",
    [('i-file', 'Cambridge sources'), ('i-cap', 'Ages 5 to 16'), ('i-globe', 'Pakistan and the Gulf')], sec, [
    ("Is there an official Cambridge homeschool curriculum?", "No. Cambridge says it does not offer home schooling or distance learning courses. Families follow the Cambridge stages at home and enter IGCSE or O Level exams as private candidates."),
    ("Can a homeschooled child take Cambridge Checkpoint?", "No. Cambridge says Primary Checkpoint and Lower Secondary Checkpoint are not available to private candidates, because the feedback is based on the teaching group a child studies in."),
    ("At what age do children start IGCSE or O Level?", "Cambridge puts Upper Secondary, where IGCSE and O Level sit, at age 14 and up."),
    ("Which subjects should we cover before IGCSE?", "Lower Secondary Checkpoint tests English, English as a Second Language, Mathematics, Science and Global Perspectives, so keep those strong. Then add the subjects your child will sit, such as a second science or Urdu."),
    ("Is homeschooling allowed in Pakistan, Saudi Arabia or the UAE?", "Rules on home education are set by each country and can change. Ask the education ministry where you live; this guide does not give legal advice."),
    ("How does Valeem help homeschooling families?", "Homeschool Pathways gives children aged 7 to 14 live small-group classes in three stages, with guidance towards IGCSE and O Level. Older students can prepare one-to-one in our Private Candidate Programme.", ("Homeschool Pathways", B + "/homeschool-pathways/")),
    ], 'Homeschool Curriculum: Your Questions.', 'Cambridge homeschool curriculum from age 5 to IGCSE and O Level',
    'A Cambridge homeschool curriculum from age 5 to IGCSE and O Level: the stages and ages, why Checkpoint is closed to private candidates, and a plan by age.',
    'HOMESCHOOL CURRICULUM GUIDE', ('dua', 'taha', 'aiza'), 'Planning Your Child\'s Homeschool Years?', "Tell us your child's age, current level and country. A counsellor will arrange a free demo and help you plan the stages towards IGCSE or O Level.",
    [REL[k] for k in ('os', 'dsa', 'alev', 'pk', 'ibcc', 'oi', 'time')] + [('Homeschool Pathways', '/homeschool-pathways/')], 'A parent helping a child with schoolwork at home')
