import sys,re,html,os,glob
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(); s.o=[]; s.skip=0
    def handle_starttag(s,t,a):
        if t in('script','style'): s.skip+=1
        if t in('p','div','br','li','h1','h2','h3','h4','tr','table'): s.o.append('\n')
        if t=='li': s.o.append('• ')
        if t in('td','th'): s.o.append(' | ')
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
    def handle_data(s,d):
        if not s.skip: s.o.append(d)
def conv(f):
    raw=open(f,encoding='utf-8',errors='replace').read()
    try:
        import json; J=json.loads(raw); J=J if isinstance(J,list) else [J]
        raw='\n'.join(x.get('contenido','') for x in J)
    except Exception: pass
    p=P(); p.feed(raw)
    t=''.join(p.o); t=re.sub(r'[ \t\xa0]+',' ',t); t=re.sub(r'\n\s*\n+','\n',t)
    return t.strip()
for f in glob.glob(sys.argv[1]+'/*/*.html'):
    open(f[:-5]+'.txt','w').write(conv(f))
