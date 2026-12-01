"""Builds store/index.html from template.html, inlining the exact pita logo. Run: python3 build.py"""
import re, os
H=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(H,'../brand/logo/pita-logo-vino.svg')).read()
vb=re.search(r'viewBox="([^"]+)"',src).group(1)
wm,dot=re.findall(r'<path[^>]*d="([^"]+)"',src)[:2]
logo=f'<svg viewBox="{vb}" role="img" aria-label="pita"><path d="{wm}" fill="currentColor" fill-rule="evenodd"/><path d="{dot}" fill="var(--orange)"/></svg>'
t=open(os.path.join(H,'template.html')).read().replace('{{LOGO}}',logo)
open(os.path.join(H,'index.html'),'w').write(t); print('ok',len(t))
