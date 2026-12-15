"""City-specific content for the six city pages (13 Dec 2026).

Each city gets its own intro, three situations families there bring to us, three extra FAQs and its own
testimonials, so the pages are not near-copies of each other. Facts kept general and checkable:
- Many Pakistani families in Saudi Arabia have children in Pakistani community schools. Some teach Cambridge
  IGCSE/O Level and A Level; others follow Pakistan's federal board (FBISE, Matric and Intermediate).
- British Council Saudi Arabia offices: Riyadh, Jeddah, Al Khobar. British Council UAE: Abu Dhabi, Dubai, Sharjah
  (Sharjah-registered candidates sit in Dubai); IGCSE/A Level private candidates need an NOC.
- UAE school regulators: KHDA (Dubai), ADEK (Abu Dhabi), SPEA (Sharjah).
- IBCC: O Level abroad + A Level in Pakistan (or the reverse) requires Urdu, Islamiyat and Pakistan Studies.
"""

LOCAL = {
 'riyadh': dict(
    answer="Yes, your child can get a one-to-one O Level, IGCSE or A Level tutor in Riyadh without leaving home. Valeem's vetted teachers teach live online in Saudi time, after school or at the weekend, matched to your child's board and syllabus code. Book a free demo first, then choose a monthly plan.",
    h2='Tuition for Riyadh Families, Planned Around Your Week.',
    intro="Riyadh is home to a large Pakistani community, and its children sit in very different classrooms: Cambridge sections of community schools, British and American international schools, and schools that follow Pakistan's federal board. A tutor who only knows one of these is not enough. We match the teacher to your child's board, syllabus code and school calendar, and book classes around Riyadh's traffic-heavy evenings.",
    cases=[('Moving from Matric to O Level', "Students switching from an FBISE school to an O Level or IGCSE section often have gaps in English-medium science and in exam technique. We close those first, subject by subject."),
           ('Extra subjects the school does not offer', "Urdu, Islamiyat, Pakistan Studies, Additional Maths or Economics: students take them with us and sit them as private candidates at the British Council in Riyadh."),
           ('A Level for medicine or engineering', "Physics, Chemistry, Biology and Maths at A Level, with a plan that keeps IBCC equivalence in view if university in Pakistan is an option.")],
    faq=[('Can my child switch from a Matric (FBISE) school to O Level in Riyadh?', "Yes. Most students switch in Grade 8 or 9. We assess each subject first, then cover the gaps in English, Maths and the sciences before the O Level syllabus. Our IBCC guide explains which subjects to keep for equivalence in Pakistan.", ('IBCC guide', '/guides/ibcc-equivalence-o-level-a-level/')),
         ('What time are classes for students in Riyadh?', "Most Riyadh students take classes between 4 pm and 10 pm Saudi time on school days, or on Friday and Saturday. The time is fixed with you before the first class.", None),
         ('Do you teach students at British or American schools in Riyadh?', "Yes. We teach IGCSE and A Level for Cambridge and Pearson Edexcel, and support Grades 5 to 8 in English, Maths and Science whatever the school's curriculum.", None)],
    quotes=('qudoos', 'mahrukh', 'zynah')),
 'jeddah': dict(
    answer='Valeem gives students in Jeddah a one-to-one online teacher for IGCSE, O Level, AS and A2, with classes booked in Saudi time. Teachers are vetted on subject expertise and matched to the exact syllabus. It starts with a free demo class, followed by a monthly plan and a monthly meeting with parents.',
    h2='Tuition for Jeddah Families, From IGCSE to A2.',
    intro="Jeddah's Pakistani and South Asian families have a long Cambridge tradition, and many students take IGCSE or O Level in Grade 10 and then AS and A2 Level over two years. The pressure points are predictable: the jump from IGCSE to AS, the AS exams themselves, and choosing A Level subjects that keep university options open in Saudi Arabia, Pakistan and abroad. We plan for each of them.",
    cases=[('The jump to AS Level', "AS Maths, Physics and Chemistry move much faster than IGCSE. We start with the topics that trip students up in the first term, before mock exams."),
           ('AS now, A2 next year', "Many Jeddah schools sit AS in one series and A2 in the next. We keep the same teacher across both years, with past papers for each stage."),
           ('Private candidates in Jeddah', "Students who have left school, or need to retake, register with the British Council in Jeddah. We prepare them with a timeline to their exam series.")],
    faq=[('Do you help with the move from IGCSE to AS Level in Jeddah?', "Yes. It is the most common reason Jeddah families contact us. The teacher reviews the IGCSE foundations the AS course assumes, then follows the AS syllabus with past papers from the start.", None),
         ('Can my child retake an A Level subject as a private candidate in Jeddah?', "Yes. Private candidates register with the British Council in Jeddah, and we prepare them one to one for the series they choose. Our Saudi guide has the steps and dates.", ('Saudi guide', '/online-tuition-saudi-arabia/private-candidate-guide/')),
         ('What time are classes for students in Jeddah?', "Usually between 4 pm and 10 pm Saudi time on school days, with weekend slots on Friday and Saturday. The time is agreed with you before the first class.", None)],
    quotes=('jeddah', 'aiza', 'nabiha')),
 'dammam-khobar': dict(
    answer='Students in Dammam, Al Khobar and Dhahran can study O Level, IGCSE and A Level subjects one-to-one online with Valeem, in Saudi time. A vetted teacher is matched to the board and syllabus, so distance from a tuition centre stops mattering. The first class is a free demo, and plans run monthly.',
    h2='Tuition Across the Eastern Province.',
    intro="Families in Dammam, Al Khobar, Dhahran and nearby towns are spread out, and good subject teachers for O Level and A Level can be hard to find locally, especially for private candidates. Online classes remove the distance: your child learns at home with a vetted teacher, whichever part of the Eastern Province you live in.",
    cases=[('A Level private candidates', "Students who study outside school and register with the British Council in Al Khobar. We give each subject its own teacher and a plan to the exam series."),
           ('Finding a teacher for every subject', "Physics, Chemistry and Maths teachers for A Level are the hardest to find locally. We match a specialist for each subject."),
           ('Sitting exams after a move', "Families who moved from Pakistan or another Gulf city mid-year, and need to keep the same syllabus and exam series.")],
    faq=[('Where do private candidates in Dammam and Al Khobar register?', "With the British Council at its Al Khobar office, the nearest for Dammam and Dhahran. Dates and fees change each series, so confirm them with the British Council. Our Saudi guide explains the steps.", ('Saudi guide', '/online-tuition-saudi-arabia/private-candidate-guide/')),
         ('Do you teach students in Dhahran and Jubail too?', "Yes. Classes are online, so we teach students anywhere in the Eastern Province and the rest of Saudi Arabia, in Saudi time.", None),
         ('My child studies at home. Can you prepare them for A Levels?', "Yes. Our Private Candidate Programme gives each subject a vetted teacher and works back from the exam series, with past papers in the final weeks.", ('Private Candidate Programme', '/private-candidate-programme/'))],
    quotes=('fatima', 'huzaifa', 'affan')),
 'dubai': dict(
    answer="Valeem offers one-to-one online tuition for IGCSE, O Level and A Level students in Dubai, for Cambridge and Pearson Edexcel. Classes are live, after school in UAE time, with a vetted teacher who knows your child's syllabus. Try a free demo class, then continue on a monthly plan if the teacher is right.",
    h2='Tuition for Dubai Families, Whatever the School.',
    intro="Dubai's schools are regulated by the KHDA and follow many curricula: British, American, IB, Indian and Pakistani. Students on the British track take IGCSE and A Level, mostly with Cambridge or Pearson Edexcel. We match a teacher to the exact board and syllabus your child sits, and book classes after school in UAE time.",
    cases=[('IGCSE alongside a busy school week', "One-to-one support in the two or three subjects that need it most, without a drive to a tuition centre."),
           ('Urdu, Islamiyat or Pakistan Studies', "Subjects many Dubai schools don't teach, but which Pakistani students need if they may study in Pakistan later."),
           ('Private candidates in Dubai', "The British Council UAE registers private candidates online, with exams in Dubai. IGCSE and A Level private candidates need a No Objection Certificate.")],
    faq=[('Do you teach Pearson Edexcel IGCSE as well as Cambridge in Dubai?', "Yes. We match a teacher to your child's board and syllabus, Cambridge or Pearson Edexcel, for IGCSE, AS and A Level.", None),
         ('Does my child need Urdu or Islamiyat if we may move back to Pakistan?', "Possibly. If O Levels are taken abroad and A Levels in Pakistan, IBCC requires Urdu, Islamiyat and Pakistan Studies. Our IBCC guide explains when.", ('IBCC guide', '/guides/ibcc-equivalence-o-level-a-level/')),
         ('What time are classes for students in Dubai?', "Usually between 3 pm and 9 pm UAE time on weekdays, or at the weekend. The time is agreed with you before the first class.", None)],
    quotes=('naufal', 'akifa', 'dua')),
 'abu-dhabi': dict(
    answer='In Abu Dhabi and Al Ain, Valeem teaches IGCSE, O Level and A Level subjects live online, one student to one teacher. Your child keeps the same vetted teacher each week, at a time that fits UAE school hours. Families start with a free demo class and then move to a monthly plan.',
    h2='Tuition for Abu Dhabi and Al Ain Families.',
    intro="Schools in Abu Dhabi and Al Ain are regulated by ADEK, and many British-curriculum schools prepare students for IGCSE and A Level. Families often look for support in the sciences and Maths at A Level, and in the subjects their school doesn't teach. Classes run online in UAE time, so distance across the emirate doesn't matter.",
    cases=[('A Level sciences', "Physics, Chemistry and Biology for students aiming at medicine or engineering, in the UAE, Pakistan or abroad."),
           ('Families in Al Ain', "Fewer specialist tutors nearby; online one-to-one classes give access to the same teachers as in the city."),
           ('Private candidates', "The British Council UAE has an Abu Dhabi office and exam venue. IGCSE and A Level private candidates need a No Objection Certificate.")],
    faq=[('Do you teach students in Al Ain?', "Yes. Classes are online, so students in Al Ain and anywhere in the emirate learn with the same vetted teachers, in UAE time.", None),
         ('Can my child sit IGCSEs privately in Abu Dhabi?', "Yes. The British Council UAE registers private candidates online and has an exam venue in Abu Dhabi. IGCSE and A Level private candidates need a No Objection Certificate. Our UAE guide explains the steps.", ('UAE guide', '/online-tuition-uae/private-candidate-guide/')),
         ('What time are classes for students in Abu Dhabi?', "Usually between 3 pm and 9 pm UAE time on weekdays, or at the weekend. The time is agreed with you before the first class.", None)],
    quotes=('minahil', 'shireen', 'taha')),
 'sharjah': dict(
    answer='Families in Sharjah and Ajman can book one-to-one online tuition with Valeem for IGCSE, O Level and A Level, with no evening drive to Dubai. Classes are live, in UAE time, with a vetted teacher matched to the syllabus. A free demo comes first, so your child meets the teacher before you commit.',
    h2='Tuition for Sharjah and Ajman Families.',
    intro="Sharjah's private schools are overseen by SPEA, and Sharjah and Ajman are home to many Pakistani families whose children take IGCSE, O Level or Pakistan's federal board exams. Evening traffic towards Dubai makes after-school tuition centres hard to reach, which is exactly where online one-to-one classes help.",
    cases=[('No evening drive', "Classes at home after school in UAE time, so there is no commute to a tuition centre in Sharjah or Dubai."),
           ('Switching boards', "Students moving between Pakistani-curriculum schools and IGCSE or O Level sections, with gaps to close in English-medium science and Maths."),
           ('Private candidates', "The British Council UAE has an office in Sharjah; candidates registered there sit their exams in Dubai. IGCSE and A Level private candidates need a No Objection Certificate.")],
    faq=[('Where do private candidates in Sharjah sit their exams?', "Candidates registered with the British Council UAE's Sharjah office sit their exams in Dubai. IGCSE and A Level private candidates need a No Objection Certificate. Our UAE guide explains the steps.", ('UAE guide', '/online-tuition-uae/private-candidate-guide/')),
         ('Do you teach students in Ajman?', "Yes. Classes are online, so students in Ajman, Sharjah and across the UAE learn with the same vetted teachers, in UAE time.", None),
         ('My child is moving from a Pakistani-curriculum school to IGCSE. Can you help?', "Yes. We assess each subject first and close the gaps in English, Maths and the sciences before following the IGCSE or O Level syllabus.", None)],
    quotes=('ansari', 'mahrukh', 'naufal')),
}
