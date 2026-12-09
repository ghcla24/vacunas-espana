# Quién hace y quién paga cada fuente. Datos de PubMed (afiliaciones, «Grant»,
# tipo de publicación y declaración de conflictos) y, si hay texto completo
# gratuito, de PMC; para el resto, de la propia fuente. Leído el 8/12/2026.
import json as _json, os as _os
_RS = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'fund_rs.json'), encoding='utf-8'))
_RS_ES = {
 "Research Support, Non-U.S. Gov't": 'PubMed la marca como financiada por una entidad privada o por un gobierno que no es el de EE. UU., sin decir cuál',
 "Research Support, U.S. Gov't, P.H.S.": 'PubMed la marca como financiada por el Servicio de Salud Pública del gobierno de EE. UU.',
 "Research Support, U.S. Gov't, Non-P.H.S.": 'PubMed la marca como financiada por el gobierno de EE. UU. (fuera del Servicio de Salud Pública)',
 'Research Support, N.I.H., Extramural': 'PubMed la marca como financiada por los Institutos Nacionales de Salud de EE. UU. (NIH)',
}
FUND_CATS = [
 ('fab', 'Fabricante', 'La paga una empresa que fabrica vacunas o la firman empleados suyos.'),
 ('mix', 'Con vínculos con fabricantes', 'El estudio no lo paga un fabricante (o no consta), pero algún autor o su institución declara pagos o relación con fabricantes.'),
 ('ag', 'Agencia o instituto sanitario público', 'La firman trabajadores de agencias o institutos sanitarios públicos (CDC, FDA, institutos nacionales). A menudo son las mismas instituciones que aprueban o recomiendan las vacunas que estudian.'),
 ('ind', 'Universidad, hospital o fundación', 'Financiación pública o de fundaciones, o sin financiación, y sin conflictos con fabricantes en lo declarado.'),
 ('nd', 'No consta quién la paga', 'Sabemos dónde trabajan los autores, pero PubMed no recoge su financiación ni sus conflictos de interés.'),
 ('crit', 'Autores o entidades que cuestionan las vacunas', 'Libros, estudios o personas que sostienen que las vacunas causan más daño del reconocido, o con demandas contra ellas.'),
 ('of', 'Documento oficial', 'Fichas técnicas, calendario, leyes, sentencias y documentos de organismos (OMS, FDA, Ministerio). No son estudios.'),
 ('soc', 'Sociedad médica', 'Asociaciones de médicos, como el Comité Asesor de Vacunas de la Asociación Española de Pediatría. Sus manuales recogen datos clínicos útiles, pero recomiendan las vacunas y a menudo piden ampliar el calendario oficial: no son una fuente neutral.'),
 ('otro', 'Prensa, institución o verificador', 'Notas de prensa, periodistas y verificadores de datos.'),
]
NC = 'No consta en PubMed.'
FUND = {}
def F(i, cat, quien, paga=None, coi=None):
    rs = [_RS_ES[t] for t in _RS.get(i, []) if t in _RS_ES]
    if paga is None:
        paga = (rs[0] + '.') if rs else NC
    elif rs and '(PubMed)' not in paga:
        paga = paga + ' ' + ' '.join(r + '.' for r in rs)
    FUND[i] = {'cat': cat, 'quien': quien, 'paga': paga, 'coi': coi or NC}

# --- Fabricante ---
F('yang2010', 'fab', 'MedImmune (EE. UU.): el autor principal trabaja allí.')
F('pellegrini2009', 'fab', 'Novartis Vaccines and Diagnostics (Siena, Italia): el autor principal trabaja allí.')
F('verstraeten2008', 'fab', 'GlaxoSmithKline Biologicals (Bélgica): el autor principal trabaja allí.')
F('angelo2014', 'fab', 'GlaxoSmithKline Vaccines (Bélgica).', 'No consta la fuente de financiación en el resumen; los autores son empleados de GSK.', 'Siete autores son empleados de GSK Vaccines y seis tienen acciones de la empresa; uno tiene patentes y cobró derechos de Wyeth Vaccines.')
F('manzotti2026', 'fab', 'Hospital Alemán y Fundación Stamboulian (Buenos Aires).', 'CSL Seqirus (fabricante de vacunas de la gripe), para aspectos operativos del estudio.', 'Dos autores han cobrado asesorías de Seqirus, Sanofi, Pfizer, MSD o GSK; uno participa en un comité de ensayos de Sanofi. Dicen que el financiador no intervino en el diseño ni en el análisis.')
F('dosreis2026', 'fab', 'Universidad de Maryland (EE. UU.) y GSK.', 'GlaxoSmithKline Biologicals.', 'Cinco autores son empleados de GSK con acciones de la empresa; otra autora recibe fondos de los NIH, PCORI y Genentech y asesora a Alexion.')
F('kluberg2026', 'fab', 'Harvard Pilgrim Health Care Institute (EE. UU.), con aseguradoras sanitarias.', 'GlaxoSmithKline Biologicals.', 'El instituto recibió dinero de GSK para este estudio; varios autores trabajan para aseguradoras o tienen acciones de ellas.')
F('razzini2026', 'fab', 'Instituto de Investigación Sanitaria de Santiago de Compostela (España) y Sanofi Vaccines (Francia).', 'Sanofi y AstraZeneca.', 'Tres autores son empleados de Sanofi con acciones; el investigador principal ha dirigido ensayos y ha cobrado asesorías o viajes de numerosos fabricantes (GSK, Pfizer, Sanofi, MSD y otros).')
F('chen2017', 'fab', 'Institutos Nacionales de Control de Alimentos y Medicamentos (Pekín, China); un coautor trabaja en Sino Vac Biotech, fabricante de vacunas.', 'Fondos públicos chinos (Fondo Nacional de Ciencia y Tecnología, Academia China de Ciencias, Fundación Postdoctoral).', 'Declaran no tener conflictos de interés.')

# --- Con vínculos con fabricantes ---
F('vygen2020', 'mix', 'Instituto Robert Koch (Alemania, instituto público).', None, 'Un autor participa en dos iniciativas sobre la tosferina financiadas por Sanofi; los demás declaran no tener conflictos.')
F('arbyn2018', 'mix', 'Sciensano (Bélgica) y otros; revisión Cochrane.', None, 'Varios autores recibieron ayudas para viajes de GSK y MSD-Sanofi Pasteur hasta 2007-2008. Cochrane revisó los conflictos de los autores tras recibir quejas. Casi todos los ensayos que analiza los pagaron los fabricantes.')
F('sumsuzzman2025', 'mix', 'Universidad de York (Canadá) y otros.', 'Consejo de Investigación en Ciencias Naturales e Ingeniería de Canadá y Red Canadiense de Investigación en Inmunización.', 'La universidad de un autor ha recibido dinero de GSK, Janssen, Sanofi, Merck, Pfizer y otros para ensayos, y él ha cobrado asesorías (pagadas a la universidad); otro autor ha cobrado asesorías de Sanofi y Janssen. Dicen que no tienen relación con este estudio.')
F('trusinska2026', 'mix', 'Universidad de Edimburgo e Imperial College de Londres (Reino Unido).', 'Sin financiación para el estudio.', 'La institución de un autor recibió dinero de Pfizer para otro estudio sobre neumonía (terminado en 2023); ese autor preside sin cobrar el comité de vacunas del Reino Unido (JCVI). Los demás, sin conflictos.')
F('daley2023', 'mix', 'Kaiser Permanente Colorado (EE. UU.), dentro de la red Vaccine Safety Datalink.', 'Contrato de los CDC (gobierno de EE. UU.) para el proyecto Vaccine Safety Datalink.', 'Declaran no tener conflictos; una autora indica que un familiar directo tiene acciones de Merck, Abbott y AstraZeneca.')

# --- Agencias o institutos públicos ---
for _i in ('mitkus2011', 'mitkus2013'):
    F(_i, 'ag', 'FDA (agencia del medicamento de EE. UU.), Centro de Evaluación de Productos Biológicos.')
F('ball2001', 'ag', 'FDA (EE. UU.), Oficina de Investigación y Revisión de Vacunas.')
F('varricchio2004', 'ag', 'FDA (EE. UU.), Centro de Evaluación de Productos Biológicos.')
F('goud2021', 'ag', 'FDA (EE. UU.) y la empresa contratista Acumen.', None, 'Cinco autores recibieron dinero de Acumen (contratista de la FDA) durante el estudio.')
F('destefano2013', 'ag', 'Oficina de Seguridad de las Inmunizaciones de los CDC (EE. UU.).')
F('thompson2007', 'ag', 'CDC (EE. UU.).')
F('roush2007', 'ag', 'CDC (EE. UU.).')
F('papania1999', 'ag', 'CDC (EE. UU.), Programa Nacional de Inmunización.')
F('armstrong1999', 'ag', 'Fundación Nacional de Enfermedades Infecciosas y CDC (EE. UU.).')
F('phillips2009', 'ag', 'Centro de Investigación en Salud del Departamento de Defensa de EE. UU.')
F('sakaguchi1996', 'ag', 'Instituto Nacional de Salud (Tokio, Japón).')
F('hviid2003', 'ag', 'Statens Serum Institut (Dinamarca).')
F('hviid2019', 'ag', 'Statens Serum Institut (Dinamarca) y otros.')
F('andersson2025', 'ag', 'Statens Serum Institut y Universidad de Copenhague (Dinamarca).', 'Ninguna: «Primary Funding Source: None». La revista dice que no recibió dinero de la industria por publicarlo.', 'Hviid: becas de la Fundación Lundbeck, la Fundación Novo Nordisk, el Consejo Danés de Investigación Médica y Sundhedsdonationer; miembro del consejo científico asesor de VAC4EU. Hoffmann trabajó antes en el Bandim Health Project (los editores le pidieron declararlo). Los formularios completos de cada autor no los hemos abierto.')

# --- Universidad, hospital o fundación ---
F('matsumura2023', 'ind', 'Universidad Kindai (Japón).', 'Sociedad Japonesa para la Promoción de la Ciencia y NIH (EE. UU.).')
F('lidholm2022', 'ind', 'Universidad de Gotemburgo y Hospital Universitario Sahlgrenska (Suecia).', 'Fondos del Estado sueco (acuerdo ALF) y del propio departamento.', 'Declaran no tener conflictos.')
F('lidholm2023', 'ind', 'Universidad de Gotemburgo y Hospital Universitario Sahlgrenska (Suecia).', 'Fondos del Estado sueco (acuerdo ALF).')
F('tang2023', 'ind', 'Hospital universitario de Zhejiang (China).', NC, 'Declaran no tener conflictos.')
F('klute2025', 'ind', 'Hospital Universitario de Ulm (Alemania) y otros.', NC, 'Declaran no tener conflictos.')
F('czerniel2025', 'ind', 'Universidad de Ciencias Médicas de Poznan (Polonia).', 'Centro Nacional de Investigación y Desarrollo de Polonia. La empresa Lipoid les cedió las sustancias.', 'Declaran no tener conflictos.')
F('gadad2015', 'ind', 'Centro Médico de la Universidad de Texas y Centro Nacional de Primates de Washington (EE. UU.).', None, 'Declaran no tener conflictos.')
F('fry2025', 'ind', 'Universidad Case Western Reserve (EE. UU.).', None, 'Dos autores recibieron becas de los NIH; ningún otro conflicto.')
F('gidengil2021', 'ind', 'RAND Corporation y otros (EE. UU.).', None, 'Declaran no tener conflictos.')
F('dipietrantonj2021', 'ind', 'Servicios de salud pública regionales (Italia); revisión Cochrane.', None, 'Todos los autores: «ninguno conocido».')
F('olshansky2017', 'ind', 'S. Jay Olshansky y Leonard Hayflick, creador de la línea celular WI-38.', 'En parte, Fundación MacArthur.', 'Declaran no tener conflictos.')
F('chung2014', 'ind', 'Chung EH, revisión en Clinical and Experimental Vaccine Research.', NC, 'Declara no tener conflictos.')
F('rid2014', 'ind', 'King\'s College de Londres, OMS y otros: informe de una consulta de expertos de la OMS.', 'La consulta la apoyó PATH, organización sin ánimo de lucro financiada por la Fundación Bill y Melinda Gates; una autora tenía una beca de la Unión Europea.', 'Varios autores han participado en ensayos de vacunas con placebo.')
F('mcgirr2015', 'ind', 'Universidad de Toronto (Canadá).', 'Institutos Canadienses de Investigación en Salud (públicos).')
F('pichichero2008', 'ind', 'Universidad de Rochester (EE. UU.).', 'Instituto Nacional de Alergias y Enfermedades Infecciosas (NIH, EE. UU.).')
F('burbacher2005', 'ind', 'Universidad de Washington (EE. UU.).', 'Varios institutos de los NIH (EE. UU.).')
F('klein2012', 'ind', 'Centro de Estudio de Vacunas de Kaiser Permanente (EE. UU.).', 'Kaiser Permanente, según el resumen.')
F('lazarus2011', 'ind', 'Lazarus R y otros (EE. UU.): informe final de una subvención pública.', 'Subvención de la Agencia de Investigación y Calidad Sanitaria del gobierno de EE. UU. (AHRQ).', 'No consta en el informe.')
F('lamerato2020', 'ind', 'Henry Ford Health y Universidad Wayne State (Detroit, EE. UU.). Según el abogado Aaron Siri, él y la organización ICAN pidieron el estudio.', 'El borrador dice que no tuvo financiación externa.', 'No consta en el borrador.')

# --- No consta quién la paga ---
_ND = {
 'jefferson2004': 'Cochrane Vaccines Field (Italia).',
 'masson2022': 'INSERM y Universidad Paris-Est Créteil (Francia).',
 'boretti2021': 'Universidad Príncipe Mohammad bin Fahd (Arabia Saudí).',
 'bergfors2003': 'Universidad de Gotemburgo (Suecia).',
 'trollfors2020': 'Hospital Universitario Sahlgrenska (Suecia).',
 'taylor2014': 'Universidad de Sídney (Australia).',
 'yoshimasu2014': 'Universidad Médica de Wakayama (Japón).',
 'barbaud2022': 'Sorbona e INSERM (Francia) y Hospital de Gentofte (Dinamarca).',
 'sellaturay2022': 'Hospitales Universitarios de Cambridge (Reino Unido).',
 'gajdova1993': 'Instituto de Medicina Preventiva y Clínica (Bratislava, Eslovaquia).',
 'sipahi2025': 'Universidad de Ciencias de la Salud (Turquía).',
 'sarti2020': 'Hospital Pediátrico Meyer (Florencia) y Hospital Necker (París).',
 'kelso1993': 'Hospital Naval de San Diego (EE. UU.).',
 'lippi2010': 'Hospital universitario de Verona (Italia).',
 'asa2002': 'Universidad Tulane (EE. UU.).',
 'hewitson2010': 'Universidad de Pittsburgh (EE. UU.).',
 'hewitson2009': 'Universidad de Pittsburgh y Thoughtful House Center for Children (Austin, EE. UU.).',
 'hazell2006': 'Drug Safety Research Unit (Southampton, Reino Unido).',
 'werzberger1992': 'Kiryas Joel Institute of Medicine (Nueva York, EE. UU.).',
 'ruizpalacios2006': 'Instituto Nacional de Ciencias Médicas y Nutrición (México) y otros. Gran ensayo de una vacuna atenuada contra el rotavirus.',
 'vesikari2006': 'Universidad de Tampere (Finlandia) y otros. Gran ensayo de una vacuna pentavalente contra el rotavirus.',
 'block2007': 'Kentucky Pediatric/Adult Research (EE. UU.).',
 'grimaldi2014': 'LA-SER y Conservatorio Nacional de Artes y Oficios (París, Francia).',
 'glanz2013': 'Kaiser Permanente Colorado (EE. UU.).',
 'shneyer2009': 'Universidad de Haifa (Israel).',
 'madsen2002': 'Centro Danés de Epidemiología (Aarhus, Dinamarca).',
 'mckeever2004': 'Universidad de Nottingham (Reino Unido).',
 'fombonne2006': 'Universidad McGill (Montreal, Canadá).',
 'shah2007': 'Universidad Johns Hopkins (EE. UU.).',
 'leuridan2010': 'Universidad de Amberes (Bélgica).',
 'silfverdal2009': 'Hospital Universitario de Örebro (Suecia).',
 'christie1994': 'Universidad de Cincinnati (EE. UU.).',
 'wakefield1998': 'Royal Free Hospital (Londres). Artículo retirado por la revista.',
}
for _i, _q in _ND.items():
    F(_i, 'nd', _q)
F('mckinlay1977', 'nd', 'McKinlay JB y McKinlay SM (EE. UU.); PubMed no recoge su afiliación.')
F('vanpanhuis2013', 'nd', 'van Panhuis WG y otros (EE. UU.).', 'No hemos encontrado la declaración de financiación (pendiente).', 'No hemos encontrado la declaración (pendiente).')

# --- Cuestionan las vacunas ---
F('deisher2015', 'crit', 'Deisher TA y otros. PubMed no recoge su afiliación. Concluye que las vacunas hechas con células fetales pueden causar autismo.', None, NC)
F('hooker2020', 'crit', 'Brian Hooker y Neil Z. Miller (EE. UU.).', NC, 'Hooker: asesor científico pagado de Focus for Health, miembro del patronato de Children\'s Health Defense y contratista pagado de esa organización; padre de un joven con autismo. Miller: director del Thinktwice Global Vaccine Institute y consultor pagado de Physicians for Informed Consent.')
F('mitteldorf2026', 'crit', 'Josh Mitteldorf (investigador independiente) y Brian Hooker (director científico de Children\'s Health Defense), según The Defender.', 'Pendiente: está en el texto completo, que exige registrarse. La revista dice no aceptar dinero de farmacéuticas ni de gobiernos.', 'Pendiente (texto completo).')
F('hulscher2026', 'crit', 'Nicolas Hulscher, administrador de la Fundación McCullough, en el blog de Peter McCullough, coautor de la revisión que cita.', 'No consta.', 'No declara ninguno.')
F('hulscher2026r', 'crit', 'Hulscher, McCullough, Wakefield y otros.', 'Pendiente (texto completo).', 'Pendiente (texto completo).')
F('siri2025', 'crit', 'Aaron Siri, abogado; su despacho lleva cientos de demandas por daños de vacunas y representa a la organización ICAN.', 'Declaración ante el Senado de EE. UU.', 'Interés en litigios: lo declara él mismo.')
F('tortugas', 'crit', 'Autores anónimos (2022).', 'No consta.', 'No consta (autores anónimos).')
F('tortugasrefs', 'crit', 'Documento de referencias de «Tortugas hasta el final».', 'No consta.', 'No consta.')
F('desv', 'crit', 'Suzanne Humphries (médica) y Roman Bystrianyk (2015).', 'No consta.', 'No consta.')
F('defender2026', 'crit', 'Brenda Baletti en The Defender, la web de noticias de Children\'s Health Defense, organización en la que trabaja Brian Hooker, coautor del estudio.', 'Children\'s Health Defense, que edita la web (la copia pide donaciones para ella).', 'Hooker, coautor del estudio que se comenta, es director científico de la organización.')

F('jablonowski2026', 'crit', 'Karl Jablonowski y Brian Hooker, ambos de Children\'s Health Defense (Washington, EE. UU.).', 'Sin financiación, según el artículo; Children\'s Health Defense es una organización sin ánimo de lucro.', 'Declaran no tener conflictos de interés.')

# --- Documentos oficiales ---
F('fda', 'of', 'FDA, agencia del medicamento de EE. UU.', 'Gobierno de EE. UU.', 'No aplica.')
F('min_tio', 'of', 'Ministerio de Sanidad de España.', 'Gobierno de España.', 'No aplica.')
F('calendario', 'of', 'Ministerio de Sanidad de España.', 'Gobierno de España.', 'No aplica.')
F('fichas', 'of', 'Fichas técnicas aprobadas y publicadas por la AEMPS en CIMA.', 'Cada ficha corresponde a un titular (laboratorio): ver cada vacuna.', 'No aplica.')
_FT_TIT = {'mmrvaxpro': 'Merck Sharp & Dohme B.V.', 'hexyon': 'Sanofi Winthrop Industrie', 'infanrixhexa': 'GlaxoSmithKline Biologicals', 'vaxelis': 'MCM Vaccine B.V.', 'prevenar20': 'Pfizer Europe MA EEIG', 'bexsero': 'GlaxoSmithKline Vaccines S.r.l.', 'rotarix': 'GlaxoSmithKline Biologicals', 'priorix': 'GlaxoSmithKline S.A.', 'varivax': 'Schering Plough S.A.', 'varilrix': 'GlaxoSmithKline S.A.', 'gardasil9': 'Merck Sharp & Dohme B.V.', 'beyfortus': 'Sanofi Winthrop Industrie', 'engerixjunior': 'GlaxoSmithKline S.A.'}
for _k, _t in _FT_TIT.items():
    F('ft_' + _k, 'of', 'Ficha técnica publicada por la AEMPS en CIMA.', 'Titular de la autorización (según CIMA): ' + _t + '.', 'No aplica.')
for _i in ['aep1', 'aep3'] + ['aep%d' % n for n in (21, 27, 29, 30, 31, 32, 33, 35, 36, 37, 38, 39, 41, 42, 43)]:
    F(_i, 'soc', 'Comité Asesor de Vacunas de la Asociación Española de Pediatría (CAV-AEP), sociedad científica.', 'No consta en el capítulo.', 'Pendiente: la página de declaraciones de conflictos del CAV-AEP no se pudo abrir.')
for _i in ('who_hepb', 'who_rub', 'who_sar'):
    F(_i, 'of', 'Organización Mundial de la Salud.', 'No consta en la nota.', 'No aplica.')
F('iom2011', 'of', 'Instituto de Medicina de EE. UU. (National Academies).', 'No se pudo abrir el informe (pendiente).', 'Pendiente.')
F('iom2013', 'of', 'Instituto de Medicina de EE. UU. (National Academies).', 'No se pudo abrir el informe (pendiente).', 'Pendiente.')
F('mmwr1999', 'of', 'CDC (EE. UU.), boletín MMWR.', 'Gobierno de EE. UU.', 'No aplica.')

# --- Prensa, institución, verificador ---
F('henryford2025', 'otro', 'Henry Ford Health, institución donde se hizo el borrador de Lamerato.', 'Nota de prensa de la institución.', 'Es parte interesada: defiende su decisión de no publicar el estudio.')
F('sciencefeedback2025', 'otro', 'Science Feedback, verificador de datos.', 'Pendiente: sus páginas de financiación devolvieron error 404.', 'Pendiente.')
F('sciencefeedback2025b', 'otro', 'Science Feedback, verificador de datos.', 'Pendiente: sus páginas de financiación devolvieron error 404.', 'Pendiente.')
F('michiganpublic2025', 'otro', 'Michigan Public, radio pública asociada a NPR.', 'No consta en el artículo.', 'No consta.')
F('jim2026', 'otro', 'Journal of Independent Medicine, revista de la Independent Medical Alliance (antes FLCCC Alliance).', 'Dice que funcionará sin dinero de farmacéuticas ni de agencias gubernamentales y pide donaciones.', 'No consta.')
F('annals2025', 'otro', 'Lectores, autores del estudio y editores de Annals of Internal Medicine.', 'No aplica.', 'Cada comentario lleva su propia declaración: por ejemplo, Black es consultor de CEPI, Salmon recibió una beca de Merck y Sarkisian declara becas de los NIH a su universidad. Varios críticos no declaran nada.')
F('andersson2025s', 'ag', 'Los mismos autores del estudio (Statens Serum Institut y Universidad de Copenhague).', 'Sin financiación, como el estudio.', 'Los mismos que el estudio.')
F('andersson2025c', 'otro', 'Annals of Internal Medicine, la revista que publicó el estudio.', 'No aplica.', 'No aplica.')
F('ima2026', 'otro', 'Independent Medical Alliance, editora de la revista.', 'No consta en la página.', 'No consta.')

FUND_INTRO = [
 'Para cada fuente que cita esta web indicamos quién la firma, quién la paga y qué conflictos de interés declaran sus autores. Aplicamos el mismo criterio a los estudios de los fabricantes, a los de agencias públicas y a los de autores que cuestionan las vacunas.',
 'Saber quién paga un estudio no dice si sus resultados son correctos o falsos: un estudio pagado por un fabricante puede estar bien hecho, y uno independiente puede tener errores. Sí ayuda a leerlo con más cuidado y a buscar si otros, con otros intereses, llegan a lo mismo.',
 'De dónde salen estos datos: de PubMed (dónde trabajan los autores, financiación registrada y declaración de conflictos) y, cuando el artículo completo es gratuito, de PubMed Central; del resto, de la propia fuente. «No consta en PubMed» significa que PubMed no lo recoge, no que no exista: para saberlo habría que leer el artículo completo. En cada referencia de la web, la etiqueta pequeña junto al nombre lleva aquí.',
]
FUND_PEND = [
 'Declaraciones de conflictos de interés de los miembros del Comité Asesor de Vacunas de la AEP: la página no se pudo abrir.',
 'Financiación de Science Feedback: sus páginas de financiación y transparencia devolvieron error 404.',
 'Financiación de los grandes ensayos de las vacunas del rotavirus (Ruiz-Palacios 2006 y Vesikari 2006) y de otros 33 artículos: no consta en PubMed; habría que leer cada artículo completo. El registro de ensayos clinicaltrials.gov no es accesible desde nuestro entorno.',
 'Estudio de Medicaid de Florida (Mitteldorf y Hooker 2026): su financiación y conflictos están en el texto completo, que exige registrarse.',
 'Andersson 2025: los formularios de conflictos de cada autor, que la revista enlaza aparte, no se han abierto.',
]
