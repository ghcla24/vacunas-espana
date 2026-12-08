import json,os,re,sys
sys.path.insert(0,os.path.dirname(__file__)); from products import P
D=sys.argv[1]; ENF=json.load(open(sys.argv[2])); OUT=sys.argv[3]
FECHA="8 de diciembre de 2026"
GRUPO={
 'hexavalente':('Hexavalente (6 en 1)',['difteria','tetanos','tosferina','poliomielitis','haemophilusB','hepatitisB']),
 'neumococo':('Neumococo (VNC)',['enfNeumococicaInvasiva']),
 'menb':('Meningococo B',['enfMeningococicaInvasiva']),
 'menc':('Meningococo C',['enfMeningococicaInvasiva']),
 'menacwy':('Meningococo ACWY',['enfMeningococicaInvasiva']),
 'rotavirus':('Rotavirus',['rotavirus']),
 'tv':('Triple vírica',['sarampion','rubeola','parotiditis']),
 'varicela':('Varicela',['varicela']),
 'dtpavpi':('DTPa/VPI (4 en 1)',['difteria','tetanos','tosferina','poliomielitis']),
 'dtpa':('dTpa (tosferina, tétanos, difteria)',['difteria','tetanos','tosferina']),
 'td':('Td (tétanos y difteria)',['tetanos','difteria']),
 'vph':('Virus del papiloma humano (VPH)',['vph']),
 'zoster':('Herpes zóster',['zoster']),
 'gripe':('Gripe',['gripe']),
 'covid':('COVID-19',['covid-19']),
 'vrsmab':('VRS – anticuerpo monoclonal',['vrs']),
 'vrsvac':('VRS – vacuna',['vrs']),
 'hb':('Hepatitis B',['hepatitisB']),
}
OVERRIDE_ENF={'proquad':['sarampion','rubeola','parotiditis','varicela']}
def rd(p,f):
    fp=os.path.join(D,p,f)
    return open(fp).read() if os.path.exists(fp) else None
def lines(t):
    if t is None: return None
    L=[x.strip() for x in t.split('\n')]
    L=[x for x in L if x and x!='|' and not re.fullmatch(r'[|\s]+',x)]
    L=[re.sub(r'^\|\s*','',x) for x in L]
    return L
def split_p2(L,name):
    if not L: return None,None,None
    ia=next((i for i,x in enumerate(L) if re.match(r'^Advertencias y precauciones',x,re.I)),None)
    io=next((i for i,x in enumerate(L) if ia is not None and i>ia and re.match(r'^(Otros medicamentos|Uso de .* con otros|.*con otros medicamentos|Otras vacunas|Niños|Embarazo)',x,re.I)),None)
    if ia is None: return L,None,None
    return L[:ia], L[ia+1:io] if io else L[ia+1:], L[io:] if io else []
URG=re.compile(r'inmediata|urgen|de inmediato|acuda|busque atención|atención médica|consulte (a|con) (un|su) médico|póngase en contacto|llame',re.I)
FUN_PA='Es el antígeno. El Ministerio de Sanidad lo define así: «una forma muerta o debilitada de un patógeno (por ejemplo, un virus o una bacteria), una parte de este o las instrucciones para que nuestras células produzcan ese antígeno (la mayoría mediante ARNm), que prepara a nuestro organismo para reconocer y combatir una determinada enfermedad en el futuro».'
FUN_PA_MAB='Es un anticuerpo monoclonal: ver «Qué es» (texto del prospecto) más arriba.'
def nofoot(x): return re.sub(r'^[\d\*•]+\s?(?=[A-Za-zÁÉÍÓÚáéíóú¿(])','',x.strip())
AS_EXTRA={
 'shingrix':[('Componente del adyuvante AS01B: extracto de la planta Quillaja saponaria Molina, fracción 21 (QS-21)','50 microgramos'),('Componente del adyuvante AS01B: 3-O-desacil-4’-monofosforil lípido A (MPL) de Salmonella minnesota','50 microgramos')],
 'arexvy':[('Componente del adyuvante AS01E: extracto de la planta Quillaja saponaria Molina, fracción 21 (QS-21)','25 microgramos'),('Componente del adyuvante AS01E: 3-O-desacil-4’-monofosforil lípido A (MPL) de Salmonella minnesota','25 microgramos')],
 'cervarix':[('Componente del adyuvante AS04: 3-O-desacil-4’-monofosforil lípido A (MPL)','50 microgramos')],
}
def ingredientes(p,ft2,ft61,p6,med):
    rows=[]
    for a in med.get('principiosActivos',[]):
        q=(a.get('cantidad') or '')+' '+(a.get('unidad') or '')
        if not re.search(r'^(µg|mg|UI|microgramos|miligramos|U\.D\.)',(a.get('unidad') or '').strip(),re.I): q='ver composición (ficha técnica)'
        rows.append({'tipo':'Principio activo','nombre':a['nombre'].capitalize(),'cant':q.strip(),'fun':FUN_PA_MAB if p in ('beyfortus','enflonsia') else FUN_PA,'src':'CIMA (composición registrada)'})
    # adyuvantes / adsorbentes en FT2
    ady=[]
    for x in ft2 or []:
        if re.search(r'adsorbid|adyuva|Hidróxido de aluminio',x,re.I) and not re.search(r'^Para (consultar|la lista)',x):
            ady.append(x)
    funA=[s.strip() for s in re.findall(r'[^.\n]*(?:adyuvante|adsorbente)[^.\n]*\.',p6 or '',re.I) if re.search(r'mejorar|potenciar|aumentar|acelerar|prolongar|se incluyen? |incluid[oa]s? en|como (un )?(adyuvante|adsorbente)',s,re.I)]
    funA=[s for s in funA if not re.search(r'se puede administrar|al mismo tiempo',s)]
    for x in ady:
        nm=nofoot(x); nm=re.sub(r'^(Adyuvad[oa]) con (AS0\w+) que contiene:?$',r'Sistema adyuvante \2 (componentes en las filas siguientes)',nm,flags=re.I)
        rows.append({'tipo':'Adyuvante / adsorbente','nombre':nm,'cant':'','fun':' '.join(dict.fromkeys(nofoot(f) for f in funA)) or None,'src':'Ficha técnica, sección 2'+(' · Prospecto, sección 6' if funA else '')})
    for comp,q in AS_EXTRA.get(p,[]):
        rows.append({'tipo':'Adyuvante / adsorbente','nombre':comp,'cant':q,'fun':' '.join(dict.fromkeys(nofoot(f) for f in funA)) or None,'src':'Ficha técnica, sección 2'})
    # excipientes 6.1
    grp=''
    for x in ft61 or []:
        x=x.lstrip('•-– ').strip().rstrip(',')
        if not x: continue
        if re.match(r'^(Para (el |los |la |las |obtener |información|consultar)?(adyuvante|adsorbente|adyuvantes|adsorbentes)|Para información sobre (el adyuvante|componentes)|Para el adyuvante|Para adyuvantes|Para los adsorbentes|Por dosis|El pH de la vacuna|Este medicamento contiene menos)',x,re.I):
            continue
        if re.match(r'^(Polvo|Disolvente|Suspensión|Solución tampón|Polvo liofilizado|Suspensión de)\b',x,re.I) and (x.endswith(':') or len(x)<60 and not re.search(r'cloruro|agua',x,re.I)):
            grp=x.rstrip(':'); continue
        items=[x]
        if ',' in x and ' y ' in x and len(x)<120 and not '(' in x:
            items=[i.strip() for i in re.split(r',| y ',x.rstrip('.')) if i.strip()]
        for it in items:
            it=it.rstrip('.')
            fun=None
            if re.search(r'ajust\w* (del|el) pH',it,re.I): fun='Ajustar el pH (grado de acidez) de la vacuna, según la ficha técnica.'
            elif re.search(r'como estabilizador',it,re.I): fun='Estabilizante, según la ficha técnica. El Ministerio de Sanidad explica que los estabilizantes "protegen la vacuna durante su transporte y almacenamiento".'
            elif re.search(r'adyuvante',grp,re.I): fun='Forma parte del sistema adyuvante ('+grp+'), según la ficha técnica.'
            elif re.search(r'tampón',grp,re.I): fun='Forma parte de la solución tampón, según la ficha técnica.'
            rows.append({'tipo':'Excipiente','grupo':grp,'nombre':it,'cant':'','fun':fun,'src':'Ficha técnica, sección 6.1'})
    return rows
def trazas_prod(ft2,ft43,ft44):
    tz=[];pr=[]
    for x in ft2 or []:
        if re.search(r'traza|residual',x,re.I): tz.append(nofoot(x))
        elif re.search(r'producid|propagad|cultivad|multiplicad|obtenidas a partir de cultivos|reasortantes|línea celular',x,re.I): pr.append(nofoot(re.sub(r'^\(\d\)\s*','',x)))
    return tz,pr
TAGS=[
 ('aluminio','Aluminio',r'alumin'),
 ('tiomersal','Tiomersal (mercurio)',r'tiomersal|mercuri'),
 ('polisorbato80','Polisorbato 80',r'polisorbato 80'),
 ('formaldehido','Formaldehído',r'formaldeh'),
 ('celulashumanas','Células humanas',r'diploides humanas|diploides humanos|MRC-5|WI-38'),
 ('huevo','Huevo / embrión de pollo',r'huevo|embri\w* de (pollo|gallina)|huevos|ovoalb|proteínas de pollo'),
 ('gelatina','Gelatina',r'gelatina'),
 ('antibioticos','Antibióticos (trazas)',r'neomicina|kanamicina|gentamicina|polimixina|estreptomicina'),
 ('levadura','Levadura',r'levadura'),
 ('escualeno','Escualeno',r'escualeno'),
 ('latex','Látex',r'látex|latex'),
 ('albuminahumana','Albúmina humana',r'albúmina humana'),
 ('arnm','ARN mensajero',r'ARNm'),
 ('vivo','Virus vivos atenuados',r'vivos?,? atenuad|virus vivos|\(vivos'),
]
def sentences(t):
    return [s.strip() for s in re.split(r'(?<=[.;])\s+|\n',t) if s.strip()]
res=[]; pend=[]
for pid,name,g,nr in P:
    med=json.loads(rd(pid,'med.json'))
    ft2=lines(rd(pid,'ft_2.txt')); ft61=lines(rd(pid,'ft_6.1.txt')); ft43=lines(rd(pid,'ft_4.3.txt')); ft44=lines(rd(pid,'ft_4.4.txt')); ft41=lines(rd(pid,'ft_4.1.txt'))
    p1=lines(rd(pid,'p_1.txt')); p2=lines(rd(pid,'p_2.txt')); p4=lines(rd(pid,'p_4.txt')); p6=rd(pid,'p_6.txt')
    for k,v in (('ft_2',ft2),('ft_6.1',ft61),('ft_4.3',ft43),('ft_4.1',ft41),('p_1',p1),('p_2',p2),('p_4',p4),('p_6',p6)):
        if not v: pend.append(f'{name}: {k}')
    comp6=None
    if p6:
        m=re.search(r'(Composición.*?)(?=\nAspecto|\nAspecto del producto|\nTitular)',p6,re.S)
        comp6=lines(m.group(1)) if m else None
    nn,adv,otros=split_p2(p2,name)
    tz,pr=trazas_prod(ft2,ft43,ft44)
    # texto para etiquetas: composición (FT2+6.1) y advertencias (4.4, 4.3) para látex/huevo
    comptext='\n'.join((ft2 or [])+(ft61 or []))
    tags=[]
    for key,label,rx in TAGS:
        src=comptext if key not in('latex',) else '\n'.join((ft44 or [])+(ft43 or [])+(ft2 or [])+(p2 or []))
        ev=[s for s in sentences(src) if re.search(rx,s,re.I)]
        if ev: tags.append({'k':key,'label':label,'ev':list(dict.fromkeys(nofoot(e) for e in ev))[:4]})
    docs={x['tipo']:x for x in med.get('docs',[])}
    ft_url=(docs.get(1) or {}).get('urlHtml') or (docs.get(1) or {}).get('url')
    p_url=(docs.get(2) or {}).get('urlHtml') or (docs.get(2) or {}).get('url')
    nota_fuente=None
    tioEv=[x for x in lines(rd(pid,'ft_4.8.txt')) or [] if re.search('tiomersal',x,re.I) and re.search('no contiene',x,re.I)]
    if pid.startswith('comirnaty'):
        nota_fuente='CIMA enlaza para este medicamento a la información de producto de la Agencia Europea de Medicamentos (EMA), un documento común para todas las presentaciones de Comirnaty. Se han usado las partes correspondientes a Comirnaty XFG.'
    urgent=[x for x in (p4 or []) if URG.search(x)]
    res.append({
     'id':pid,'nombre':name,'grupo':g,'grupoNombre':GRUPO[g][0],
     'enf':OVERRIDE_ENF.get(pid,GRUPO[g][1]),
     'nregistro':nr,'nombreCIMA':med['nombre'],'lab':med.get('labtitular'),
     'cima':f'https://cima.aemps.es/cima/publico/detalle.html?nregistro={nr}',
     'ft':ft_url,'pr':p_url,'fecha':FECHA,'notaFuente':nota_fuente,
     'queEs':p1,'indic':ft41,
     'ft2':ft2,'ft61':ft61,'comp6':comp6,
     'ingr':ingredientes(pid,ft2,ft61,p6,med),
     'tioEv':tioEv,'trazas':tz,'prod':pr,'tags':tags,
     'noDebe':nn,'advert':adv,'otros':otros,'ft43':ft43,
     'efectos':p4,'urg':urgent,
    })
json.dump({'vacunas':res,'enf':ENF,'pendientes':pend},open(OUT,'w'),ensure_ascii=False)
print('pendientes:',pend)
print('tamaño',os.path.getsize(OUT))
for r in res:
    print(f"{r['id']:14} ingr={len(r['ingr']):2} ady={sum(1 for i in r['ingr'] if i['tipo'].startswith('Ady')):1} funAdy={'S' if any(i['fun'] for i in r['ingr'] if i['tipo'].startswith('Ady')) else '-'} trazas={len(r['trazas'])} prod={len(r['prod'])} tags={[t['k'] for t in r['tags']]} noDebe={len(r['noDebe'] or [])} adv={len(r['advert'] or [])} urg={len(r['urg'])}")
