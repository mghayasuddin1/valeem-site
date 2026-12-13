"""Exam detail for the five most-searched subject pages (13 Dec 2026).

Paper structures checked against Cambridge syllabuses: 4024 (2025-2027, non-calculator and calculator papers),
5054 / 5070 / 5090 (2026-2028: MCQ, Theory, Practical Test or Alternative to Practical),
2281 (2027-2029: Paper 1 1 h 40 marks, Paper 2 2 h 80 marks; 2026: 45 min 30 marks, 2 h 15 min 90 marks).
'Where marks go' points are general teaching experience, not statistics.
"""

DETAIL = {
 'o-level-mathematics-4024': dict(
    papers=[('Paper 1: Non-calculator', '2 hours', '100 marks, 50%', 'Structured and unstructured questions on any topic. No calculator, so arithmetic, fractions and surds must be fluent.'),
            ('Paper 2: Calculator', '2 hours', '100 marks, 50%', 'Structured and unstructured questions on any topic, with a scientific calculator.')],
    note='Both papers include a list of formulas at the front. This applies to exams in 2025, 2026 and 2027.',
    loses=[('Method marks thrown away', 'Writing only the final answer. Examiners award marks for each correct step, so a wrong answer with clear working still scores.'),
           ('Non-calculator arithmetic', 'Slips with fractions, negative numbers and surds cost easy marks on Paper 1. We drill these until they are automatic.'),
           ('Accuracy and units', 'Rounding too early, or not to 3 significant figures, and missing units on mensuration answers.'),
           ('Reading the command word', '"Show that" needs every step written; "Give your answer in standard form" means exactly that.')],
    faq=[('Is O Level Maths 4024 Paper 1 non-calculator?', 'Yes. Paper 1 is a two-hour non-calculator paper worth 100 marks (50%). Paper 2 is a two-hour calculator paper, also worth 100 marks. This is the structure for exams in 2025, 2026 and 2027.'),
         ('How do you prepare students for the non-calculator paper?', 'Short daily practice on number skills, then timed Paper 1 questions. Most students gain marks quickly once arithmetic with fractions, surds and negative numbers stops slowing them down.')]),
 'o-level-physics-5054': dict(
    papers=[('Paper 1: Multiple Choice', '1 hour', '40 marks, 30%', '40 four-option questions across the syllabus.'),
            ('Paper 2: Theory', '1 hour 45 minutes', '80 marks, 50%', 'Short-answer and structured questions, including calculations and explanations.'),
            ('Paper 3: Practical Test, or Paper 4: Alternative to Practical', '1 hour 30 minutes, or 1 hour', '20%', 'Experimental skills, including planning an experiment. Private candidates usually take Paper 4.')],
    note='This applies to exams in 2026, 2027 and 2028.',
    loses=[('Equations without units', 'Correct working with the unit missing or wrong, especially for energy, power and pressure.'),
           ('Explanations that skip a step', 'Answers on waves, electricity and thermal physics that state the result without the physics that causes it.'),
           ('Graph and practical skills', 'Scales, best-fit lines, gradients and planning questions on Paper 3 or 4, which many students never practise.'),
           ('Rearranging formulas', 'Errors when the unknown is not the subject, and in converting units such as g to kg or cm to m.')],
    faq=[('Can a private candidate take O Level Physics without a lab?', 'Yes. Private candidates usually take Paper 4, the Alternative to Practical, a one-hour written paper on experimental skills. We practise it with past papers, since it is worth 20% of the grade.'),
         ('Which O Level Physics paper matters most?', 'Paper 2 Theory: 80 marks and half the grade. But Paper 1 (30%) and the practical paper (20%) are where well-prepared students pick up marks others lose.')]),
 'o-level-chemistry-5070': dict(
    papers=[('Paper 1: Multiple Choice', '1 hour', '40 marks, 30%', '40 four-option questions across the syllabus.'),
            ('Paper 2: Theory', '1 hour 45 minutes', '80 marks, 50%', 'Short-answer and structured questions, including calculations and equations.'),
            ('Paper 3: Practical Test, or Paper 4: Alternative to Practical', '1 hour 30 minutes, or 1 hour', '20%', 'Experimental skills, tests for ions and gases, and planning. Private candidates usually take Paper 4.')],
    note='This applies to exams in 2026, 2027 and 2028.',
    loses=[('Mole calculations', 'Moles, concentration and gas volumes, where one slip early on loses every mark that follows.'),
           ('Balancing and state symbols', 'Equations and ionic equations that are almost right; examiners mark them strictly.'),
           ('Qualitative analysis', 'Confusing the tests and results for cations, anions and gases in the practical papers.'),
           ('Organic chemistry', 'Naming, structures and reaction conditions, which need regular recall practice.')],
    faq=[('Which O Level Chemistry topics carry the most risk?', 'Mole calculations and organic chemistry. Both appear every year, and both reward regular practice more than last-minute revision.'),
         ('Can a private candidate take O Level Chemistry without a lab?', 'Yes. Private candidates usually take Paper 4, the Alternative to Practical, a one-hour written paper on experimental skills and chemical tests, worth 20% of the grade.')]),
 'o-level-biology-5090': dict(
    papers=[('Paper 1: Multiple Choice', '1 hour', '40 marks, 30%', '40 four-option questions across the syllabus.'),
            ('Paper 2: Theory', '1 hour 45 minutes', '80 marks, 50%', 'Short-answer and structured questions, including data and diagrams.'),
            ('Paper 3: Practical Test, or Paper 4: Alternative to Practical', '1 hour 30 minutes, or 1 hour', '20%', 'Experimental skills, drawing, food tests and planning. Private candidates usually take Paper 4.')],
    note='This applies to exams in 2026, 2027 and 2028.',
    loses=[('Exact terminology', 'Words that are nearly right, such as "energy is made" instead of "energy is released", lose marks.'),
           ('Data questions', 'Describing a graph without quoting figures, or explaining a trend without using biology.'),
           ('Biological drawings', 'Shading, broken lines and missing magnification in practical questions.'),
           ('Long-answer structure', 'Questions on transport, genetics and nutrition that need several linked points in order.')],
    faq=[('Is O Level Biology mostly memorisation?', 'Partly. The key terms must be exact, but most Paper 2 marks go to applying knowledge to data, graphs and unfamiliar examples. We practise both.'),
         ('Can a private candidate take O Level Biology without a lab?', 'Yes. Private candidates usually take Paper 4, the Alternative to Practical, a one-hour written paper on experimental skills and drawings, worth 20% of the grade.')]),
 'o-level-economics-2281': dict(
    papers=[('Paper 1: Multiple Choice', '1 hour', '40 marks, about 30%', 'Questions across the syllabus, including calculations.'),
            ('Paper 2: Structured Questions', '2 hours', '80 marks, about 70%', 'A source-based question and structured questions that test analysis and evaluation.')],
    note='This is the structure from 2027. In 2026, Paper 1 is 45 minutes (30 marks) and Paper 2 is 2 hours 15 minutes (90 marks).',
    loses=[('Analysis that stops short', 'Stating a point without the chain of reasoning: what happens, why, and what it leads to.'),
           ('Evaluation', 'Higher-mark questions need a judgement, with "it depends on..." reasons. Many answers only argue one side.'),
           ('Diagrams', 'Demand and supply diagrams with unlabelled axes or curves, or not referred to in the answer.'),
           ('Using the source', 'Answers to the source-based question that ignore the data given.')],
    faq=[('Has O Level Economics 2281 changed for 2027?', 'Yes. From 2027 Paper 1 is one hour with 40 marks, and Paper 2 is two hours with 80 marks. In 2026 Paper 1 is 45 minutes (30 marks) and Paper 2 is 2 hours 15 minutes (90 marks).'),
         ('How do you teach evaluation in Economics?', 'With past-paper questions marked against the mark scheme: every answer ends with a judgement and the conditions it depends on. It is the skill that separates a B from an A*.')]),
}
