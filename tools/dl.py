import json,os,sys,urllib.request,time,html,re
sys.path.insert(0,os.path.dirname(__file__))
from products import P
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
B="https://cima.aemps.es/cima/rest/"
def get(u):
    for i in range(4):
        try:
            with urllib.request.urlopen(u,timeout=60) as r: return r.status,r.read().decode('utf-8','replace')
        except urllib.error.HTTPError as e: return e.code,''
        except Exception as e: err=str(e); time.sleep(2*(i+1))
    return 0,err
log={}
START=sys.argv[2] if len(sys.argv)>2 else None
for pid,name,g,nr in P:
    if START and pid!=START and not log.get('_go'): continue
    log['_go']=1
    d=os.path.join(OUT,pid); os.makedirs(d,exist_ok=True); L=log[pid]={}
    s,t=get(B+"medicamento?nregistro="+nr); L['med']=s
    if s==200: open(d+"/med.json","w").write(t)
    for tipo,tag in ((1,'ft'),(2,'p')):
        s,t=get(B+f"docSegmentado/secciones/{tipo}?nregistro={nr}"); L[tag+'_secc']=s
        J=json.loads(t) if s==200 and t.strip() else None
        if not isinstance(J,list):
            med=json.load(open(d+"/med.json"))
            u=[x.get('urlHtml') for x in med.get('docs',[]) if x['tipo']==tipo]
            if u and u[0]:
                s3,t3=get(u[0]); L[tag+'_full']=s3
                if s3==200: open(d+f"/{tag}_full.html","w").write(t3)
            else: L[tag+'_full']='sin url'
            continue
        open(d+f"/{tag}_secciones.json","w").write(t)
        for sec in J:
            sid=sec['seccion']
            if tag=='ft' and sid not in ('2','4.1','4.3','4.4','4.6','4.8','6.1'): continue
            s2,t2=get(B+f"docSegmentado/contenido/{tipo}?nregistro={nr}&seccion={sid}")
            L[f"{tag}_{sid}"]=s2
            if s2==200: open(d+f"/{tag}_{sid}.html","w").write(t2)
    print(pid,L,flush=True)
json.dump(log,open(OUT+"/log.json","w"),indent=1)
