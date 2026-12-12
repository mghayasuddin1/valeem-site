"""Make root-files/home-index.html (the live homepage) from new-home/index.html.
Run after build_site.py:  python3 tools/build_home_index.py ."""
import sys, re
R = sys.argv[1]
s = open(R + '/new-home/index.html').read()
s = re.sub(r'<meta name="robots" content="noindex, follow"><!--.*?-->\n', '', s)
for a in ('src="images/', 'srcset="images/', 'href="images/'):
    s = s.replace(a, a.replace('images/', '/new-home/images/'))
for a, b in (('2', 'about'), ('3', 'terms'), ('4', 'privacy')):
    s = s.replace(f'/mod/page/view.php?id={a}"', f'/{b}/"')
s = s.replace('<head>\n', '<head>\n', 1)
open(R + '/root-files/home-index.html', 'w').write(s)
print('built root-files/home-index.html')
