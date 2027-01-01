"""Academic look for subject pages (Ghayas, 31 Dec 2026: less template, more like an engaging academic site).
Every page opens with one original exam-style question for its own subject: the student writes an answer, opens the mark
scheme and marks their own work. No stock photo, pills, caps labels or card grids. Four families change the opening's
arrangement and the order of the page. QUESTIONS are Valeem originals, never past-paper questions; calculated answers
were checked by running them. Subject teachers review them (31 Dec 2026)."""
import re
from scenes import scene, S as SCENES, CSS as SCENE_CSS
import subjects_jan27 as J
import keyword_pages as KW

FAMILY = {}
for fam, slugs in {
    'maths': 'o-level-mathematics-4024 o-level-additional-mathematics-4037 igcse-mathematics-0580 a-level-mathematics-9709 igcse-computer-science-0478',
    'science': 'o-level-physics-5054 o-level-chemistry-5070 o-level-biology-5090 igcse-physics-0625 igcse-chemistry-0620 igcse-biology-0610 a-level-physics-9702 a-level-chemistry-9701 a-level-biology-9700',
    'commerce': 'o-level-economics-2281 a-level-economics-9708 igcse-business-0264',
    'reading': 'o-level-pakistan-studies-2059 igcse-pakistan-studies-0448 o-level-islamiyat-2058 igcse-islamiyat-0493 o-level-english-language-1123 o-level-urdu-3247 igcse-urdu-0539 a-level-urdu-9866',
}.items():
    for s_ in slugs.split():
        FAMILY[s_] = fam

FAMILY.update(J.FAMILY)

CIRCUIT = '''<svg viewBox="0 0 360 150" role="img" aria-label="A 6.0 volt battery in series with a 4.0 ohm resistor and an 8.0 ohm resistor" class="fig"><path d="M168 28H40V118H90M150 118H210M270 118H320V28H182"/><path d="M168 14V42M182 20V36" /><rect x="90" y="106" width="60" height="24"/><rect x="210" y="106" width="60" height="24"/><text x="157" y="62">6.0 V</text><text x="102" y="98">4.0 Ω</text><text x="222" y="98">8.0 Ω</text></svg>'''
TANGENT = '''<svg viewBox="0 0 360 194" role="img" aria-label="Sketch of the curve y = x squared + 2x + 1 with a straight line touching it at one point" class="fig"><path d="M14 150H346M170 6V190"/><path class="hot" d="M32.4 19.3Q138 280.7 243.6 19.3"/><path d="M170 186L247.8 11" stroke-dasharray="6 5"/><circle cx="234" cy="42" r="4.5"/><text x="66" y="40">y = x² + 2x + 1</text><text x="258" y="24">y = kx − 3</text></svg>'''
THROW = '''<svg viewBox="0 0 360 170" role="img" aria-label="Velocity-time sketch: a straight line falling from 14 metres per second through zero" class="fig"><path d="M46 12V160M46 86H340"/><path class="hot" d="M46 26L290 146"/><text x="4" y="30">14</text><text x="24" y="91">0</text><text x="292" y="78">time</text><text x="54" y="16">velocity (m/s)</text></svg>'''

# slug: (topic, stem, [(marks, mark-scheme point)], optional extra dict)
QUESTIONS = {
 'o-level-mathematics-4024': ('Percentages', '<p>A shop cuts the price of a jacket by 15%. The sale price is Rs 5,100.</p><p>Find the original price.</p>',
   [(1, 'Rs 5,100 is 85% of the original price'), (1, '5,100 ÷ 0.85 = Rs 6,000')], 'Adding 15% to Rs 5,100 is a common mistake. The 15% was taken from the original price, not the sale price.'),
 'igcse-mathematics-0580': ('Probability', '<p>The probability that it rains on any day is 0.3. Each day is independent of the others.</p><p>Find the probability that it rains on exactly one of the next two days.</p>',
   [(1, '0.3 × 0.7 for rain, then no rain'), (1, 'Two orders are possible, so multiply by 2'), (1, '0.42')], 'Stopping at 0.21 is the usual slip. "Exactly one" can happen on the first day or the second.'),
 'o-level-additional-mathematics-4037': ('Quadratic functions', '<p>The line y = kx − 3 is a tangent to the curve y = x² + 2x + 1.</p>' + TANGENT + '<p>Find the two possible values of k.</p>',
   [(1, 'Set equal: x² + (2 − k)x + 4 = 0'), (1, 'A tangent means one root, so the discriminant is 0'), (1, '(2 − k)² − 16 = 0'), (1, 'k = −2 or k = 6')], 'It is easy to forget that 2 − k can be −4 as well as 4.'),
 'a-level-mathematics-9709': ('Differentiation', '<p>A curve has equation y = x³ − 6x² + 9x + 2.</p><p>Find the coordinates of its stationary points and say whether each is a maximum or a minimum.</p>',
   [(1, 'dy/dx = 3x² − 12x + 9'), (1, 'Solves dy/dx = 0 to get x = 1 and x = 3'), (1, 'Points (1, 6) and (3, 2)'), (1, 'Second derivative 6x − 12'), (1, 'Maximum at (1, 6), minimum at (3, 2), with the sign of the second derivative shown')], 'Full marks need the reason. Writing "max" and "min" without a test loses the last mark.'),
 'igcse-computer-science-0478': ('Algorithms', '<p>Read this algorithm.</p><pre>Total ← 0\nFOR Count ← 1 TO 4\n    Total ← Total + Count * 2\nNEXT Count\nOUTPUT Total</pre><p>(a) State the output.<br>(b) Describe the changes needed so that the user chooses how many times the loop runs.</p>',
   [(1, '(a) 20'), (1, '(b) Input a value, such as Limit, before the loop starts'), (1, '(b) Change the loop to FOR Count ← 1 TO Limit')], 'Draw a trace table for part (a). Total goes 2, 6, 12, 20.'),
 'o-level-physics-5054': ('Forces and energy', '<p>A book is pushed 2.0 m across a table at a constant speed by a horizontal force of 6.0 N.</p><p>(a) Calculate the work done by the force.<br>(b) State the size of the friction on the book, and explain how you know.</p>',
   [(1, '(a) 6.0 × 2.0 = 12 J'), (1, '(b) 6.0 N'), (1, '(b) Constant speed in a straight line means no resultant force, so the two forces are equal')], 'Many students write that friction must be smaller because the book is moving. It is moving at a constant speed, so it is not.'),
 'igcse-physics-0625': ('Electric circuits', '<p>A battery is connected to two resistors in series.</p>' + CIRCUIT + '<p>(a) Calculate the current in the circuit.<br>(b) Calculate the potential difference across the 8.0 Ω resistor.</p>',
   [(1, '(a) Total resistance = 12 Ω'), (1, '(a) 6.0 ÷ 12 = 0.50 A'), (1, '(b) 0.50 × 8.0 = 4.0 V')], 'Check with common sense: the larger resistor should take the larger share of the 6.0 V.'),
 'a-level-physics-9702': ('Kinematics', '<p>A ball is thrown vertically upwards at 14 m s⁻¹. Air resistance is negligible and g = 9.81 m s⁻².</p>' + THROW + '<p>Calculate the maximum height of the ball and the total time before it returns to the thrower’s hand.</p>',
   [(1, 'v² = u² + 2as with v = 0 at the top'), (1, 'Height = 14² ÷ (2 × 9.81) = 10 m'), (1, 'Uses symmetry, or displacement = 0, for the return'), (1, 'Time = 2 × 14 ÷ 9.81 = 2.9 s')], 'Give both answers to two significant figures, because the speed is given to two.'),
 'o-level-chemistry-5070': ('Moles', '<p>Calcium carbonate breaks down when it is heated.</p><p class="eq">CaCO₃ → CaO + CO₂</p><p>Calculate the mass of calcium oxide made from 25.0 g of calcium carbonate.<br><small>A<sub>r</sub>: Ca 40, C 12, O 16</small></p>',
   [(1, '25.0 ÷ 100 = 0.25 mol of CaCO₃'), (1, '1 : 1 ratio, so 0.25 mol of CaO'), (1, '0.25 × 56 = 14.0 g')], 'Write the moles line even if you can do it in your head. It earns marks when the final answer goes wrong.'),
 'igcse-chemistry-0620': ('Identifying ions', '<p>A student adds aqueous sodium hydroxide to a solution of salt X. A green precipitate forms. Its surface turns brown when it is left to stand.</p><p>(a) Identify the metal ion in X.<br>(b) Write an ionic equation for the reaction.</p>',
   [(1, '(a) Iron(II), Fe²⁺'), (1, '(b) Fe²⁺ and OH⁻ on the left, Fe(OH)₂ on the right'), (1, '(b) Balanced: Fe²⁺ + 2OH⁻ → Fe(OH)₂')], '"Iron" alone does not earn the mark. The charge is what the test shows.'),
 'a-level-chemistry-9701': ('Equilibria', '<p class="eq">H₂(g) + I₂(g) ⇌ 2HI(g)</p><p>1.00 mol of H₂ and 1.00 mol of I₂ are sealed in a 1.00 dm³ container. At equilibrium, 0.22 mol of H₂ remains.</p><p>Calculate K<sub>c</sub> at this temperature.</p>',
   [(1, '0.78 mol of H₂ reacted, so HI = 1.56 mol'), (1, 'K<sub>c</sub> = 1.56² ÷ (0.22 × 0.22)'), (1, '50.3, with no units')], 'The 2 in 2HI is used twice: once to find the moles, and again as the power.'),
 'o-level-biology-5090': ('Osmosis', '<p>A strip of potato is left in concentrated sugar solution for 30 minutes. It becomes shorter and softer.</p><p>Explain why.</p>',
   [(1, 'The water potential is higher inside the cells than in the solution'), (1, 'Water leaves by osmosis, through partially permeable membranes'), (1, 'The cells lose turgor, so the strip shrinks and softens')], '"Water moves out" is worth little on its own. Name the process, the membrane and the gradient.'),
 'igcse-biology-0610': ('Human nutrition', '<p>Explain how the villi in the small intestine are adapted to absorb digested food.</p>',
   [(1, 'Many villi, with microvilli, give a large surface area'), (1, 'A wall one cell thick keeps the diffusion distance short'), (1, 'A good blood supply carries food away and keeps the concentration gradient steep')], 'Pair every feature with what it does. A list of features alone stops short of full marks.'),
 'a-level-biology-9700': ('Enzymes', '<p>As substrate concentration increases, the rate of an enzyme-controlled reaction rises and then levels off.</p><p>Explain why it levels off.</p>',
   [(1, 'At high concentrations all the active sites are occupied'), (1, 'Enzyme concentration is now the limiting factor'), (1, 'The rate has reached V<sub>max</sub>, so extra substrate forms no more enzyme–substrate complexes per second')], 'Avoid "the enzyme is used up". Enzymes are not used up in the reaction.'),
 'o-level-economics-2281': ('Price elasticity of demand', '<p>Explain why the demand for salt is likely to be price-inelastic.</p>',
   [(1, 'Salt has few close substitutes'), (1, 'So consumers cannot easily switch when its price rises'), (1, 'It takes a very small share of income'), (1, 'So a price rise changes the quantity demanded by a smaller percentage')], 'Two reasons, each followed by its effect, beats four reasons in a list.'),
 'a-level-economics-9708': ('Macroeconomic policy', '<p>Explain why a government may find it hard to reduce inflation and unemployment at the same time.</p>',
   [(1, 'Higher interest rates or taxes reduce aggregate demand and ease demand-pull inflation'), (1, 'Lower spending cuts output, so firms need fewer workers'), (1, 'This is the trade-off shown by the short-run Phillips curve'), (1, 'Supply-side policies may improve both, but usually take years')], 'The last point turns an explanation into the start of an evaluation.'),
 'igcse-business-0264': ('Break-even', '<p>Noor runs a small bakery.</p><table><tr><th>Fixed costs a month</th><td>$1,200</td></tr><tr><th>Price of one cake</th><td>$15</td></tr><tr><th>Variable cost of one cake</th><td>$9</td></tr></table><p>(a) Calculate her monthly break-even output.<br>(b) Explain one risk to Noor of raising her price.</p>',
   [(1, '(a) Contribution = $15 − $9 = $6'), (1, '(a) $1,200 ÷ $6 = 200 cakes'), (1, '(b) Customers may switch to a cheaper bakery'), (1, '(b) So sales could fall and total revenue may drop')], 'Use the name and the numbers in the case. An answer that fits any business loses the application marks.'),
 'o-level-pakistan-studies-2059': ('The Pakistan Movement', '<p>Explain why the All-India Muslim League was founded in 1906.</p>',
   [(1, 'Many Muslims felt that Congress mainly represented Hindu interests'), (1, 'Protests against the 1905 partition of Bengal made that concern stronger'), (1, 'The Simla Deputation of October 1906 showed the value of speaking together'), (1, 'A party could put Muslim views to the British')], 'Dates help only when they support a reason. Start from why, then add when.'),
 'igcse-pakistan-studies-0448': ('Agriculture', '<p>Explain why Punjab grows most of Pakistan’s wheat.</p>',
   [(1, 'Flat land with fertile alluvial soil'), (1, 'Water from a large canal network, as well as tube wells'), (1, 'A cool growing season, then warm, dry weather for the harvest'), (1, 'Roads, markets and machinery to move and process the crop')], 'Give physical and human reasons. Answers that list only climate and soil miss half the picture.'),
 'o-level-islamiyat-2058': ('The life of the Prophet (PBUH)', '<p>Explain why the Hijrah was chosen as the start of the Islamic calendar.</p>',
   [(1, 'It marks the migration of the Prophet (PBUH) from Makkah to Madinah in 622'), (1, 'In Madinah, Muslims could live and worship freely as one community'), (1, 'The calendar was set during the caliphate of Umar, who chose this turning point')], 'The question asks why, so the story of the journey alone will not reach full marks.'),
 'igcse-islamiyat-0493': ('The compilation of the Quran', '<p>Describe how the Quran was compiled during the caliphate of Abu Bakr.</p>',
   [(1, 'Many who had memorised the Quran were killed at the Battle of Yamama'), (1, 'Umar advised Abu Bakr to have it collected'), (1, 'Zayd ibn Thabit led the work, checking written pieces against memory'), (1, 'The copy stayed with Abu Bakr, then Umar, then Hafsa')], 'Keep this separate from the later work under Uthman. Mixing the two is a common way to lose marks.'),
 'o-level-english-language-1123': ('Reading', '<blockquote>By the time Sana reached the harbour, the last boat had shrunk to a smudge on the horizon. She folded her ticket twice, slid it into her pocket and sat down on her suitcase, as if the next boat were only minutes away.</blockquote><p>(a) What does “shrunk to a smudge” tell you about the boat?<br>(b) Give two details that show Sana stays calm.</p>',
   [(1, '(a) It is already far away and hard to make out'), (1, '(b) She folds the ticket carefully and puts it away'), (1, '(b) She sits down to wait, as if another boat is due')], 'Part (b) asks for details. Point to what Sana does, not to how you think she feels.'),
 'o-level-urdu-3247': ('Reading', '<blockquote lang="ur" dir="rtl">بارش رکی تو گلی کے بچے کاغذ کی کشتیاں لے کر نکل آئے۔ دادی جان کھڑکی سے انھیں دیکھ کر مسکرائیں، جیسے ان کا اپنا بچپن لوٹ آیا ہو۔</blockquote><p lang="ur" dir="rtl">دادی جان کیوں مسکرائیں؟ اپنے الفاظ میں لکھیے۔</p>',
   [(1, '<span lang="ur" dir="rtl">انھوں نے بچوں کو کشتیوں سے کھیلتے دیکھا</span>'), (1, '<span lang="ur" dir="rtl">انھیں اپنا بچپن یاد آ گیا</span>')], 'The question says “in your own words”, so copying the last line of the passage does not earn full marks.'),
 'igcse-urdu-0539': ('Reading a notice', '<blockquote lang="ur" dir="rtl">لائبریری جمعے کے دن بند رہے گی۔ ہفتے کو لائبریری دوپہر دو بجے سے شام چھ بجے تک کھلی رہے گی۔</blockquote><p lang="ur" dir="rtl">(الف) لائبریری کس دن بند رہے گی؟<br>(ب) ہفتے کو لائبریری کتنے گھنٹے کھلی رہے گی؟</p>',
   [(1, '<span lang="ur" dir="rtl">(الف) جمعے کے دن</span>'), (1, '<span lang="ur" dir="rtl">(ب) چار گھنٹے</span>')], 'Short answers are enough here. For (b), work out the hours instead of copying the two times.'),
 'a-level-urdu-9866': ('Poetry', '<blockquote lang="ur" dir="rtl">ہزاروں خواہشیں ایسی کہ ہر خواہش پہ دم نکلے<br>بہت نکلے مرے ارمان لیکن پھر بھی کم نکلے</blockquote><p lang="ur" dir="rtl">غالب اس شعر میں انسانی خواہشات کے بارے میں کیا کہتے ہیں؟</p>',
   [(1, '<span lang="ur" dir="rtl">انسان کی خواہشیں بے شمار ہیں</span>'), (1, '<span lang="ur" dir="rtl">ہر خواہش اتنی شدید ہے کہ اس پر جان نکلتی ہے</span>'), (1, '<span lang="ur" dir="rtl">بہت سے ارمان پورے ہونے پر بھی دل نہیں بھرتا</span>')], 'This verse shows the skill. The set texts for your exam year are in the Cambridge syllabus.'),
}

QUESTIONS.update(J.QUESTIONS)

CSS = """
main .kicker{display:none}main .btn{text-align:center;text-transform:none;letter-spacing:0;border-radius:8px;box-shadow:none;font-size:1rem}main .btn:hover{transform:none}
main section{padding:60px 0}main .head{gap:10px;margin-bottom:26px}main h2{font-size:clamp(1.5rem,2.7vw,2.05rem);font-weight:700}
main .quotes{gap:0 44px}main .quote{border:0;border-top:2px solid var(--plum-deep);border-radius:0;padding:18px 0 26px;gap:12px}main .quote .q,main .quote .av-i{display:none}
main .quote .result{background:none;padding:0;border-radius:0;font-size:1rem}main .quote blockquote{font-family:"Source Serif 4",Georgia,serif;font-size:1.13rem}
main .subj{gap:0 44px}main .subj a{border:0;border-bottom:1px solid var(--line);border-radius:0;background:none;padding:13px 0}main .subj a:hover{color:var(--plum);text-decoration:underline}
main details.kit{border:0;border-bottom:1px solid var(--line);border-radius:0;margin:0;background:none}main details.kit>summary{padding:16px 0}main .kit-b{padding:0 0 24px}
main .form-card{border-radius:8px;box-shadow:none}main .contact-list .badge{border:0;background:none;width:26px;height:26px}
.ac h1{font-size:clamp(2.1rem,4.4vw,3.2rem)}.ac-hero{padding:38px 0 56px}main .ac-hero{padding:38px 0 56px}
.ac-top{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);gap:56px;align-items:start}
.ac-copy{display:flex;flex-direction:column;gap:18px;padding-top:8px}.ac-copy .crumbs{margin:0}.ac-copy .btn-ghost{background:none;border-color:currentColor}
.ac-date{font-size:.94rem;color:var(--muted)}
/* the question paper */
.qp{background:#fff;color:var(--ink);border:1px solid #cfc4da;padding:28px 32px 26px;font-family:"Source Serif 4",Georgia,serif;font-size:1.12rem;line-height:1.58;position:relative}
.qp-h{display:flex;justify-content:space-between;gap:16px;align-items:baseline;border-bottom:2px solid var(--ink);padding-bottom:10px;margin-bottom:16px}
.qp-h h2{font:700 1.18rem/1.3 "Source Serif 4",Georgia,serif;color:var(--ink);letter-spacing:0}.qp-h span{white-space:nowrap;font-weight:600}
.qp-q{display:grid;gap:12px}.qp .eq{text-align:center;font-size:1.24rem}.qp blockquote{margin:0;padding:0 0 0 0;font-size:1.2rem}.qp pre{margin:0;font:500 .98rem/1.6 ui-monospace,Menlo,Consolas,monospace;overflow-x:auto;tab-size:4}
.qp table{border-collapse:collapse}.qp th,.qp td{border:1px solid var(--ink);padding:6px 14px;text-align:left;font-weight:400}
.qp .fig{display:block;width:min(100%,350px);height:auto;margin:2px auto}.fig path,.fig rect{fill:none;stroke:var(--ink);stroke-width:2}.fig rect{fill:#fff}.fig circle{fill:var(--plum)}.fig .hot{stroke:var(--orange-ink);stroke-width:3}.fig text{font:500 15px "Source Serif 4",Georgia,serif;fill:var(--ink)}
.qp [lang=ur]{font-family:"Noto Nastaliq Urdu","Jameel Noori Nastaleeq",serif;line-height:2.35;text-align:right}.qp blockquote[lang=ur]{font-size:1.25rem}.qp span[lang=ur]{display:block}
.qp textarea{display:block;width:100%;min-height:114px;margin-top:16px;padding:0 2px;border:0;border-radius:0;resize:vertical;font:400 1.08rem/38px "Source Serif 4",Georgia,serif;color:var(--plum);background:repeating-linear-gradient(transparent 0 36px,#9c90a8 36px 37px,transparent 37px 38px);background-attachment:local}
.qp textarea::placeholder{color:#75697f}.qp textarea:focus{outline:2px solid var(--orange);outline-offset:4px}
.qp-b{font:700 1rem/1 var(--body);margin-top:18px;min-height:46px;padding:0 20px;border:0;border-radius:8px;background:var(--orange);color:var(--plum-deep);cursor:pointer}.qp-b:hover{background:#ff9226}
.qp-m{margin-top:20px;border-top:2px solid var(--ink);padding-top:14px}.qp-m h3{font:700 1.08rem/1.3 "Source Serif 4",Georgia,serif;margin-bottom:6px;color:var(--ink)}
.qp-m label{display:grid;grid-template-columns:24px 1fr auto;gap:12px;align-items:start;padding:9px 0;border-bottom:1px solid var(--line);font-weight:400;font-size:1.05rem;cursor:pointer}.qp-m input{width:21px;height:21px;margin:3px 0 0;accent-color:var(--plum)}
.qp-s{margin-top:14px;font-weight:600}.qp-t{margin-top:8px}.qp-n{margin-top:14px;font:400 .88rem/1.45 var(--body);color:var(--muted)}
/* families */
.f-science .ac-hero{background:#f4f0f8;position:relative;overflow:hidden}.f-science .ac-hero::before{content:"";position:absolute;inset:0 0 0 calc(50% + 10px);background-image:linear-gradient(#d9cce6 1px,transparent 1px),linear-gradient(90deg,#d9cce6 1px,transparent 1px);background-size:26px 26px}.f-science .ac-top{position:relative}
.f-maths .qp{padding-left:64px}.f-maths .qp::before{content:"";position:absolute;left:42px;top:0;bottom:0;width:2px;background:var(--orange)}
.f-maths .ac-top{grid-template-columns:minmax(0,1.08fr) minmax(0,1fr)}.f-maths .ac-copy{order:2}
.f-commerce .ac-hero{background:var(--peach)}
.f-reading .ac-hero{overflow:hidden}.f-reading .ac-copy{background:var(--plum-deep);box-shadow:0 0 0 100vmax var(--plum-deep);clip-path:inset(-60px -100vmax -90px)}.f-reading .qp{z-index:1}.f-reading .ac-under{position:relative;z-index:1}.f-reading .ac-top{grid-template-columns:minmax(0,1fr)}.f-reading .ac-copy{display:grid;grid-template-columns:1.1fr 1fr;gap:14px 52px;color:#e2d8ec;align-content:start}.f-reading .ac-copy h1{color:#fff}.f-reading .ac-copy .crumbs{grid-column:1/-1}.f-reading .ac-copy .crumbs,.f-reading .ac-copy .crumbs a,.f-reading .ac-date{color:#cdbfdb}.f-reading .ac-copy .lede{color:#e2d8ec;font-size:1.04rem}
.f-reading .ac-top{gap:26px}.f-reading .qp{padding:34px 44px}.f-reading .qp-q{max-width:70ch}.f-reading .qp blockquote{font-size:1.36rem}.f-reading .qp .qp-q[data-rtl]{max-width:none}
.f-reading .ac-copy .cta-row,.f-reading .ac-date{display:none}.f-reading .ac-under{display:flex;flex-wrap:wrap;gap:16px 26px;align-items:center}
.ac-under{display:none}
/* body */
main .ac-body{padding:10px 0 20px}.ac-grid{display:grid;grid-template-columns:196px minmax(0,1fr);gap:64px}
.ac-nav{position:sticky;top:100px;align-self:start;padding-top:44px}.ac-nav b{display:block;margin-bottom:8px;color:var(--plum-deep)}.ac-nav ul{list-style:none;margin:0;padding:0}.ac-nav a{display:block;padding:8px 0;color:var(--muted);text-decoration:none;border-bottom:1px solid var(--line)}.ac-nav a:hover{color:var(--plum);text-decoration:underline}
.ac-grid section{padding:44px 0 16px}.ac-grid section .wrap{padding:0}.ac-grid .lede{font-size:1.06rem}
.ac-t{width:100%;border-collapse:collapse}.ac-t th{font-weight:600;text-align:left;border-bottom:2px solid var(--plum-deep);padding:9px 18px 9px 0;color:var(--plum-deep)}.ac-t td{border-bottom:1px solid var(--line);padding:13px 18px 13px 0;vertical-align:top}.ac-t td:first-child{font-weight:600;color:var(--plum-deep)}.ac-t td:nth-child(2),.ac-t td:nth-child(3){min-width:7.4em}
.ac-bar{display:flex;gap:3px;margin-bottom:22px}.ac-bar span{min-width:0;padding:11px 0 11px 10px;background:var(--plum);color:#fff;font-weight:700;line-height:1.2}.ac-bar span:nth-child(even){background:var(--plum-deep)}.ac-bar small{display:block;font-weight:500;font-size:.84rem}
.ac-topics{margin:0;padding:0;list-style:none;columns:2;column-gap:44px}.ac-topics li{break-inside:avoid;padding:10px 0;border-bottom:1px solid var(--line)}
.ac-dl{margin:0}.ac-dl div{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr);gap:4px 32px;padding:15px 0;border-top:1px solid var(--line)}.ac-dl dt{font:700 1.1rem/1.35 var(--display);color:var(--plum-deep)}.ac-dl dd{margin:0;color:var(--muted)}
.ac-steps{counter-reset:s;list-style:none;margin:0;padding:0}.ac-steps li{counter-increment:s;display:grid;grid-template-columns:52px minmax(0,1fr);padding:14px 0}.ac-steps li::before{content:counter(s);font:700 2rem/1 var(--display);color:var(--orange-ink)}.ac-steps b{display:block;font:700 1.12rem/1.3 var(--display);color:var(--plum-deep)}.ac-steps span{color:var(--muted)}
@media(max-width:960px){.ac-top,.f-maths .ac-top{grid-template-columns:minmax(0,1fr);gap:30px}.f-maths .ac-copy{order:0}.ac-grid{grid-template-columns:minmax(0,1fr);gap:0}.ac-nav{display:none}.f-science .ac-hero::before{display:none}
.f-reading .ac-copy{grid-template-columns:minmax(0,1fr)}}
@media(max-width:640px){main section{padding:44px 0}main .ac-hero{padding:22px 0 40px}.ac-copy .btn{flex:1 1 100%}.qp,.f-reading .qp{padding:20px 18px}.f-maths .qp{padding-left:40px}.f-maths .qp::before{left:24px}.f-reading .qp blockquote{font-size:1.2rem}
.ac-topics{columns:1}.ac-dl div{grid-template-columns:minmax(0,1fr)}.ac-bar span{padding:9px 0 9px 5px;font-size:.84rem}.ac-bar small{font-size:.72rem}
.ac-t thead{display:none}.ac-t,.ac-t tbody,.ac-t tr,.ac-t td{display:block}.ac-t td{border:0;padding:2px 0}.ac-t tr{border-bottom:1px solid var(--line);padding:12px 0}.ac-t td[data-label]::before{content:attr(data-label) ": ";font-weight:600}}
"""

DEPTH = """
@view-transition{navigation:auto}@media(prefers-reduced-motion:reduce){@view-transition{navigation:none}}
:root{interpolate-size:allow-keywords}
main details::details-content{height:0;overflow:clip;transition:height .32s ease,content-visibility .32s allow-discrete}main details[open]::details-content{height:auto}
main .btn{transition:background .2s,box-shadow .2s,transform .12s}main .btn-primary{box-shadow:0 10px 22px -10px rgba(190,84,0,.75)}main .btn:active{transform:translateY(2px);box-shadow:none}
.ac-hero .qp{box-shadow:9px 9px 0 -1px #fdfbff,9px 9px 0 0 #cfc4da,18px 18px 0 -1px #faf6fd,18px 18px 0 0 #cfc4da,0 46px 70px -30px rgba(42,17,64,.45);transform-origin:20% 0;animation:qp .9s cubic-bezier(.18,.85,.25,1) both}
@keyframes qp{from{transform:translateY(34px) rotate(-1.7deg);box-shadow:0 0 0 -1px #fff,0 0 0 0 #cfc4da,0 0 0 -1px #fff,0 0 0 0 #cfc4da,0 10px 20px -14px rgba(42,17,64,.3)}}
.qp-m:not([hidden]){animation:mk .5s cubic-bezier(.2,.8,.2,1) both}@keyframes mk{from{opacity:0;transform:translateY(-14px)}}
.qp-m label{transition:background .25s,padding .25s}.qp-m label:has(:checked){background:#f3ecf9;padding-left:10px}
.ac-grid{padding-bottom:20px}main .ac-body{background:#fff;position:relative;z-index:1}.sc+script+.ac-body,.ac-body{padding-top:24px}
.ac-bar span{transform-origin:left;transition:transform .9s cubic-bezier(.2,.8,.2,1)}.js .ac-bar:not(.in) span{transform:scaleX(0)}.ac-bar span:nth-child(2){transition-delay:.12s}.ac-bar span:nth-child(3){transition-delay:.24s}.ac-bar span:nth-child(4){transition-delay:.36s}
.ac-ao{margin-top:30px}.ac-ao h3{font:700 1.15rem/1.3 var(--display);color:var(--plum-deep);margin-bottom:12px}.ac-ao ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}.ac-ao li{display:grid;grid-template-columns:minmax(0,12.5em) minmax(0,1fr) 3.4em;gap:16px;align-items:center}.ac-ao i{display:block;height:14px;border-radius:0 7px 7px 0;background:#ece4f4;overflow:hidden}.ac-ao i::before{content:"";display:block;height:100%;width:var(--w);background:var(--orange);border-radius:0 7px 7px 0;transform-origin:left;transition:transform 1s cubic-bezier(.2,.8,.2,1)}.js .ac-ao:not(.in) i::before{transform:scaleX(0)}.ac-ao b{font-variant-numeric:tabular-nums;text-align:right;color:var(--plum-deep)}
.ac-topics.nt li{padding:15px 0}.ac-topics.nt b{display:block;font:700 1.06rem/1.35 var(--display);color:var(--plum-deep)}.ac-topics.nt span{color:var(--muted)}
.ac-t td:first-child{min-width:4.6em}.ac-steps{position:relative}.ac-steps li{position:relative;padding:0 0 30px;grid-template-columns:66px minmax(0,1fr)}.ac-steps li:last-child{padding-bottom:6px}
.ac-steps li::before{width:46px;height:46px;border-radius:50%;background:#fff;border:3px solid var(--orange);display:grid;place-items:center;font-size:1.25rem;color:var(--plum-deep);position:relative;z-index:1;transition:background .4s,color .4s}
.ac-steps li:not(:last-child)::after{content:"";position:absolute;left:21px;top:46px;bottom:0;width:4px;background:var(--orange);transform-origin:top;transition:transform .7s ease}.js .ac-steps li:not(.in)::after{transform:scaleY(0)}.ac-steps li.in::before{background:var(--orange)}
.ac-steps li>div{padding-top:8px}
.ac-nav a{position:relative;transition:color .2s,padding .2s}.ac-nav a::before{content:"";position:absolute;left:0;top:50%;width:0;height:3px;background:var(--orange);transition:width .25s}.ac-nav a.on{color:var(--plum-deep);font-weight:700;padding-left:26px}.ac-nav a.on::before{width:16px}
.ac-dl div{transition:border-color .3s}.ac-dl div:hover{border-top-color:var(--orange)}
.f-science #lose,.f-maths #exam,.f-commerce #lose,.f-reading #classes{background:var(--gr,#f6f1fa);margin:28px -34px;padding:42px 34px 36px;border-radius:14px}.f-commerce #lose,.f-reading #classes{--gr:#fff4e8}
@media(max-width:960px){.f-science #lose,.f-maths #exam,.f-commerce #lose,.f-reading #classes{margin:20px calc(50% - 50vw);padding:36px calc(50vw - 50%);border-radius:0}}
@media(max-width:640px){.qp th,.qp td{padding:6px 7px;font-size:.92rem}.ac-hero .qp{box-shadow:5px 5px 0 -1px #fdfbff,5px 5px 0 0 #cfc4da,10px 10px 0 -1px #faf6fd,10px 10px 0 0 #cfc4da,0 30px 44px -24px rgba(42,17,64,.4)}.ac-ao li{grid-template-columns:minmax(0,1fr) 3em;gap:6px 12px}.ac-ao i{grid-column:1/-1;order:3}}
@media(prefers-reduced-motion:reduce){.ac *,.ac *::before,.ac *::after{animation:none!important;transition:none!important}.js .ac-bar span,.js .ac-ao i::before,.js .ac-steps li::after{transform:none!important}}
"""

MOVE = """<script>
(function(){var d=document,r=d.documentElement,q=function(s){return [].slice.call(d.querySelectorAll(s))};if(!('IntersectionObserver' in window))return;r.classList.add('js');
var o=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');o.unobserve(x.target)}})},{rootMargin:'0px 0px -22% 0px'});q('.ac-bar,.ac-ao,.ac-steps li').forEach(function(x){o.observe(x)});
var L=q('.ac-nav a'),n=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting)L.forEach(function(a){a.classList.toggle('on',a.hash=='#'+x.target.id)})})},{rootMargin:'-30% 0px -60% 0px'});L.forEach(function(a){var t=d.getElementById(a.hash.slice(1));if(t)n.observe(t)});
var p=d.querySelector('.ac-hero .qp');if(p&&matchMedia('(hover:hover) and (pointer:fine) and (prefers-reduced-motion:no-preference)').matches){var h=d.querySelector('.ac-hero');p.addEventListener('animationend',function(e){if(e.target!==p)return;p.style.animation='none';p.style.transition='transform .35s ease-out';
h.addEventListener('pointermove',function(e){if(p.contains(d.activeElement)){p.style.transform='';return}var b=p.getBoundingClientRect(),x=(e.clientX-b.left)/b.width-.5,y=(e.clientY-b.top)/b.height-.5;p.style.transform='perspective(1400px) rotateY('+Math.max(-1,Math.min(1,x))*3+'deg) rotateX('+Math.max(-1,Math.min(1,-y))*2+'deg)'});h.addEventListener('pointerleave',function(){p.style.transform=''})})}})();
</script>"""

JS = """<script>
(function(){var q=document.getElementById('try'),b=q.querySelector('.qp-b'),m=q.querySelector('.qp-m'),c=m.querySelectorAll('input'),s=m.querySelector('.qp-s'),t=0;
c.forEach(function(x){t+=+x.value});function f(){var n=0;c.forEach(function(x){if(x.checked)n+=+x.value});s.textContent='Your mark: '+n+' out of '+t}
c.forEach(function(x){x.checked=false;x.addEventListener('change',f)});b.addEventListener('click',function(){m.hidden=false;b.hidden=true;f();m.querySelector('h3').focus()})})();
</script>"""


def fonts(slug):
    u = '&family=Noto+Nastaliq+Urdu:wght@400' if 'urdu' in slug else ''
    return f'<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600;8..60,700{u}&display=swap" rel="stylesheet">'


def style(slug):
    return fonts(slug) + f'<style>{CSS}{DEPTH}{SCENE_CSS if slug in SCENES else ""}{KW.CSS if slug in KW.P else ""}</style>'


def plain(h):
    """Drop the full stops after headings."""
    return re.sub(r'(<h2[^>]*>[^<]*?)\.(</h2>)', r'\1\2', h)


def bar(papers):
    pc = [(p, float(m.group(1))) for p, t, k, w in papers for m in [re.search(r'(\d+(?:\.\d+)?)%', k)] if m]
    if len(papers) - len(pc) > 1 or not 98.5 <= sum(x for _, x in pc) <= 101:
        return ''
    lab = lambda p: re.match(r'(Paper|Component) \d', p).group(0).replace('Component', 'Paper')
    return '<div class="ac-bar" aria-hidden="true">' + ''.join(f'<span style="flex:{x:g} 1 0">{x:g}%<small>{lab(p)}</small></span>' for p, x in pc) + '</div>'


def topic_list(slug, topics):
    n = J.NOTES.get(slug)
    if slug in KW.P: n = dict(zip(topics, KW.P[slug]['notes'])); assert len(n) == len(KW.P[slug]['notes']), slug
    if not n:
        return '<ul class="ac-topics">' + ''.join(f'<li>{t}</li>' for t in topics) + '</ul>'
    return '<ul class="ac-topics nt">' + ''.join(f'<li><b>{t}</b><span>{n[t]}</span></li>' for t in topics) + '</ul>'


def ao(slug):
    """What the marks reward: assessment objective weights from the syllabus."""
    a = J.AO.get(slug) or KW.P.get(slug, {}).get('ao')
    if not a:
        return ''
    ab = 'about ' if slug.startswith('edexcel') else ''
    return '<div class="ac-ao"><h3>What the marks reward' + (', roughly' if ab else '') + '</h3><ul>' + ''.join(f'<li><span>{t}</span><i style="--w:{w}%"></i><b>{w}%</b></li>' for t, w in a) + '</ul></div>'


def academic(c):
    slug, d, plan = c['slug'], c['detail'], c['plan']
    fam = FAMILY[slug]
    topic, stem, points, tip = QUESTIONS[slug]
    tot = sum(n for n, _ in points)
    ms = ''.join(f'<label><input type="checkbox" value="{n}"><span>{t}</span><b>{n}</b></label>' for n, t in points)
    sheet = f'''<div class="qp" id="try"><div class="qp-h"><h2>Try one: {topic}</h2><span>{tot} marks</span></div>
<div class="qp-q"{' data-rtl' if 'urdu' in slug else ''}>{stem}</div>
<textarea aria-label="Your answer"{' dir="rtl" lang="ur"' if 'urdu' in slug else ''} placeholder="{'یہاں جواب لکھیے' if 'urdu' in slug else 'Write your answer here, or on paper'}"></textarea>
<button type="button" class="qp-b">Mark my answer</button>
<div class="qp-m" hidden><h3 tabindex="-1">Mark scheme: tick each point you made</h3>{ms}<p class="qp-s" aria-live="polite"></p><p class="qp-t">{tip}</p></div>
<p class="qp-n">An original Valeem question, not from a past paper. Your answer stays on this page and is not sent to us.</p></div>{JS}'''
    hero = f'''<section class="ac-hero"><div class="wrap ac-top"><div class="ac-copy">{c['crumbs']}<h1>{c['h1']}</h1><p class="lede">{c['answer']}</p><div class="cta-row">{c['ctas']}</div><p class="ac-date">Syllabus {c['code']}, page updated {c['updated']}</p></div>
{sheet}<div class="ac-under">{c['ctas'].replace('data-wa="hero"', 'data-wa="hero2"')}<span class="ac-date" style="display:inline;color:var(--muted)">Syllabus {c['code']}, page updated {c['updated']}</span></div></div></section>'''
    rows = ''.join(f'<tr><td>{p}</td><td data-label="Time">{t}</td><td data-label="Marks">{m}</td><td>{w}</td></tr>' for p, t, m, w in d['papers'])
    dl = lambda items: '<dl class="ac-dl">' + ''.join(f'<div><dt>{a}</dt><dd>{b_}</dd></div>' for a, b_ in items) + '</dl>'
    S = {
     'exam': f'''<section id="exam"><div class="head"><h2>How {c['full']} {c['code']} is assessed</h2></div>{bar(d['papers'])}<table class="ac-t"><thead><tr><th>Paper</th><th>Time</th><th>Marks</th><th>What it tests</th></tr></thead><tbody>{rows}</tbody></table><p class="note">{d['note']} Always check the syllabus for your child's exam year.</p>{ao(slug)}</section>''',
     'syllabus': f'''<section id="syllabus"><div class="head"><h2>What the {c['name']} syllabus covers</h2></div>{topic_list(slug, c['topics'])}<p class="note">{c['boards']}</p></section>''',
     'lose': f'''<section id="lose"><div class="head"><h2>Where students most often lose marks</h2></div>{dl(d['loses'])}</section>''',
     'classes': f'''<section id="classes"><div class="head"><h2>{plan['h2'].rstrip('.')}</h2><p class="lede">{plan['intro']}</p></div><ol class="ac-steps">{''.join(f'<li><div><b>{t}</b><span>{x}</span></div></li>' for t, x in plan['steps'])}</ol></section>''',
     'extra': (f'''<section id="about-subject"><div class="head"><h2>{d['extra'][1].rstrip('.')}</h2><p class="lede">{d['extra'][2]}</p></div>{dl(d['extra'][3])}</section>''' if 'extra' in d else ''),
     'kit': plain(c['kit']),
    }
    names = {'exam': ('exam', 'The exam'), 'syllabus': ('syllabus', 'Syllabus'), 'lose': ('lose', 'Lost marks'), 'classes': ('classes', 'How we teach it'), 'kit': ('study-kit', 'Free study kit'),
             'extra': ('about-subject', (d['extra'][0] if 'extra' in d else ''))}
    order = {'science': 'exam extra kit syllabus lose classes', 'maths': 'classes exam kit syllabus lose extra', 'commerce': 'extra exam lose classes syllabus kit', 'reading': 'lose classes exam syllabus extra kit'}[fam].split()
    if slug in KW.P:  # keyword pages: notes, grade checker and dates right after the exam table
        S.update(KW.sections(slug, c['full'], c['code']))
        names.update(grades=('grades', 'Grade checker'), dates=('dates', 'June 2027 dates'), guide=('guide', 'Topic notes'))
        order = ['exam', 'grades', 'syllabus', 'guide', 'kit', 'dates'] + [o for o in order if o not in ('exam', 'syllabus', 'kit')]
    order = [o for o in order if S[o]]
    nav = ''.join(f'<li><a href="#{names[o][0]}">{names[o][1]}</a></li>' for o in order) + '<li><a href="#faqs">Questions</a></li><li><a href="#demo" data-cta="contents">Free demo</a></li>'
    return f'''{style(slug)}<div class="ac f-{fam}">{hero}
{scene(slug)}
<div class="ac-body"><div class="wrap ac-grid"><nav class="ac-nav" aria-label="On this page"><b>On this page</b><ul>{nav}</ul></nav><div>{''.join(S[o] for o in order)}</div></div></div></div>{MOVE}'''
