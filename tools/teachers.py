# =====================================================================
# OUR TEACHERS  /our-teachers/   (exec'd at the end of build_landing.py)
# Source: Google Form "Valeem Teacher Profile for the Website", replies 17-24 Dec 2026, each with the consent box ticked
# (display name, photo, subjects, qualifications, bio, intro video may be published; phone and email never).
# Bios are edited from the teachers' own text into third person. Results the teachers reported (grade counts, pass rates)
# are NOT shown until Ghayas confirms them (manual s2: no unapproved statistic or result). Phone, email, LinkedIn: not shown.
# Photos: crops from the form uploads. Duaa and Maliha: photos Ghayas sent on 30 Dec 2026 (Maliha's with a mask, his choice).
# =====================================================================
url = f'{B}/our-teachers/'
TEACHERS = [
    # slug, display name, subjects, levels and boards, qualification line, experience, teaches from, languages, bio, style line, subject links
    ('shoaib', 'Sir Shoaib Ahmed Ghani', 'Chemistry', 'O Level, IGCSE, AS and A Level, IB · Cambridge, Pearson Edexcel, AQA, OCR, IB',
     'MSc Applied Chemistry, University of Karachi', 'More than 15 years', 'Karachi, Pakistan', 'English, Urdu',
     'Shoaib has taught Chemistry for 16 years, the last eight of them online. He holds an MSc in Applied Chemistry from the University of Karachi and completed Cambridge training in 2018. He teaches Cambridge O Level, IGCSE and A Level, Pearson Edexcel IGCSE and International A Level, AQA and OCR courses, and IB Chemistry at SL and HL.',
     'A five-step method: clear concepts, structured notes, targeted worksheets, topical past papers for mark-scheme technique, then timed full papers.',
     [('O Level Chemistry 5070', '/online-tuition/o-level-chemistry-5070/'), ('A Level Chemistry 9701', '/online-tuition/a-level-chemistry-9701/')]),
    ('moosa', 'Prof. Mrs Moosa', 'Urdu', 'O Level, IGCSE, AS and A Level · Cambridge, Pearson Edexcel, AQA',
     "Master's in Urdu, Jinnah University for Women", 'More than 15 years', 'Karachi, Pakistan', 'Urdu',
     'Mrs Moosa teaches Urdu for O Level, IGCSE and A Level. She pairs a love of classical and modern Urdu literature with exam-focused teaching, building strong comprehension, writing and spoken fluency. She has attended Cambridge workshops for O Level, IGCSE and A Level Urdu.',
     'A warm, friendly class where every student feels at home and learns to love and value Urdu.',
     [('O Level Urdu 3247', '/online-tuition/o-level-urdu-3247/'), ('IGCSE Urdu 0539', '/online-tuition/igcse-urdu-0539/'), ('A Level Urdu 9866', '/online-tuition/a-level-urdu-9866/')]),
    ('maliha', 'Ms Maliha A. M.', 'English, Economics, Business Studies, Mathematics', 'IGCSE, O Level, AS and A Level · Cambridge, Pearson Edexcel',
     'MA Economics, University of Karachi; B.Ed (Hons); PGD in Advanced English Language Teaching', 'More than 15 years', 'Karachi, Pakistan', 'English, Urdu',
     'Maliha has taught Cambridge IGCSE, O Level and A Level English, Business Studies, Economics and Mathematics for over 16 years. She holds an MA in Economics from the University of Karachi, a B.Ed (Honours) with the Best Graduate Award, a postgraduate diploma in Advanced English Language Teaching and a CMA, and is TEFL-certified.',
     'Open questions, real-world examples and steady feedback, so students learn to think critically and solve problems on their own.',
     [('O Level English 1123', '/online-tuition/o-level-english-language-1123/'), ('O Level Economics 2281', '/online-tuition/o-level-economics-2281/'), ('A Level Economics 9708', '/online-tuition/a-level-economics-9708/')]),
    ('duaa', 'Ms Duaa Hannan Siddiqui', 'Biology, Chemistry, Physics, English', 'Grade 6 to 8, IGCSE, O Level, GCSE, IB, homeschool · Cambridge, Pearson Edexcel, AQA, IB',
     'MPhil Biotechnology; B.Ed; TESOL certified; Cambridge trained', '10 to 15 years', '', 'English',
     'Duaa holds an MPhil in Biotechnology and a B.Ed, and is a TESOL-certified trainer and Cambridge-trained teacher. She teaches Science and English from Grade 6 to IGCSE and O Level, including homeschooled students, with interactive lessons that make difficult ideas simple.',
     'Concept-based, interactive teaching that makes Science and English simple and builds confidence.',
     [('O Level Biology 5090', '/online-tuition/o-level-biology-5090/'), ('Homeschool Pathways', '/homeschool-pathways/')]),
    ('muzammil', 'Sir Muzammil', 'Mathematics, Additional Mathematics, Computer Science', 'Grade 6 to 8, IGCSE, O Level, AS and A Level · Cambridge, Pearson Edexcel, AQA, OCR',
     'Final-year BS Computer Science, FAST-NUCES Lahore', '2 to 5 years', 'Lahore, Pakistan', 'English, Urdu',
     'Muzammil Ahmed Bhatti is a final-year BS Computer Science student at FAST-NUCES Lahore, where he is a Teaching Assistant for Data Structures and Algorithms. He has taught IGCSE and O Level Mathematics, Additional Mathematics and programming online for over two years, and works in AI and machine learning.',
     'Concept-first teaching with structured practice, regular feedback and clear progress updates for parents.',
     [('O Level Maths 4024', '/online-tuition/o-level-mathematics-4024/'), ('O Level Add Maths 4037', '/online-tuition/o-level-additional-mathematics-4037/'), ('IGCSE Maths 0580', '/online-tuition/igcse-mathematics-0580/')]),
    ('zainah', 'Miss Zainah', 'Computer Science, ICT', 'O Level, IGCSE, AS Level · Cambridge, Pearson Edexcel, AQA',
     'BS Computer Science, IBA Karachi', '2 to 5 years', 'Karachi, Pakistan', 'English, Urdu',
     'Zainah Omair teaches Computer Science and ICT for O Level, IGCSE and AS Level, and has four years of online teaching experience across Cambridge, AQA and Pearson Edexcel courses. She specialises in Python, C++, SQL, pseudocode and Scratch, using hands-on coding, visual tools and simple analogies to build strong fundamentals.',
     'Hands-on coding, visual tools and everyday analogies, so students understand the logic and feel confident in exams.',
     [('All IGCSE and O Level subjects', '/online-tuition/')]),
]


def _tcard(t):
    slug, name, subj, lv, qual, yrs, frm, lang, bio, style, links = t
    meta = [('Teaches', subj), ('Levels and boards', lv), ('Qualification', qual), ('Experience', yrs)] + ([('Teaches from', frm)] if frm else []) + [('Teaches in', lang)]
    dl = ''.join(f'<div><dt>{a}</dt><dd>{b_}</dd></div>' for a, b_ in meta)
    ln = ' · '.join(f'<a href="{B}{u}">{x}</a>' for x, u in links)
    pic = (f'<img class="face" src="/our-teachers/images/{slug}.webp" alt="{name}, {subj} teacher at Valeem" width="140" height="140" loading="lazy">'
           if os.path.exists(f'{R}/our-teachers/images/{slug}.webp') else f'<span class="ini t-ini" aria-hidden="true">{_ini(name.replace("Ms ", "").replace("Sir ", "").replace("Miss ", ""))}</span>')
    return f'''      <article class="card person tcard" id="{slug}">
        <div class="t-top">{pic}<div><h3>{name}</h3><p class="role">{subj}</p></div></div>
        <p>{bio}</p>
        <p class="t-style">&ldquo;{style}&rdquo;</p>
        <dl class="t-meta">{dl}</dl>
        <p class="t-links">{ln}</p>
      </article>'''


T_CSS = ('.tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:20px;margin-top:24px}'
         '.person .face{width:96px;height:96px;border-radius:50%;object-fit:cover;border:3px solid var(--wash);flex:none}'
         '.person .role{color:var(--plum-deep);font-weight:600;font-size:.95rem;margin:2px 0 0}'
         '.tcard .t-ini{width:96px;height:96px;border-radius:50%;background:var(--plum);color:#fff;display:grid;place-items:center;font:700 1.6rem/1 var(--display);flex:none}'
         '.tcard .t-top{display:flex;gap:16px;align-items:center}.tcard h3{margin:0}'
         '.tcard .t-style{font-style:italic;color:var(--plum-deep);border-left:3px solid var(--wash);padding-left:12px;margin:0}'
         '.tcard .t-meta{display:grid;gap:6px;margin:4px 0 0;font-size:.9rem}.tcard .t-meta div{display:grid;grid-template-columns:130px 1fr;gap:10px}'
         '.tcard dt{font-weight:700;color:var(--plum-deep)}.tcard dd{margin:0;color:var(--muted)}.tcard .t-links{font-size:.9rem;margin:0}'
         '@media (max-width:600px){.tgrid{grid-template-columns:1fr}.tcard .t-meta div{grid-template-columns:1fr;gap:0}}')

# ---------------------------------------------------------------------
# TEACHER VIDEOS: intro reels posted on the Valeem Facebook page (facebook.com/studyatvaleem).
# Ghayas, 27 Dec 2026: embed the Facebook reels (not YouTube). Click-to-play: nothing loads from Facebook
# until a visitor taps, so the page stays fast. Standing approval: after the first video, later reels are
# added the same way (manual s7 #12). Description = the reel's own caption, nothing added.
# slug (card id or ''), display name, subject, Facebook reel id, upload date, caption
from urllib.parse import quote
VIDEOS = [
    ('shoaib', 'Sir Shoaib Ahmed Ghani', 'Chemistry', '1163861663288962', '2026-12-27',
     'Meet Sir Shoaib, Chemistry teacher for O Level, IGCSE and A Level.'),
    ('moosa', 'Prof. Mrs Moosa', 'Urdu', '1987076992676661', '2026-12-29',
     'Meet Prof. Mrs Moosa, Urdu teacher for O Level, IGCSE and A Level.'),
    ('muzammil', 'Sir Muzammil', 'Maths, Add Maths, Computer Science', '1656124065674243', '2026-12-31',
     'Meet Sir Muzammil, Maths, Add Maths and Computer Science teacher.'),
]


def _fb_embed(rid):
    return 'https://www.facebook.com/plugins/video.php?href=' + quote(f'https://www.facebook.com/reel/{rid}/', safe='') + '&show_text=false&width=300&autoplay=true'


def _vcard(v):
    slug, name, subj, rid, _d, cap = v
    face = (f'<img src="/our-teachers/images/{slug}.webp" alt="" width="120" height="120" loading="lazy">'
            if slug and os.path.exists(f'{R}/our-teachers/images/{slug}.webp') else f'<span class="ini" aria-hidden="true">{_ini(name.replace("Ms ", "").replace("Sir ", "").replace("Dr ", "").replace("Prof. Mrs ", ""))}</span>')
    more = f'<a href="#{slug}">Read {name.split()[1] if name.startswith(("Sir", "Ms", "Dr")) else name}\'s profile</a> · ' if slug else ''
    return f'''      <figure class="vcard" id="video-{rid}">
        <button type="button" class="vplay" data-src="{_fb_embed(rid)}" aria-label="Play {name}'s intro video (opens the Facebook player)">
          {face}<span class="vbtn" aria-hidden="true">&#9658;</span><span class="vname">{name}</span><span class="vsub">{subj}</span>
        </button>
        <figcaption>{cap}<br>{more}<a href="https://www.facebook.com/reel/{rid}/" rel="noopener" target="_blank">Watch on Facebook</a></figcaption>
      </figure>'''


V_CSS = ('.vgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,300px));gap:20px;margin-top:24px}'
         '.vcard{margin:0}.vplay{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;'
         'width:100%;aspect-ratio:9/16;max-height:520px;border-radius:18px;background:linear-gradient(160deg,var(--plum),#2e1250);color:#fff;text-align:center;padding:20px}'
         '.vplay:focus-visible{outline:3px solid #FF8B00;outline-offset:3px}'
         '.vplay img,.vplay .ini{width:110px;height:110px;border-radius:50%;object-fit:cover;border:3px solid rgba(255,255,255,.6)}'
         '.vplay .ini{display:grid;place-items:center;background:#FF8B00;font:700 2rem/1 var(--display)}'
         '.vbtn{width:64px;height:64px;border-radius:50%;background:#FF8B00;display:grid;place-items:center;font-size:1.6rem;padding-left:5px;box-sizing:border-box}'
         '.vname{font:700 1.15rem/1.2 var(--display)}.vsub{opacity:.85;font-size:.95rem}'
         '.vcard iframe{width:100%;aspect-ratio:9/16;max-height:520px;border:0;border-radius:18px;background:#000}'
         '.vcard figcaption{font-size:.9rem;color:var(--muted);margin-top:10px}'
         '@media (max-width:600px){.vgrid{grid-template-columns:1fr;justify-items:center}.vcard{width:100%;max-width:320px}}')
V_JS = ('<script>document.querySelectorAll(".vplay").forEach(function(b){b.addEventListener("click",function(){var f=document.createElement("iframe");'
        'f.src=b.dataset.src;f.title=b.getAttribute("aria-label");f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.allowFullscreen=true;'
        'b.replaceWith(f);if(window.gtag)gtag("event","teacher_video_play",{location:b.closest("figure").id});});});</script>')
vcards = '\n'.join(_vcard(v) for v in VIDEOS)
videos_ld = [{"@context": "https://schema.org", "@type": "VideoObject", "name": f"{v[1]}, {v[2]} teacher at Valeem", "description": v[5],
              "thumbnailUrl": [f"{B}/our-teachers/images/{v[0]}.webp" if v[0] and os.path.exists(f'{R}/our-teachers/images/{v[0]}.webp') else B + '/new-home/images/share.jpg'],
              "uploadDate": v[4] + "T21:00:00+05:00", "embedUrl": _fb_embed(v[3]).replace('&autoplay=true', ''), "url": f"{url}#video-{v[3]}", "publisher": ORG} for v in VIDEOS]


def _with_video(t):
    v = next((x for x in VIDEOS if x[0] == t[0]), None)
    return _tcard(t).replace('<p class="t-links">', f'<p class="t-links"><a href="#video-{v[3]}">Watch the intro video</a> · ', 1) if v else _tcard(t)


cards = '\n'.join(_with_video(t) for t in TEACHERS)
checks = ''.join(f'<li><b>{a}</b>{b_}</li>' for a, b_ in [
    ('Application', 'Every teacher applies with their subjects, levels and teaching history.'),
    ('Proof of subject expertise', 'An A or B grade in the subject, or a BSc, MSc or PhD in it.'),
    ('One-to-one interview', 'A live interview and teaching check with our academic team.'),
    ('Onboarding and training', 'Training in live online teaching, our class rules and parent updates.')])
qs = [
    ("Can I choose my child's teacher?", "Tell your counsellor which teacher you would like. If they teach your child's board and level and have a free slot at your time, we will arrange the demo with them; otherwise we match the closest fit."),
    ("Are these all of Valeem's teachers?", "No. Valeem works with more than 650 vetted educators. These are some of the teachers who have shared their profiles so far, and we add more as they do."),
    ("What if the teacher is not the right fit?", "Tell your counsellor. We replace the teacher with another suitable one."),
    ("Where do the teachers teach from?", "Most of our teachers are in Pakistan and teach live online to families in Saudi Arabia, the UAE, the wider Gulf, the UK and elsewhere, at times that suit the family."),
]
fs, ld = faq([("", qs)], title='Questions About Our Teachers.')
people = {"@context": "https://schema.org", "@type": "ItemList", "name": "Valeem teachers", "itemListElement": [
    {"@type": "ListItem", "position": i + 1, "item": {"@type": "Person", "name": t[1], "jobTitle": f"{t[2]} teacher", "worksFor": ORG,
     **({"image": f"{B}/our-teachers/images/{t[0]}.webp"} if os.path.exists(f'{R}/our-teachers/images/{t[0]}.webp') else {}), "knowsAbout": t[2], "url": f"{url}#{t[0]}"}} for i, t in enumerate(TEACHERS)]}
main = page_hero(f'<a href="{B}/about/">About</a> / Our teachers', 'Our teachers',
                 'Meet Some of <em>Our Teachers.</em>',
                 "Valeem's teachers teach Cambridge, Pearson Edexcel and other boards one-to-one, live online. Each one passes four checks before teaching: an application, proof of subject expertise, a one-to-one interview, and onboarding and training. Here are some of them, with their subjects, qualifications and how they teach.",
                 HERO_CTA, [('i-user', '650+ vetted educators'), ('i-cap', 'Four checks'), ('i-globe', 'Families in 14+ countries')], 'a-level.webp', 'A teacher giving a live online lesson') \
    + f'''
<section id="videos">
  <div class="wrap">
    <div class="head"><p class="kicker">On video</p><h2>Meet Our Teachers on Video.</h2><p class="lede">Short introductions in the teachers' own words. Tap to play.</p></div>
    <div class="vgrid">
{vcards}
    </div>
  </div>
</section>
<section id="teachers" class="wash">
  <div class="wrap">
    <div class="head"><p class="kicker">Profiles</p><h2>Teachers Families Can Book.</h2><p class="lede">Ask your counsellor for any teacher below when you book the free demo.</p></div>
    <div class="tgrid">
{cards}
    </div>
  </div>
</section>
<section id="checks">
  <div class="wrap">
    <div class="head"><p class="kicker">How we choose</p><h2>Four Checks Before Anyone Teaches.</h2></div>
    <ol class="steps-plain">{checks}</ol>
    <div class="cta-row"><a class="btn btn-ghost" href="{B}/about/">About Valeem</a> <a class="btn btn-ghost" href="{B}/teach-at-valeem/">Teach at Valeem</a></div>
  </div>
</section>
''' + form_section([], title='Book a Free Demo With One of Our Teachers.', lede="Tell us the subject, board and grade, and which teacher you would like. A counsellor will arrange a free demo at your time.", form_title='Register for a free trial lesson', wash=False) + fs
h = head('Our Teachers: O Level, IGCSE and A Level Tutors | Valeem', "Meet some of Valeem's online O Level, IGCSE and A Level teachers: their subjects, qualifications, experience and teaching style. Book a free demo.",
         url, 'Our Teachers | Valeem', "Meet some of Valeem's online teachers.", B + '/new-home/images/share.jpg', [people, ld, crumbs_ld('Our teachers', url)] + videos_ld)
h = h.replace('</style>', T_CSS + V_CSS + '</style>', 1)
write(f'{R}/our-teachers/index.html', absimg(page(h, ' data-lead="OUR TEACHERS PAGE"', '', main), 'new-home').replace('</body>', V_JS + '\n</body>', 1))
print('built our-teachers page')
