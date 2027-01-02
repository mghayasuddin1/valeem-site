"""Final build step: one place for every page's search title and description.

Run last:  python3 tools/seo_meta.py .
Titles stay under ~60 characters and descriptions under ~155 so Google shows them whole.
Replaces <title>, meta description, og:title/og:description and twitter:title/twitter:description.
"""
import html, re, sys, pathlib

R = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')

META = {
  'our-teachers/': ('Our Teachers: O Level, IGCSE & A Level Tutors | Valeem',
       "Meet some of Valeem's online O Level, IGCSE and A Level teachers: subjects, qualifications, experience and teaching style. Book a free demo."),
  '': ('Online O Level, IGCSE & A Level Tutors | Valeem',
       'Live one-to-one online tuition for O Level, IGCSE and A Level with vetted teachers. Families in Saudi Arabia, the UAE and Pakistan. Book a free demo.'),
  'online-tuition/': ('Online Tuition & Online Tutors: O Level, IGCSE, A Level',
       'One-to-one online tuition for O Level, IGCSE and A Level with vetted tutors. Classes at your times, from $9 per hour, billed monthly. Book a free demo class.'),
  'homeschool-pathways/': ('Online Homeschooling: Pakistan, Saudi Arabia, UAE | Valeem',
       'A structured online homeschool programme for ages 7 to 14 with live teachers and a clear route to IGCSE and O Level. For families in Pakistan and the Gulf.'),
  'skills-courses/': ('Online Coding, IELTS, English & Quran Classes | Valeem',
       'Live online classes in coding (Scratch, Python, SQL, Power BI), IELTS, English and Quran for children and adults. Start with a free demo class.'),
  'teach-at-valeem/': ('Online Teaching Jobs: O Level & A Level | Valeem',
       'Teach O Level, IGCSE and A Level students online from home. Flexible hours, students in Saudi Arabia, the UAE and Pakistan. Apply to teach with Valeem.'),
  'homeschool-orientation/': ('Free Homeschooling Orientation, 10 Jan 2027 | Valeem',
      'Free parent orientation on Sunday 10 January 2027 at 11:00 am PKT, in Karachi or on Zoom. See the homeschool path from age 7 to IGCSE and A Level.'),
  'online-tuition-saudi-arabia/free-demo/': ('Free O Level & A Level Demo Class, Saudi Arabia | Valeem',
       'Book a free one-to-one online demo class for IGCSE, O Level or A Level in Saudi time. Vetted teachers, classes after school and at weekends.'),
  'online-tuition-saudi-arabia/': ('O Level & IGCSE Tutors in Saudi Arabia | Valeem',
       'Online O Level, IGCSE and A Level tutors for families in Riyadh, Jeddah, Dammam and across Saudi Arabia. One-to-one, in Saudi time. Book a free demo.'),
  'online-tuition-saudi-arabia/riyadh/': ('O Level & IGCSE Tutors in Riyadh | Online | Valeem',
       'One-to-one online O Level, IGCSE and A Level tuition for students in Riyadh. Vetted teachers, classes after school in Saudi time. Book a free demo class.'),
  'online-tuition-saudi-arabia/jeddah/': ('O Level & IGCSE Tutors in Jeddah | Online | Valeem',
       'One-to-one online O Level, IGCSE and A Level tuition for students in Jeddah. Vetted teachers, classes after school in Saudi time. Book a free demo class.'),
  'online-tuition-saudi-arabia/dammam-khobar/': ('O Level Tutors in Dammam & Al Khobar | Valeem',
       'Online O Level, IGCSE and A Level tutors for students in Dammam, Al Khobar and Dhahran. One-to-one classes in Saudi time. Book a free demo class.'),
  'online-tuition-saudi-arabia/private-candidate-guide/': ('O Level as a Private Candidate in Saudi Arabia (2027)',
       'How to sit O Level and IGCSE exams privately in Saudi Arabia: British Council registration, May/June 2027 deadlines, fees and documents.'),
  'online-tuition-uae/': ('O Level & IGCSE Tutors in the UAE | Online | Valeem',
       'Online O Level, IGCSE and A Level tutors for families in Dubai, Abu Dhabi and Sharjah. One-to-one classes in UAE time. Book a free demo class.'),
  'online-tuition-uae/dubai/': ('O Level & IGCSE Tutors in Dubai | Online | Valeem',
       'One-to-one online O Level, IGCSE and A Level tuition for students in Dubai. Vetted teachers, classes after school in UAE time. Book a free demo.'),
  'online-tuition-uae/abu-dhabi/': ('O Level & IGCSE Tutors in Abu Dhabi | Valeem',
       'One-to-one online O Level, IGCSE and A Level tuition for students in Abu Dhabi. Vetted teachers, classes after school in UAE time. Book a free demo.'),
  'online-tuition-uae/sharjah/': ('O Level & IGCSE Tutors in Sharjah | Online | Valeem',
       'One-to-one online O Level, IGCSE and A Level tuition for students in Sharjah. Vetted teachers, classes after school in UAE time. Book a free demo.'),
  'guides/': ('Guides: O Level, IGCSE & Private Candidates | Valeem',
       'Guides for O Level, IGCSE and A Level families: private candidate registration in Saudi Arabia, the UAE and Pakistan, and June 2027 key dates.'),
  'private-candidate-programme/': ('O Level Private Candidate Tuition | Valeem',
       'One-to-one online preparation for O Level, IGCSE and A Level private candidates: a teacher per subject and a plan to your exam series. Free demo.'),
  'online-tuition-uae/private-candidate-guide/': ('IGCSE as a Private Candidate in the UAE (2027 Guide)',
       'How to sit IGCSE and O Level exams privately in the UAE: registration, May/June 2027 deadlines, fees, documents and how to prepare.'),
  'guides/o-level-private-candidate-pakistan/': ('O Level Private Candidate in Pakistan (2027 Guide)',
       'Register as an O Level or A Level private candidate in Pakistan: British Council SRS, 4 February 2027 deadline, fees and how to prepare.'),
  'guides/ibcc-equivalence-o-level-a-level/': ('IBCC Equivalence Calculator, Fee and Rules | O & A Level',
       'Turn O Level and A Level grades into IBCC marks with a free calculator. A* marks by year, the new 2026 rule, equivalence certificate fee, documents and steps.'),
  'guides/private-candidates-qatar-kuwait-bahrain-oman/': ('Private Candidates in Qatar, Kuwait, Bahrain & Oman (2027)',
       'Sit IGCSE, O Level or A Level privately in Qatar, Kuwait, Bahrain or Oman: British Council rules on age, ID, school letters and June 2027 dates.'),
  'guides/o-level-a-level-exam-timeline-2027/': ('O Level & A Level June 2027 Dates, Month by Month',
       'June 2027 O Level, IGCSE and A Level timeline: registration deadlines, exam dates, results days, remarks, November retakes and certificates.'),
  'guides/distance-education-saudi-arabia/': ('Distance Education in Saudi Arabia: Pakistani Families',
       'Distance education options in Saudi Arabia for Pakistani families: international schools, British Council private entry, FBISE matric, 2027 dates.'),
  'guides/online-school-vs-homeschool-vs-tuition/': ('Online School vs Homeschool vs Tuition | Valeem',
       'Online school, homeschool or tuition? How each works, how Cambridge exams are sat, how to check an online school is approved, and which fits.'),
  'guides/cambridge-homeschool-curriculum/': ('Homeschool Curriculum to IGCSE and O Level | Valeem',
       'A Cambridge homeschool curriculum from age 5 to IGCSE and O Level: the stages and ages, why Checkpoint is closed to private candidates, a plan by age.'),
  'guides/igcse-vs-gcse/': ('IGCSE vs GCSE: The Difference for Families Abroad',
       'IGCSE vs GCSE explained: who sets each, 9 to 1 and A* to G grades, what UK universities and IBCC accept, and which suits families in the Gulf.'),
  'guides/o-level-vs-igcse/': ('O Level or IGCSE? A Guide for Pakistani Families',
       'O Level vs IGCSE for Pakistani families in Pakistan and the Gulf: grades, Core and Extended, IBCC equivalence and the Cambridge move to IGCSE.'),
  'guides/o-level-igcse-results-2027/': ('O Level & IGCSE Results 2027: Dates and How to Check',
       'O Level and IGCSE results dates for January and August 2027, how to check online, what the marks mean, plus remark and retake deadlines.'),
  'guides/british-council-exam-fees/': ('British Council O Level & A Level Exam Fees (2027)',
       'What the British Council publishes on O Level, IGCSE and A Level exam fees: where 2027 amounts are shown, late fees and refund rules by country.'),
  'guides/alternative-to-practical-o-level-science/': ('Alternative to Practical: O Level Science Paper 4 Guide',
       'What Paper 4 asks for in O Level Physics 5054, Chemistry 5070 and Biology 5090, and a six-step routine to prepare for it without a lab.'),
  'guides/a-levels-without-school/': ('Can You Do A Levels Without Going to School?',
       'Yes, as a private candidate. Which A Levels work from home, how lab exams affect sciences, AS and A2 timing, and what universities and IBCC need.'),
  'guides/moving-back-to-pakistan-from-the-gulf/': ('Moving Back to Pakistan From the Gulf: School Options',
       'Best grade to move, O Level or Matric, the Urdu, Islamiyat and Pakistan Studies rule, and six things to finish in the Gulf before you leave.'),
  'in-the-news/': ('Valeem in the News: Press and Recognition',
       'Press coverage of Valeem: pre-seed funding, LEAP 2023 in Riyadh and the story of an online school for Pakistani families in the Gulf.'),
  'about/': ('About Valeem: Founders, Team and Facts',
       'Who runs Valeem: the three co-founders, the team, how teachers are vetted and the key facts about the online school, founded in Karachi in 2018.'),
  'contact/': ('Contact Valeem: WhatsApp, Phone and Email',
       'Reach a Valeem counsellor on WhatsApp or by phone at +92 332 2636574, or email contact@valeem.com. Book a free demo class.'),
  'privacy/': ('Privacy Policy | Valeem',
       'How Valeem collects, uses and protects personal information from parents and students, and how to ask for your details to be corrected or deleted.'),
  'terms/': ('Terms and Conditions | Valeem',
       'Plain-language terms for Valeem: the free demo, monthly fees, changing a teacher, refunds, conduct and how to contact us.'),
}

# Subject pages: (slug, name, code, level-specific hook)
SUBJ = {
  'o-level-mathematics-4024': ('O Level Maths 4024', 'O Level Mathematics 4024'),
  'o-level-additional-mathematics-4037': ('O Level Add Maths 4037', 'O Level Additional Mathematics 4037'),
  'o-level-physics-5054': ('O Level Physics 5054', 'O Level Physics 5054'),
  'o-level-chemistry-5070': ('O Level Chemistry 5070', 'O Level Chemistry 5070'),
  'o-level-biology-5090': ('O Level Biology 5090', 'O Level Biology 5090'),
  'o-level-economics-2281': ('O Level Economics 2281', 'O Level Economics 2281'),
  'o-level-pakistan-studies-2059': ('O Level Pakistan Studies 2059', 'O Level Pakistan Studies 2059'),
  'o-level-english-language-1123': ('O Level English 1123', 'O Level English Language 1123'),
  'o-level-islamiyat-2058': ('O Level Islamiyat 2058', 'O Level Islamiyat 2058'),
  'o-level-urdu-3247': ('O Level Urdu 3247', 'O Level Urdu First Language 3247'),
  'igcse-mathematics-0580': ('IGCSE Maths 0580', 'IGCSE Mathematics 0580'),
  'igcse-physics-0625': ('IGCSE Physics 0625', 'IGCSE Physics 0625'),
  'igcse-chemistry-0620': ('IGCSE Chemistry 0620', 'IGCSE Chemistry 0620'),
  'igcse-biology-0610': ('IGCSE Biology 0610', 'IGCSE Biology 0610'),
  'igcse-computer-science-0478': ('IGCSE Computer Science 0478', 'IGCSE Computer Science 0478'),
  'igcse-business-0264': ('IGCSE Business 0264', 'IGCSE Business 0264'),
  'igcse-economics-0455': ('IGCSE Economics 0455', 'IGCSE Economics 0455'),
  'igcse-accounting-0452': ('IGCSE Accounting 0452', 'IGCSE Accounting 0452'),
  'igcse-pakistan-studies-0448': ('IGCSE Pakistan Studies 0448', 'IGCSE Pakistan Studies 0448'),
  'igcse-islamiyat-0493': ('IGCSE Islamiyat 0493', 'IGCSE Islamiyat 0493'),
  'igcse-urdu-0539': ('IGCSE Urdu 0539', 'IGCSE Urdu Second Language 0539'),
  'a-level-urdu-9866': ('A Level Urdu 9866', 'A Level Urdu 9866'),
  'a-level-mathematics-9709': ('A Level Maths 9709', 'A Level Mathematics 9709'),
  'a-level-physics-9702': ('A Level Physics 9702', 'A Level Physics 9702'),
  'a-level-chemistry-9701': ('A Level Chemistry 9701', 'A Level Chemistry 9701'),
  'a-level-biology-9700': ('A Level Biology 9700', 'A Level Biology 9700'),
  'a-level-economics-9708': ('A Level Economics 9708', 'A Level Economics 9708'),
}
# 18 Dec 2026 (Work queue #20): titles lead with the plain words people search
# ("O Level Maths", "A Level Physics"); the syllabus code comes second, in brackets.
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from subjects_jan27 import PAGES as _P27, seo as _seo27  # noqa
SUBJ.update({s_: _seo27(s_) for s_ in _P27})
for slug, (short, full) in SUBJ.items():
    name, code = short.rsplit(' ', 1)
    t = f'{name} Tutor Online ({code}) | Valeem'
    if len(t) > 60: t = f'{name} Tutor ({code}) | Valeem'
    d = f'{name} ({code}) online tuition, one to one with a vetted teacher. Syllabus topics, past papers and classes in your time zone. Free demo.'
    if len(d) > 155: d = f'{name} ({code}) one-to-one online tuition with a vetted teacher. Past papers and classes in your time zone. Free demo.'
    META[f'online-tuition/{slug}/'] = (t, d)

from keyword_pages import P as _KW  # noqa
for s_, p_ in _KW.items():
    META[f'online-tuition/{s_}/'] = (p_['title'], p_['desc'])
META['online-tuition/free-study-kits/'] = ('Free O Level, IGCSE & A Level Notes and Tests | Valeem',
  'Free study kits for 28 subjects: short notes, topic tests with answers, syllabus checklists and formula sheets. Original questions. No sign-up.')
META['online-tuition-uae/maths-tutor/'] = ('Maths Tutor in the UAE | Online, One to One | Valeem', 'Online maths tutor for students in Dubai, Abu Dhabi and across the UAE. IGCSE, Edexcel, O Level and A Level, one to one. Free demo class.')

EXTRA = {}  # pages added by other builders register here via tools/seo_meta_extra.py if present
try:
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from seo_meta_extra import EXTRA  # noqa
except ImportError:
    pass
META.update(EXTRA)


def attr(s):
    return html.escape(s, quote=True)


def apply(path, title, desc):
    s = path.read_text(encoding='utf-8')
    t, d = attr(title), attr(desc)
    s = re.sub(r'<title>.*?</title>', f'<title>{t}</title>', s, count=1, flags=re.S)
    s, n = re.subn(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', s, count=1)
    if not n:
        s = s.replace('</title>', f'</title>\n<meta name="description" content="{d}">', 1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', s)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{t}">', s)
    s = re.sub(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{d}">', s)
    path.write_text(s, encoding='utf-8')


done, missing = 0, []
for key, (title, desc) in META.items():
    assert len(title) <= 62, (key, len(title), title)
    assert len(desc) <= 158, (key, len(desc), desc)
    files = [R / 'root-files/home-index.html', R / 'new-home/index.html'] if key == '' else [R / key / 'index.html']
    for f in files:
        if f.exists():
            apply(f, title, desc); done += 1
        elif key != '':
            missing.append(key)
print(f'seo_meta: {done} files updated', ('; not built yet: ' + ', '.join(missing)) if missing else '')
