"""Merges the 17 pages of 1 January 2027 into the shapes the builders use. Data: subjects_jan27_a.py and subjects_jan27_b.py."""
from subjects_jan27_a import PAGES as _A
from subjects_jan27_b import PAGES as _B

PAGES = {**_A, **_B}
SUBJECTS = [(s, p['level'], p['name'], p['code'], p['focus'], [t for t, _ in p['topics']], p['hard']) for s, p in PAGES.items()]
NOTES = {s: dict(p['topics']) for s, p in PAGES.items()}
AO = {s: p['ao'] for s, p in PAGES.items() if p['ao']}
DETAIL = {s: {k: p[k] for k in ('extra', 'papers', 'note', 'loses', 'faq')} for s, p in PAGES.items()}
ANSWER = {s: p['answer'] for s, p in PAGES.items()}
UPDATED_FOR = {s: '1 January 2027' for s in PAGES}
PLAN = {s: dict(zip(('h2', 'intro', 'steps', 'faq', 'quotes', 'related', 'guides'), p['plan'])) for s, p in PAGES.items()}
QUESTIONS = {s: p['q'] for s, p in PAGES.items()}
FAMILY = {s: p['family'] for s, p in PAGES.items()}


def seo(s):
    """(short name + code, full name) for seo_meta: plain search words first, code second."""
    p = PAGES[s]
    lv = {'Edexcel IGCSE': 'Edexcel IGCSE'}.get(p['level'], p['level'])
    nm = {'English First Language': 'English', 'English as a Second Language': 'ESL', 'Further Mathematics': 'Further Maths'}.get(p['name'], p['name'])
    return f"{lv} {nm} {p['code']}", f"{lv} {p['name']} {p['code']}"
