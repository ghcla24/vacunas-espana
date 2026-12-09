# Contenido crítico añadido el 9/12/2026: dos libros («Profiles of the
# Vaccine-Injured» y «The Unvaccinated Child»), un vídeo sobre la sanidad en
# España en el siglo XX y las fuentes primarias con que se contrastan.
# Se ejecuta desde riesgos.py después de debates_data.py, rb_data.py y
# fund_data.py (usa ref(), R, PM, DT, DEB y F).

WHOES = 'https://www.who.int/es/news-room/fact-sheets/detail/%s'

# --- libros y vídeo (fuentes con posición propia) ---
ref('perfiles', 'Children\'s Health Defense, 2022. Profiles of the Vaccine-Injured: A Lifetime Price to Pay. Skyhorse Publishing. Prólogo de Robert F. Kennedy Jr. Leído completo.', '', 'Libro crítico con las vacunas')
ref('unvax', 'Thompson J, Camp E (con Boice J), 2017. The Unvaccinated Child: A Treatment Guide for Parents and Caregivers. Vital Health Publishing. Leído completo.', '', 'Libro de naturopatía (tratar en casa a niños sin vacunar)')
ref('video', 'Vídeo «Análisis de la Sanidad en España a lo largo del Siglo XX. Desmitificando la eficacia de las Vacunas», canal «Rebelión en la granja», 9 min 55 s. Transcrito completo y revisado fotograma a fotograma.', '', 'Vídeo crítico con las vacunas')

# --- España: datos, leyes y tribunales ---
ref('najera2013', 'Nájera Morrondo R, 2013. La última fase. La eliminación. Rev Esp Salud Pública 87(5) (número dedicado a la polio en España). Serie anual de casos de 1931 a 2012.', '', 'Artículo de historia de la salud pública (España)')
ref('dominguez2024', 'Domínguez A y otros, 2024. Impact of the universal implementation of adolescent hepatitis B vaccination in Spain. Vaccines (Basel).', PM % '38793738', 'Estudio de vigilancia (casos de hepatitis B aguda, España)')
ref('choo1989', 'Choo QL y otros, 1989. Isolation of a cDNA clone derived from a blood-borne non-A, non-B viral hepatitis genome. Science. (Identificación del virus de la hepatitis C.)', PM % '2523562', 'Estudio de laboratorio')
ref('boe_ddt1991', 'Orden de 1 de febrero de 1991 por la que se prohíbe la comercialización y utilización de productos fitosanitarios que contienen determinados ingredientes activos (entre ellos el DDT). BOE. Una orden de 4 de diciembre de 1975 ya restringía los plaguicidas persistentes a partir de 1977.', 'https://www.boe.es/buscar/doc.php?id=BOE-A-1991-3665', 'Norma (España)')
ref('ley3_1986', 'Ley Orgánica 3/1986, de 14 de abril, de Medidas Especiales en Materia de Salud Pública. BOE.', 'https://www.boe.es/buscar/act.php?id=BOE-A-1986-10498', 'Ley (España)')
ref('granada2010', 'Auto del Juzgado de lo Contencioso-Administrativo n.º 5 de Granada, de 24 de noviembre de 2010 (procedimiento 918/2010): autoriza vacunar a 35 niños durante un brote de sarampión en el Albaicín.', 'https://www.legaltoday.com/historico/jurisprudencia/contencioso-administrativo/auto-del-juzgado-de-lo-contencioso-administrativo-n-5-de-granada-del-24-de-noviembre-de-2010-2011-01-11/', 'Resolución judicial (España)')
ref('sts61_2026', 'Tribunal Supremo, Sala Tercera, Sentencia 61/2026, de 27 de enero (recurso 5434/2024). Nota de prensa del Consejo General del Poder Judicial: «la administración autonómica no es responsable de todos los efectos adversos de la vacuna Covid si no hubo mala praxis».', 'https://www.poderjudicial.es/cgpj/es/Poder-Judicial/Noticias-Judiciales/El-Tribunal-Supremo-establece-que-la-administracion-autonomica-no-es-responsable-de-todos-los-efectos-adversos-de-la-vacuna-Covid-si-no-hubo-mala-praxis', 'Resolución judicial (España)')
ref('aranzadi_danos', 'Responsabilidad patrimonial y daños vacunales. Aranzadi (ISBN 978-84-1124-780-1). Descripción del libro: el único remedio para compensar estos daños, cuando la vacuna no es defectuosa, es la responsabilidad patrimonial objetiva de la Administración; propone crear un sistema público de compensación sin culpa.', 'https://www.marcialpons.es/libros/responsabilidad-patrimonial-y-danos-vacunales/9788411247801/', 'Libro jurídico (España)')
ref('min_olot2015', 'Ministerio de Sanidad, nota de prensa de junio de 2015 sobre el caso de difteria de Olot: la antitoxina se consiguió gracias a la cooperación del Gobierno ruso, por la escasez en Europa.', 'https://www.sanidad.gob.es/gabinete/notasPrensa.do?id=3688', 'Organismo oficial (España)')
ref('renave_tos2024', 'Centro Nacional de Epidemiología (ISCIII). Informe del brote de tosferina 2023-2024, 23 de julio de 2024.', 'https://cne.isciii.es/documents/d/cne/informe_tosferina_brote_2023-2024-23-julio-2024', 'Vigilancia epidemiológica (España)')

# --- EE. UU.: leyes y compensación ---
ref('ncvia1986', 'National Childhood Vaccine Injury Act de 1986 (EE. UU.), que creó el Programa Nacional de Compensación por Lesiones Causadas por Vacunas (VICP).', 'https://www.hrsa.gov/vaccine-compensation', 'Ley (EE. UU.)')
ref('bruesewitz2011', 'Tribunal Supremo de EE. UU., Bruesewitz contra Wyeth LLC, 562 U.S. 223 (2011).', 'https://www.supremecourt.gov/opinions/10pdf/09-152.pdf', 'Resolución judicial (EE. UU.)')
ref('vicp2026', 'HRSA (EE. UU.). National Vaccine Injury Compensation Program: Data & Statistics. Informes mensuales de enero, junio y noviembre de 2026.', 'https://www.hrsa.gov/sites/default/files/hrsa/vicp/vicp-stats-11-01-26.pdf', 'Organismo oficial (EE. UU.)')
ref('cicp2026', 'HRSA (EE. UU.). Countermeasures Injury Compensation Program (CICP): datos a 1 de marzo de 2026.', 'https://www.hrsa.gov/cicp/cicp-data', 'Organismo oficial (EE. UU.)')

# --- vacunas retiradas o con riesgos reconocidos después ---
ref('murphy2001', 'Murphy TV y otros, 2001. Intussusception among infants given an oral rotavirus vaccine. N Engl J Med.', PM % '11207352', 'Estudio de casos y controles (CDC, EE. UU.)')
ref('nohynek2012', 'Nohynek H y otros, 2012. AS03 adjuvanted AH1N1 vaccine associated with an abrupt increase in the incidence of childhood narcolepsy in Finland. PLoS One.', PM % '22470453', 'Estudio de cohortes (Finlandia)')
ref('persson2014', 'Persson I y otros, 2014. Risks of neurological and immune-related diseases, including narcolepsy, after vaccination with Pandemrix: a population- and registry-based cohort study. J Intern Med.', PM % '24134219', 'Estudio de cohortes (5,8 millones de personas, Suecia)')
ref('sridhar2018', 'Sridhar S y otros, 2018. Effect of dengue serostatus on dengue vaccine safety and efficacy. N Engl J Med.', PM % '29897841', 'Reanálisis de tres ensayos clínicos')
ref('moderna2021', 'Al Jazeera, 1 de septiembre de 2021. Moderna says some COVID vaccines sent to Japan contained steel.', 'https://www.aljazeera.com/news/2021/9/1/moderna-says-some-covid-vaccines-sent-to-japan-contained-steel', 'Prensa')
ref('cidrap_vrs2024', 'CIDRAP (Universidad de Minnesota), diciembre de 2024. Pediatric RSV vaccine trials on hold, FDA says. Resume el documento de la FDA para su comité asesor del 12/12/2024.', 'https://www.cidrap.umn.edu/respiratory-syncytial-virus-rsv/pediatric-rsv-vaccine-trials-hold-fda-says', 'Prensa especializada')
ref('fda_abrysvo2023', 'FDA, 21 de agosto de 2023. FDA approves first vaccine for pregnant individuals to prevent RSV in infants (Abrysvo).', 'https://www.fda.gov/news-events/press-announcements/fda-approves-first-vaccine-pregnant-individuals-prevent-rsv-infants', 'Organismo oficial (EE. UU.)')

# --- COVID-19 ---
ref('pfizer536', 'Pfizer, 2021. 5.3.6 Cumulative analysis of post-authorization adverse event reports of PF-07302048 (BNT162b2) received through 28-Feb-2021. Publicado en 2021-2022 por orden judicial en EE. UU.; se cita a través de «Profiles of the Vaccine-Injured».', 'https://phmpt.org/wp-content/uploads/2021/11/5.3.6-postmarketing-experience.pdf', 'Documento del fabricante')
ref('karlstad2022', 'Karlstad Ø y otros, 2022. SARS-CoV-2 vaccination and myocarditis in a Nordic cohort study of 23 million residents. JAMA Cardiol.', PM % '35442390', 'Estudio de cohortes (23 millones de personas)')
ref('fraiman2022', 'Fraiman J y otros, 2022. Serious adverse events of special interest following mRNA COVID-19 vaccination in randomized trials in adults. Vaccine.', PM % '36055877', 'Reanálisis de los ensayos clínicos de Pfizer y Moderna')
ref('gat2022', 'Gat I y otros, 2022. Covid-19 vaccination BNT162b2 temporarily impairs semen concentration and total motile count among semen donors. Andrology.', PM % '35713410', 'Estudio de seguimiento (37 donantes)')
ref('frenck2021', 'Frenck RW Jr y otros, 2021. Safety, immunogenicity, and efficacy of the BNT162b2 Covid-19 vaccine in adolescents. N Engl J Med.', PM % '34043894', 'Ensayo clínico aleatorizado (2.260 adolescentes)')
ref('shimabukuro2021', 'Shimabukuro TT y otros, 2021. Preliminary findings of mRNA Covid-19 vaccine safety in pregnant persons. N Engl J Med. Con corrección publicada el 14/10/2021.', PM % '33882218', 'Datos de vigilancia (CDC)')
ref('zauche2021', 'Zauche LH y otros, 2021. Receipt of mRNA Covid-19 vaccines and risk of spontaneous abortion. N Engl J Med (carta).', PM % '34496196', 'Datos de vigilancia (CDC)')
ref('kostoff2022', 'Nota de retirada (2022) del artículo de Kostoff RN y otros, 2021, «Why are we vaccinating children against COVID-19?». Toxicol Rep.', PM % '35558643', 'Nota de retirada de un artículo')
ref('jackson2026', 'Bloomberg Government, noviembre de 2026. DOJ properly axed fraud suit against Pfizer partner, court says (Tribunal de Apelaciones del Quinto Circuito de EE. UU., caso n.º 24-40564, Jackson contra Ventavia Research Group).', 'https://news.bgov.com/federal-contracting/doj-properly-axed-fraud-suit-against-pfizer-partner-court-says', 'Prensa')

# --- gripe en mayores ---
ref('simonsen2005', 'Simonsen L y otros, 2005. Impact of influenza vaccination on seasonal mortality in the US elderly population. Arch Intern Med.', PM % '15710788', 'Análisis de 33 temporadas (EE. UU.)')
ref('jackson2006', 'Jackson LA y otros, 2006. Evidence of bias in estimates of influenza vaccine effectiveness in seniors. Int J Epidemiol.', PM % '16368725', 'Estudio de cohortes (72.527 mayores)')
ref('anderson2020', 'Anderson ML, Dobkin C, Gorry D, 2020. The effect of influenza vaccination for the elderly on hospitalization and mortality: an observational study with a regression discontinuity design. Ann Intern Med.', PM % '32120383', 'Estudio observacional con diseño de discontinuidad (Inglaterra y Gales)')

# --- VPH ---
ref('jorgensen2018', 'Jørgensen L, Gøtzsche PC, Jefferson T, 2018. The Cochrane HPV vaccine review was incomplete and ignored important evidence of bias. BMJ Evid Based Med.', PM % '30054374', 'Artículo crítico')
ref('jorgensen2020', 'Jørgensen L, Gøtzsche PC, Jefferson T, 2020. Benefits and harms of the human papillomavirus (HPV) vaccines: systematic review with meta-analyses of trial data from clinical study reports. Syst Rev.', PM % '32106879', 'Revisión sistemática con los informes completos de los ensayos')
ref('bastian2020', 'Bastian H, 2020. What the systematic review of HPV vaccine clinical study reports does, and does not, reveal: commentary on Jørgensen et al. Syst Rev.', PM % '32106882', 'Comentario crítico')

# --- tosferina ---
ref('warfel2014', 'Warfel JM, Zimmerman LI, Merkel TJ, 2014. Acellular pertussis vaccines protect against disease but fail to prevent infection and transmission in a nonhuman primate model. Proc Natl Acad Sci U S A.', PM % '24277828', 'Estudio en animales (babuinos, FDA)')
ref('kharbanda2014', 'Kharbanda EO y otros, 2014. Evaluation of the association of maternal pertussis vaccination with obstetric events and birth outcomes. JAMA.', PM % '25387187', 'Estudio de cohortes (123.494 embarazos, EE. UU.)')
ref('donegan2014', 'Donegan K, King B, Bryan P, 2014. Safety of pertussis vaccination in pregnant women in UK: observational study. BMJ.', PM % '25015137', 'Estudio observacional (20.074 embarazadas)')
ref('amirthalingam2014', 'Amirthalingam G y otros, 2014. Effectiveness of maternal pertussis vaccination in England: an observational study. Lancet.', PM % '25037990', 'Estudio observacional (Inglaterra)')

# --- sarampión y tratamientos caseros ---
ref('wendorf2017', 'Wendorf KA y otros, 2017. Subacute sclerosing panencephalitis: the devastating measles complication that might be more common than previously estimated. Clin Infect Dis.', PM % '28387784', 'Serie de casos (California)')
ref('schonberger2013', 'Schönberger K y otros, 2013. Epidemiology of subacute sclerosing panencephalitis (SSPE) in Germany from 2003 to 2009: a risk estimation. PLoS One.', PM % '23874807', 'Estudio epidemiológico (Alemania)')
ref('huiming2005', 'Huiming Y, Chaomin W, Meng M, 2005. Vitamin A for treating measles in children. Cochrane Database Syst Rev.', PM % '16235283', 'Revisión sistemática Cochrane')
ref('mathie2015', 'Mathie RT, Frye J, Fisher P, 2015. Homeopathic Oscillococcinum for preventing and treating influenza and influenza-like illness. Cochrane Database Syst Rev.', PM % '25629583', 'Revisión sistemática Cochrane')
ref('nccih_berb', 'NCCIH (Institutos Nacionales de Salud de EE. UU.). Goldenseal y Berberine: no deben darse a bebés; la berberina puede causar o agravar la ictericia del recién nacido y provocar kernícterus.', 'https://www.nccih.nih.gov/health/goldenseal', 'Organismo oficial (EE. UU.)')
ref('nccih_plata', 'NCCIH (Institutos Nacionales de Salud de EE. UU.). Colloidal silver: sin pruebas de beneficio; puede causar argiria (coloración gris azulada de la piel, normalmente permanente).', 'https://www.nccih.nih.gov/health/colloidal-silver', 'Organismo oficial (EE. UU.)')
ref('who_dif', 'Organización Mundial de la Salud. Difteria. Nota descriptiva (consultada el 9/12/2026).', WHOES % 'diphtheria', 'Organismo internacional (OMS)')
ref('who_tet', 'Organización Mundial de la Salud. Tétanos. Nota descriptiva (consultada el 9/12/2026).', WHOES % 'tetanus', 'Organismo internacional (OMS)')
ref('who_polio', 'Organización Mundial de la Salud. Poliomielitis. Nota descriptiva (consultada el 9/12/2026).', WHOES % 'poliomyelitis', 'Organismo internacional (OMS)')
ref('who_menin', 'Organización Mundial de la Salud. Meningitis. Nota descriptiva (consultada el 9/12/2026).', WHOES % 'meningitis', 'Organismo internacional (OMS)')
ref('who_diarrea', 'Organización Mundial de la Salud. Enfermedades diarreicas. Nota descriptiva (consultada el 9/12/2026).', WHOES % 'diarrhoeal-disease', 'Organismo internacional (OMS)')
ref('who_fa', 'Organización Mundial de la Salud. Fiebre amarilla. Nota descriptiva (consultada el 9/12/2026).', WHOES % 'yellow-fever', 'Organismo internacional (OMS)')
ref('medhist_viruela', '«A tissue of the most flagrant anomalies»: smallpox vaccination and the centralization of sanitary administration in nineteenth-century London. Medical History (Cambridge University Press). Calcula, con los informes del Registrar-General, que la viruela causó el 4,2 % de todas las muertes de Inglaterra y Gales en 1871-1872.', 'https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C7D40EB6DAADE0E3B66FAC394DB39974/S0025727300062694a.pdf/a-tissue-of-the-most-flagrant-anomalies-smallpox-vaccination-and-the-centralization-of-sanitary-administration-in-nineteenth-century-london.pdf', 'Artículo de historia de la medicina')

# --- infografía del sarampión (añadida el 9/12/2026): sus fuentes están en rb_data.py ---
R['ft_mmrvaxpro']['c'] = 'Ficha técnica de M-M-RVaxPro, secciones 4.3 (contraindicaciones), 4.4 (advertencias, transmisión) y 4.8 (reacciones adversas). CIMA, AEMPS. Consultada el 9/12/2026.'

CRIT_SHORT = {
 'perfiles': 'Profiles of the Vaccine-Injured', 'unvax': 'The Unvaccinated Child', 'video': 'Vídeo «Desmitificando…»',
 'navarro2002': 'ISCIII 2002 (Navarro)', 'najera2013': 'Nájera 2013',
 'boe_ddt1991': 'BOE 1991 (DDT)', 'ley3_1986': 'Ley Orgánica 3/1986',
 'granada2010': 'Juzgado de Granada 2010', 'sts61_2026': 'Tribunal Supremo 2026', 'aranzadi_danos': 'Aranzadi (daños vacunales)',
 'min_olot2015': 'Ministerio de Sanidad 2015', 'renave_tos2024': 'RENAVE 2024 (tosferina)', 'ncvia1986': 'Ley de EE. UU. de 1986',
 'bruesewitz2011': 'Bruesewitz 2011', 'vicp2026': 'VICP (HRSA) 2026', 'cicp2026': 'CICP (HRSA) 2026',
 'moderna2021': 'Al Jazeera 2021', 'cidrap_vrs2024': 'CIDRAP 2024', 'fda_abrysvo2023': 'FDA 2023 (Abrysvo)',
 'pfizer536': 'Pfizer, informe 5.3.6', 'kostoff2022': 'Kostoff (retirado)', 'jackson2026': 'Quinto Circuito 2026',
 'nccih_berb': 'NCCIH (berberina)', 'nccih_plata': 'NCCIH (plata coloidal)', 'who_dif': 'OMS (difteria)',
 'who_tet': 'OMS (tétanos)', 'who_polio': 'OMS (polio)', 'who_menin': 'OMS (meningitis)', 'who_diarrea': 'OMS (diarreas)',
 'who_fa': 'OMS (fiebre amarilla)', 'medhist_viruela': 'Medical History (viruela)', 'jorgensen2018': 'Jørgensen 2018',
 'jorgensen2020': 'Jørgensen 2020', 'schonberger2013': 'Schönberger 2013',
 'infosar': 'Infografía «7 evidencias»', 'sanidad_sar2026': 'Ministerio de Sanidad 2026 (sarampión)', 'ine_censo2025': 'INE, censo 2025',
 'aep_cronosar': 'AEP, cronología del sarampión', 'iom2002': 'IOM 2002',
}

# --- quién firma y quién paga (mismo criterio que fund_data.py) ---
NOC = 'No consta en PubMed.'
F('perfiles', 'crit', 'Children\'s Health Defense, organización presidida durante años por Robert F. Kennedy Jr., que litiga contra las vacunas.', 'La propia organización y la editorial.', 'La organización participa en demandas contra fabricantes y agencias.')
F('unvax', 'crit', 'Dos naturópatas (Judith Thompson y Eli Camp) con una tercera (Judith Boice).', 'La editorial (Vital Health Publishing).', 'Las autoras se dedican al tratamiento naturopático y homeopático.')
F('video', 'crit', 'Canal «Rebelión en la granja». El vídeo no dice quién lo hace.', 'No consta.', 'No consta.')
F('navarro2002', 'ag', 'Equipo dirigido por R. Navarro García, médico de Sanidad Nacional.', 'Fondo de Investigaciones Sanitarias del Instituto de Salud Carlos III (proyecto 99/0208).', 'No consta.')
F('najera2013', 'nd', 'Rafael Nájera Morrondo, en un número de la Revista Española de Salud Pública (Ministerio de Sanidad) dedicado a la polio.', 'No consta.', 'No consta.')
F('dominguez2024', 'ag', 'Universidad de Barcelona, CIBERESP e Instituto de Salud Carlos III.', 'Programa PREVICET del CIBERESP (Instituto de Salud Carlos III).', 'Los autores declaran no tener conflictos de interés.')
F('infosar', 'crit', 'La cuenta @inma.fernandez.diaz (junto a los libros «El libro negro de las vacunas» y «Vacunas y autismo»), la web La voz de los padres y las cuentas @autismo_integral y @por_que_callar (junto al libro «Entender duele»).', 'No consta.', 'Promociona varios libros críticos con las vacunas.')
F('sanidad_sar2026', 'of', 'Ministerio de Sanidad (Centro de Coordinación de Alertas y Emergencias Sanitarias), con datos del Centro Nacional de Epidemiología (ISCIII).', 'No aplica.', 'No aplica.')
F('ine_censo2025', 'of', 'Instituto Nacional de Estadística.', 'No aplica.', 'No aplica.')
F('aep_cronosar', 'soc', 'Comité Asesor de Vacunas de la Asociación Española de Pediatría (CAV-AEP), sociedad científica.', 'No consta en el documento.', 'Pendiente: la página de declaraciones de conflictos del CAV-AEP no se pudo abrir.')
F('iom2002', 'of', 'Instituto de Medicina de EE. UU. (National Academies).', 'No se pudo abrir el informe completo (pendiente).', 'Pendiente.')
F('kubota2015', 'nd', 'Universidades de Osaka y Hokkaido (Japón).')
F('montella2006', 'nd', 'Istituto Nazionale Tumori Fondazione G. Pascale (Nápoles) y otros centros de Italia.')
F('mina2015', 'nd', 'Universidad de Princeton (EE. UU.), Institutos Nacionales de Salud de EE. UU. y Erasmus MC (Países Bajos).')
F('mina2019', 'mix', 'Harvard Medical School y Brigham and Women\'s Hospital (EE. UU.), Erasmus MC (Países Bajos) y otros centros.', None, 'Dos autores son empleados de Genentech; el autor principal ha sido miembro de un comité asesor de Sanofi sobre tratamientos del VRS, y otra autora, del comité asesor de vacunas de GlaxoSmithKline.')
F('greenwood2016', 'nd', 'Universidad de Queensland y Queensland Health (Australia).')
F('roy2017', 'ag', 'Agencia de Salud Pública de Canadá, CDC (EE. UU.) e Instituto Robert Koch (Alemania).')
F('choo1989', 'nd', 'Chiron Corporation (empresa biotecnológica de EE. UU.) y un investigador de los CDC.', 'PubMed la marca como financiada por una entidad privada o por un gobierno que no es el de EE. UU., sin decir cuál.', NOC)
for _i, _q in (('boe_ddt1991', 'Gobierno de España (BOE).'), ('ley3_1986', 'Cortes Generales (BOE).'),
               ('granada2010', 'Juzgado de lo Contencioso-Administrativo n.º 5 de Granada.'), ('sts61_2026', 'Tribunal Supremo y Consejo General del Poder Judicial.'),
               ('min_olot2015', 'Ministerio de Sanidad.'), ('renave_tos2024', 'Centro Nacional de Epidemiología (ISCIII).'),
               ('ncvia1986', 'Congreso de EE. UU.; la página es de la HRSA, que gestiona el programa.'), ('bruesewitz2011', 'Tribunal Supremo de EE. UU.'),
               ('vicp2026', 'HRSA, agencia del Departamento de Salud de EE. UU. que gestiona el programa.'), ('cicp2026', 'HRSA, agencia del Departamento de Salud de EE. UU. que gestiona el programa.'),
               ('fda_abrysvo2023', 'FDA (EE. UU.).'), ('nccih_berb', 'NCCIH, de los Institutos Nacionales de Salud de EE. UU.'), ('nccih_plata', 'NCCIH, de los Institutos Nacionales de Salud de EE. UU.'),
               ('who_dif', 'OMS.'), ('who_tet', 'OMS.'), ('who_polio', 'OMS.'), ('who_menin', 'OMS.'), ('who_diarrea', 'OMS.'), ('who_fa', 'OMS.')):
    F(_i, 'of', _q, 'No aplica.', 'No aplica.')
F('aranzadi_danos', 'otro', 'Editorial Aranzadi; la descripción no da el autor.', 'No aplica.', 'No consta.')
F('moderna2021', 'otro', 'Al Jazeera, con información de Moderna, Takeda y el Gobierno de Japón.', 'No aplica.', 'No aplica.')
F('cidrap_vrs2024', 'otro', 'CIDRAP, centro de la Universidad de Minnesota.', 'No aplica.', 'No aplica.')
F('jackson2026', 'otro', 'Bloomberg Government.', 'No aplica.', 'No aplica.')
F('medhist_viruela', 'ind', 'Artículo de historia de la medicina en Medical History.', 'No consta.', 'No consta.')
F('murphy2001', 'ag', 'Centros para el Control y la Prevención de Enfermedades de EE. UU. (CDC).', NOC, NOC)
F('nohynek2012', 'ag', 'Instituto Nacional de Salud y Bienestar de Finlandia (THL) y hospitales finlandeses.', 'PubMed la marca como financiada por una entidad privada o por un gobierno que no es el de EE. UU., sin decir cuál.', NOC)
F('persson2014', 'ag', 'Agencia de Medicamentos de Suecia y Instituto Karolinska.', 'PubMed la marca como financiada por una entidad privada o por un gobierno que no es el de EE. UU., sin decir cuál.', NOC)
F('sridhar2018', 'fab', 'Sanofi Pasteur, fabricante de la vacuna, con investigadores del Fred Hutchinson Cancer Research Center.', 'Sanofi Pasteur, según el propio artículo.', 'La mayoría de los autores son empleados del fabricante.')
F('pfizer536', 'fab', 'Pfizer, fabricante de la vacuna.', 'Pfizer.', 'Es un documento del fabricante.')
F('karlstad2022', 'ag', 'Institutos de salud pública de Noruega, Finlandia, Dinamarca y Suecia.', NOC, 'Algunos autores declaran relaciones; se detallan en el artículo.')
F('fraiman2022', 'ind', 'Médicos e investigadores de un hospital de Luisiana, el Servicio Navarro de Salud, la Universidad de Bond, UCLA, Stanford y la Universidad de Maryland.', NOC, 'Declaran no tener conflictos de interés. Algunos autores son conocidos por sus críticas a cómo se aprobaron estas vacunas.')
F('gat2022', 'ind', 'Bancos de semen y hospitales de Israel.', NOC, 'Declaran no tener conflictos de interés.')
F('frenck2021', 'fab', 'Investigadores de hospitales de EE. UU. y empleados de Pfizer y BioNTech.', 'Pfizer y BioNTech, fabricantes de la vacuna.', 'Varios autores son empleados del fabricante.')
F('shimabukuro2021', 'ag', 'Centros para el Control y la Prevención de Enfermedades de EE. UU. (CDC) y FDA.', NOC, NOC)
F('zauche2021', 'ag', 'Centros para el Control y la Prevención de Enfermedades de EE. UU. (CDC) e Institutos Nacionales de Salud.', NOC, NOC)
F('kostoff2022', 'crit', 'Autores del artículo retirado (un consultor independiente y profesores de Rumanía, Italia, Grecia y Rusia); la retirada la pidió el editor fundador de la revista.', 'No aplica.', 'No aplica.')
F('simonsen2005', 'ag', 'Institutos Nacionales de Salud de EE. UU. (NIH).', 'PubMed la marca como financiada por el gobierno de EE. UU. (fuera del Servicio de Salud Pública).', NOC)
F('jackson2006', 'ind', 'Group Health Cooperative (Seattle) y Universidad de Washington.', NOC, NOC)
F('anderson2020', 'ind', 'Universidades de California (Berkeley y Santa Cruz) y Clemson.', 'Instituto Nacional sobre el Envejecimiento de los NIH (EE. UU.).', NOC)
F('jorgensen2018', 'ind', 'Centro Cochrane Nórdico (Copenhague) y Universidad de Oxford.', 'No consta.', 'Jefferson declara haber trabajado como perito en litigios sobre posibles daños por vacunas y como consultor de Roche, GSK y otras empresas.')
F('jorgensen2020', 'ind', 'Centro Cochrane Nórdico (Copenhague) e Instituto para la Libertad Científica.', 'PubMed la marca como financiada por una entidad privada o por un gobierno que no es el de EE. UU., sin decir cuál.', 'Gøtzsche y Jefferson firmaron una queja ante el Defensor del Pueblo Europeo sobre cómo la EMA evaluó los daños de estas vacunas.')
F('bastian2020', 'ind', 'Universidad de Bond (Australia).', 'No consta.', 'Trabajó en el instituto alemán IQWiG revisando datos de estas vacunas y ha colaborado y discrepado con dos de los autores.')
F('warfel2014', 'ag', 'FDA (EE. UU.).', 'Institutos Nacionales de Salud de EE. UU. (NIH).', 'Declaran no tener conflictos de interés.')
F('kharbanda2014', 'mix', 'HealthPartners, Kaiser Permanente, Yale y los CDC (red Vaccine Safety Datalink).', 'CDC (EE. UU.).', 'Klein declara becas de GSK, Sanofi Pasteur, Pfizer, Merck y otros fabricantes; Cheetham, de Merck; Naleway, de GSK.')
F('donegan2014', 'ag', 'Agencia del Medicamento del Reino Unido (MHRA).', 'No consta.', 'Declaran no tener conflictos; trabajan en la MHRA.')
F('amirthalingam2014', 'ag', 'Public Health England y la MHRA.', 'Public Health England.', NOC)
F('wendorf2017', 'ag', 'Departamento de Salud Pública de California.', NOC, NOC)
F('schonberger2013', 'ag', 'Autoridad de Salud y Seguridad Alimentaria de Baviera (Alemania).', 'PubMed la marca como financiada por una entidad privada o por un gobierno que no es el de EE. UU., sin decir cuál.', NOC)
F('huiming2005', 'ind', 'Hospital universitario de Sichuan (China).', NOC, 'Ninguno conocido.')
F('mathie2015', 'mix', 'Asociación Homeopática Británica y otros investigadores en homeopatía.', NOC, 'Los tres autores investigan en homeopatía; formaron parte de un comité con dos empleados de Boiron, fabricante del Oscillococcinum.')


# ======================= NUEVOS TEMAS DE DEBATES =======================
DEB.append({
 'id': 'video',
 'h': 'El vídeo «Desmitificando la eficacia de las vacunas»: España en el siglo XX',
 'q': '¿Bajó la mortalidad de cada enfermedad antes de su vacuna? Gráfico a gráfico, con los datos del propio estudio.',
 'libroLab': 'Lo que dice el vídeo',
 'libro': [
  DT('El vídeo sostiene que «el mayor fraude de la historia de la medicina es el mito de las enfermedades infecciosas y de su erradicación a través de las vacunas». Su método: buscar el año en que empezó cada vacuna en España y mirar si después bajó la mortalidad de esa enfermedad en los gráficos del estudio «Análisis de la sanidad en España a lo largo del siglo XX», financiado por el Instituto de Salud Carlos III.', ['video', 'navarro2002']),
  DT('Concluye que la difteria, la tosferina, el sarampión y el tétanos ya casi no mataban cuando llegó su vacuna; que tras la vacuna de la disentería (1937) hubo un repunte de casos; que la mortalidad por hepatitis vírica se multiplicó por 8 tras la vacuna de la hepatitis B; que la polio sí bajó tras la vacuna de 1963, aunque «muchos médicos» lo atribuyen a que se dejó de usar el pesticida DDT; y que tras hacer obligatoria la vacuna de la viruela en Inglaterra «la mortalidad no hizo sino dispararse durante seis décadas». Recuerda que en España ninguna vacuna es obligatoria.', ['video']),
 ],
 'compLab': 'Comprobado gráfico a gráfico',
 'comp': [
  DT('Mortalidad: lo principal que dice el vídeo es cierto, y el informe lo confirma con cifras. En 1900 murieron en España 12.010 personas de sarampión, 8.489 de difteria y 4.750 de tosferina; en 1950, antes de la vacunación masiva, 862, 587 y 491: un 92 % menos. Y esas tres enfermedades eran una parte pequeña del total: en 1900 causaron el 4,7 % de las 536.716 muertes, mientras que las diarreas causaron 75.080 y la tuberculosis 36.566, sin vacuna eficaz. El propio informe atribuye los avances anteriores a 1946 en la mortalidad infantil por diarreas a «la mejora de las condiciones de vida higiénico-sociales», y la primera caída de la difteria al suero antidiftérico.', ['video', 'navarro2002']),
  DT('Muertes no es lo mismo que casos. El vídeo solo enseña gráficos de mortalidad, pero el informe también tiene tablas de casos declarados, y ahí se ve lo que el vídeo no cuenta. Sarampión: de 1944 a 1983 se declararon entre 60.000 y 304.000 casos al año, sin tendencia a bajar, mientras las muertes caían de 536 a 16. Es decir, lo que bajó fue la proporción de enfermos que morían: de casi 1 de cada 130 en 1945 a 1 de cada 4.500 en 1980, «todo ello sin tratamiento etiológico», como dice el informe. Los casos solo cayeron cuando se generalizó la vacuna: 304.350 en 1983, 21.650 en 1990 y 244 en 1999. En el gráfico de abajo están las dos medidas, año a año.', ['navarro2002']),
  DT('Difteria: el informe dice que la vacuna fue obligatoria desde 1943, pero hasta 1964 se pusieron entre 124.000 y 530.000 dosis al año, y en 1965 más de 1,5 millones. Las muertes ya habían bajado de 8.489 (1900) a 81 (1964), así que el vídeo tiene razón en que la vacuna no explica esa caída. Los casos, en cambio, eran 1.700 en 1964 y 248 en 1966, tras la campaña de 1965: un 85 % menos en dos años. El último caso se declaró en 1986.', ['video', 'navarro2002']),
  DT('Tosferina: las muertes cayeron de 4.750 en 1900 a 79 en 1964, antes de la vacuna, como dice el vídeo. De los casos, el informe no tiene datos entre 1945 y 1981, porque en esos años no era de declaración obligatoria: con estas tablas no se puede ver qué pasó con los contagios al llegar la vacuna. Lo que sí muestran es algo que el vídeo tampoco dice: en 1982-1986, con la vacuna en uso desde 1965, aún se declaraban entre 36.000 y 60.000 casos al año. Bajaron a 315 en 1998. La protección de esta vacuna dura poco, como se explica en el tema de la tosferina.', ['video', 'navarro2002']),
  DT('Polio: el vídeo reconoce que cayó tras la vacuna. Las tablas lo precisan: entre 1958 y 1962 se pusieron algunas dosis de vacuna inyectable (entre 200.000 y 900.000 al año, cifras aproximadas) y los casos siguieron entre 1.632 y 2.132 al año; en 1963, con la campaña de vacuna oral (4,2 millones de dosis), los casos pasaron de 1.954 a 195 en 1964 y 62 en 1965. La explicación del DDT no encaja con las fechas: en España se restringió para uso agrícola a partir de 1977 y no se prohibió en productos fitosanitarios hasta 1991, mucho después de la caída de la polio. El informe también recoge un riesgo de esa vacuna oral: el único caso de 1999 fue un caso «asociado a vacuna». Por eso, desde 2004, en España solo se usa la vacuna inactivada, que no lleva virus vivo.', ['navarro2002', 'najera2013', 'boe_ddt1991', 'aep33']),
  DT('Disentería: el informe no recoge ninguna vacunación contra la disentería: su tabla de vacunas de 1945 a 1990 no la incluye, y atribuye la caída de la mortalidad a los antibióticos de los años cincuenta. El «repunte» de casos que ve el vídeo tiene dos explicaciones en las propias tablas. De 1940 a 1943 solo se contaban los casos de las capitales de provincia (11 en 1943), y en 1944 se empezó a contar en toda España (852). Y el máximo, 10.482 casos en 1982, coincide con el cambio del sistema de declaración, que el gráfico marca como «Modificación EDO». Son cambios en la forma de contar, no efectos de una vacuna.', ['video', 'navarro2002']),
  DT('Fiebre amarilla: la transmiten mosquitos de zonas tropicales; según la OMS, 27 países de África y 13 de América Latina tienen alto riesgo de brotes. En España su vacuna es para viajeros. El informe aclara que el último brote en España fue en 1898 y que las muertes del siglo XX ocurrieron en el extranjero. Es cierto que la vacuna no influyó en su desaparición en España, pero nadie ha dicho lo contrario.', ['video', 'navarro2002', 'who_fa']),
  DT('Hepatitis vírica: el dato del vídeo es correcto. La mortalidad fue de unas 100 muertes al año desde 1951 hasta 1989 y llegó a 720 en 1997 (94 en 1987: casi 8 veces más). Pero la categoría incluye todas las hepatitis víricas, y el propio informe atribuye la subida, «posiblemente», al uso de drogas inyectables, en los mismos años en que el sida golpeaba a ese grupo (el 63 % de los casos de sida en España). El virus de la hepatitis C se identificó en 1989, y la hepatitis crónica tarda décadas en matar. La vacuna de la hepatitis B se puso a adolescentes desde 1991 en Cataluña y hacia 1996 en el resto de España, y a los bebés desde 2002: los vacunados no eran quienes morían. Además, la caída a cero al final del gráfico no es real: el informe no tiene datos de 1998 ni de 1999, y esas casillas vacías salen en el gráfico como cero. Lo que mide el efecto de la vacuna son las infecciones agudas por hepatitis B: en las comunidades que empezaron antes a vacunar a adolescentes hay hoy menos casos.', ['navarro2002', 'choo1989', 'aep29', 'dominguez2024']),
  DT('Tétanos: aquí el vídeo se equivoca con los datos del propio informe. Las muertes por tétanos bajaron a principios de siglo (882 en 1901, 485 en 1910), que el informe atribuye al suero antitetánico, y luego se estancaron: entre 350 y 600 al año durante 50 años, de 1910 a 1960. Solo volvieron a bajar cuando empezó la vacunación sistemática de niños y reclutas en los años sesenta: 292 en 1965, 108 en 1975, 36 en 1985 y 14 en 1997. Pueden haber influido otras cosas, como el menor trabajo en el campo y los cuidados intensivos, pero la vacuna no llegó cuando el tétanos ya estaba controlado. Como no se contagia entre personas, solo protege a quien se la pone: entre 1983 y 2023 se notificaron en España 1.222 casos y 439 muertes, y tres de cada cuatro casos no estaban vacunados o tenían la vacunación incompleta.', ['video', 'navarro2002', 'aep38']),
  DT('Viruela: el gráfico de Inglaterra y Gales que muestra el vídeo no es de muertes por viruela. Su pie dice «Total de muertes por viruela y otros efectos de la vacunación en Inglaterra y Gales entre 1859 y 1922», y su leyenda, «Muertes por la viruela de las vacas y otros efectos de la vacunación»: son muertes atribuidas a la propia vacuna, entre unas 5 y 65 al año según su escala. La viruela mataba muchas más: en la epidemia de 1871-1872 causó el 4,2 % de todas las muertes de Inglaterra y Gales, decenas de miles de personas. La ley que hizo obligatoria la vacuna es de 1853, no de 1855. En España, el informe que usa el vídeo muestra lo contrario de lo que el vídeo sugiere: la vacuna se hizo obligatoria en 1903 y se reforzó desde 1923, y las muertes pasaron de 6.497 en 1900 a 849 en 1925 y a 2 en 1929. Volvieron a subir con la guerra (977 en 1940) y el último brote, importado, fue en 1961.', ['video', 'medhist_viruela', 'navarro2002']),
  DT('Calendario: el vídeo dice que la vacuna de la hepatitis B se pone «a los cero meses, a los dos, a los cuatro y a los once». Según el calendario de 2026, a la mayoría de los bebés se les pone a los 2, 4 y 11 meses; la dosis al nacer es solo para hijos de madres con el virus o sin análisis. También dice que hoy se ponen «siete dosis» de tosferina: el calendario incluye 4 en la infancia (2, 4 y 11 meses y 6 años) y una a la madre en cada embarazo. Las de los 14 y los 65 años son de tétanos y difteria, sin tosferina.', ['video', 'calendario']),
 ],
 'otros': [
  DT('Lo que sí muestra el gráfico de la viruela es real: la vacuna de entonces, con virus vivo, causaba muertes, decenas al año en Inglaterra y Gales. Esos daños alimentaron los movimientos del siglo XIX contra la vacunación obligatoria, que cuenta «Desvaneciendo ilusiones».', ['video', 'desv']),
  DT('El informe no es neutral: dice que incluye la tabla de vacunaciones «para poner en evidencia la eficacia de las mismas». Pero no lo atribuye todo a las vacunas. Explica cada caída con su causa (suero antidiftérico, cloromicetina para la fiebre tifoidea, penicilina para la sífilis y la sepsis puerperal, DDT para el tifus, estreptomicina para la tuberculosis, condiciones de vida para las diarreas) y es crítico con dos vacunas: «la eficacia de la vacuna BCG sigue en discusión», y la de la gripe «no parece haber influido demasiado en la morbilidad, aunque sí en la mortalidad».', ['navarro2002']),
  DT('El informe tiene errores de copia, que conviene conocer antes de usar sus gráficos. Los casos de polio de 1949 a 1952 son idénticos a los de disentería de esos años, y los de tracoma de 1954 a 1961 coinciden casi exactamente con los de infección meningocócica. Algunas tasas no cuadran con las cifras absolutas: la de viruela de 1900 (3,5 por 100.000) debería ser unas diez veces mayor con 6.497 muertes. Aquí se usan las cifras absolutas.', ['navarro2002']),
  DT('Hoy en España ninguna vacuna es obligatoria, como dice el vídeo; según el informe, en el pasado sí lo fueron la de la viruela (desde 1903) y la de la difteria (desde 1943). Además, la Ley Orgánica 3/1986 permite a las autoridades sanitarias tomar medidas cuando hay un riesgo para la salud pública, y en 2010 un juzgado de Granada autorizó vacunar a 35 niños durante un brote de sarampión en el Albaicín (36 casos confirmados), cuyos padres se habían negado o no habían presentado la cartilla.', ['navarro2002', 'ley3_1986', 'granada2010']),
 ],
 'balance': 'Con el informe completo, el vídeo acierta en lo principal: la mortalidad por sarampión, difteria y tosferina cayó más de un 90 % antes de sus vacunas, por la mejora de la vida, el agua, la alimentación, los sueros y los antibióticos, y las vacunas no explican el gran descenso de la mortalidad del siglo XX en España. Pero el mismo informe desmiente buena parte de su conclusión. Los casos de sarampión, difteria y polio no bajaron hasta que se vacunó de forma masiva, y entonces cayeron en pocos años. Las muertes por tétanos llevaban 50 años estancadas y bajaron con la vacuna. El «repunte» de la disentería es un cambio en la forma de contar y no hubo vacunación contra ella. La subida de la hepatitis la atribuye el propio informe a las drogas inyectables, y la caída final del gráfico son años sin datos. En España, la vacuna obligatoria de la viruela no disparó las muertes: las hizo casi desaparecer en 1929. Y llamar «mito» a las enfermedades infecciosas lo contradicen las propias tablas, con decenas de miles de muertos al año a principios de siglo. Hay dos datos que sí apoyan una lectura crítica: la tosferina siguió causando decenas de miles de casos al año casi 20 años después de empezar a vacunar, y el último caso de polio de 1999 lo causó la propia vacuna oral.',
 'pend': ['Casos de tosferina en España entre 1945 y 1981: no era de declaración obligatoria y el informe no tiene datos. Faltan también los casos de polio de 1949-1952, que el informe copia por error de la tabla de disentería.'],
})

DEB.append({
 'id': 'responsabilidad',
 'h': 'Si una vacuna te daña, ¿quién responde?',
 'q': '¿Hay en España un fondo para indemnizar daños por vacunas? ¿Responden los fabricantes?',
 'libro': [
  DT('«Profiles of the Vaccine-Injured» explica que en EE. UU. una ley de 1986 protege a los fabricantes: quien sufre un daño por una vacuna infantil no puede demandar al fabricante sin pasar antes por un programa público de compensación, y en 2011 el Tribunal Supremo de EE. UU. cerró la vía de demandarlos por defectos de diseño. Las vacunas de la COVID-19 tienen otra ley y un programa aún más restrictivo. El libro sostiene que, sin riesgo de pagar daños, los fabricantes tienen menos motivos para hacer vacunas más seguras.', ['perfiles', 'ncvia1986', 'bruesewitz2011']),
 ],
 'comp': [
  DT('EE. UU., vacunas infantiles: a principios de 2026 se habían presentado al programa más de 29.400 reclamaciones desde 1988 y unas 12.600 se consideraron indemnizables. Hasta noviembre de 2026 ha pagado 5.652 millones de dólares. El propio programa advierte que cobrar no siempre significa que se haya probado que la vacuna causó el daño: muchos casos se cierran con un acuerdo.', ['vicp2026']),
  DT('EE. UU., COVID-19: el programa de contramedidas había recibido 14.129 reclamaciones por estas vacunas hasta el 1 de marzo de 2026, y solo había indemnizado 44.', ['cicp2026']),
  DT('España: no hay un fondo específico para indemnizar daños por vacunas. Cuando la vacuna no es defectuosa, la única vía es reclamar a la Administración por responsabilidad patrimonial. Así lo describe un libro jurídico sobre el tema, que propone crear un sistema público de compensación sin culpa como el de otros países.', ['aranzadi_danos']),
  DT('En enero de 2026, el Tribunal Supremo anuló la indemnización de 40.000 euros que un juzgado de Cáceres y el Tribunal Superior de Justicia de Extremadura habían concedido a una mujer que sufrió una trombosis tras la vacuna de Janssen contra la COVID-19. Para el Supremo, si no hubo mala praxis, la Administración no tiene que responder de todos los efectos adversos de una vacunación voluntaria.', ['sts61_2026']),
 ],
 'balance': 'Es cierto lo que plantea el libro sobre EE. UU.: los fabricantes de vacunas infantiles no responden directamente de los daños, y el programa de la COVID-19 casi no indemniza. En España la persona afectada está peor en un aspecto: no hay programa específico, y tras la sentencia del Supremo de 2026 es muy difícil cobrar si no se demuestra mala praxis. Quien sufre un daño grave por una vacuna recomendada, que no es obligatoria, puede quedarse sin compensación. No hemos encontrado datos que permitan comprobar si la falta de responsabilidad hace que las vacunas sean menos seguras.',
 'practico': 'Si sospechas una reacción, pide que se notifique al Sistema Español de Farmacovigilancia o notifícala tú en notificaram.es. Guarda los informes médicos y anota la marca y el lote de la vacuna (están en la cartilla). Sin esa documentación es casi imposible reclamar.',
})

DEB.append({
 'id': 'retiradas',
 'h': 'Riesgos graves que se descubrieron después de autorizar la vacuna',
 'q': '¿Ha habido vacunas retiradas o con efectos graves que los ensayos no detectaron?',
 'libroLab': 'Lo que plantean los críticos',
 'libro': [
  DT('«Profiles of the Vaccine-Injured» reúne casos en los que, según el libro, los riesgos se reconocieron tarde, como la narcolepsia tras la vacuna de la gripe pandémica Pandemrix o la miocarditis con las vacunas de ARNm. Sostiene que los ensayos previos a la autorización son demasiado pequeños o cortos para detectar efectos raros.', ['perfiles']),
 ],
 'comp': [
  DT('RotaShield (rotavirus, EE. UU.): se retiró en 1999. Un estudio de los CDC calculó 1 invaginación intestinal causada por la vacuna por cada 4.670 a 9.474 bebés vacunados; entre 3 y 14 días después de la primera dosis, el riesgo se multiplicaba por más de 20. Las vacunas actuales del rotavirus también pueden causarla, con menos frecuencia: según la ficha técnica de Rotarix, hasta en 6 de cada 100.000 bebés.', ['murphy2001', 'ft_rotarix']),
  DT('Pandemrix (gripe pandémica de 2009, con adyuvante AS03): en Finlandia, la narcolepsia infantil fue 12,7 veces más frecuente en los vacunados; 1 caso causado por la vacuna por cada 16.000 vacunados de 4 a 19 años. En Suecia, con 5,8 millones de personas, el riesgo se triplicó en menores de 20 años (4 casos más por cada 100.000 personas y año). La narcolepsia es una enfermedad crónica.', ['nohynek2012', 'persson2014']),
  DT('Dengvaxia (dengue, Sanofi): en los niños que nunca habían pasado el dengue, la vacuna aumentó las hospitalizaciones por dengue (3,06 % frente a 1,87 % en 5 años). Se descubrió en un reanálisis de los ensayos hecho después de comercializarla, con autores del propio fabricante.', ['sridhar2018']),
  DT('Lotes de Moderna contaminados (2021): Japón suspendió 1,63 millones de dosis al encontrar partículas de acero inoxidable en 39 viales. El origen estaba en la línea de producción de ROVI, en España. Moderna y Takeda concluyeron que no suponía un riesgo para la salud.', ['moderna2021']),
  DT('Virus respiratorio sincitial (VRS): en 2024 se detuvo un ensayo de Moderna con bebés de 5 a 8 meses: 5 infecciones graves por VRS en los vacunados frente a 1 en el grupo placebo. La FDA paralizó la inclusión de bebés en todos los ensayos de vacunas del VRS y recordó una vacuna de los años sesenta que hizo enfermar más gravemente a los niños vacunados.', ['cidrap_vrs2024']),
  DT('En los ensayos de Abrysvo (Pfizer), la vacuna del VRS para embarazadas, hubo más partos prematuros en las vacunadas (5,7 %) que con placebo (4,7 %). La FDA solo la autorizó entre las semanas 32 y 36 y exigió estudios para aclararlo. El calendario común de 2026 protege a los bebés con un anticuerpo, no con esta vacuna.', ['fda_abrysvo2023', 'calendario']),
 ],
 'balance': 'Es cierto: varias vacunas han tenido riesgos graves que solo se vieron después de autorizarlas y de vacunar a mucha gente, y en algún caso los afectados fueron niños sanos. Un efecto que aparece en 1 de cada 16.000 vacunados no se puede ver en un ensayo de unos miles de personas. Estos casos no prueban que otras vacunas tengan riesgos ocultos, pero sí que hay que buscarlos activamente tras la autorización y no darlos por descartados porque el ensayo no los vio.',
})

DEB.append({
 'id': 'perfiles',
 'h': 'Los lesionados por vacunas: «Profiles of the Vaccine-Injured»',
 'q': '¿Son raros los daños graves por vacunas? Lo que plantea el libro y lo que se puede comprobar.',
 'libro': [
  DT('El libro (Children\'s Health Defense, 2022, con prólogo de Robert F. Kennedy Jr.) cuenta nueve historias: niños con autismo o regresión tras vacunas infantiles; una bebé con apneas tras la vacuna de la hepatitis B al nacer; una adolescente del ensayo de Pfizer que quedó en silla de ruedas; un chico de 16 años que murió 5 días después de su primera dosis de Pfizer, y adultos con problemas neurológicos tras vacunas de viaje o de la COVID-19.', ['perfiles']),
  DT('Sostiene que los daños son frecuentes y no se cuentan: cita un proyecto financiado por el Gobierno de EE. UU. según el cual se notifica menos del 1 % de los efectos adversos. Incluye una tabla con unos 45 estudios que comparan a vacunados con no vacunados o encuentran efectos adversos.', ['perfiles']),
 ],
 'comp': [
  DT('La cifra del «menos del 1 %» es real: procede del informe final del proyecto ESP:VAERS (2011), que con un sistema automático detectó posibles reacciones en el 2,6 % de las vacunaciones, la mayoría leves. Lo explicamos en el tema «Efectos adversos que no se notifican».', ['lazarus2011']),
  DT('De los estudios de la tabla, varios son sólidos y sus hallazgos se han confirmado: la narcolepsia con Pandemrix, la invaginación intestinal con las vacunas del rotavirus o un pequeño aumento de la corioamnionitis (infección de las membranas que rodean al feto) con la vacuna de la tosferina en el embarazo: 6,1 % frente a 5,5 %, sin más partos prematuros. Otros son encuestas a familias que decidieron no vacunar o análisis de historias clínicas con fallos de método, como el de Hooker y Miller (2020), que explicamos en el tema de Florida.', ['nohynek2012', 'murphy2001', 'kharbanda2014', 'hooker2020']),
  DT('La adolescente del ensayo (Maddie de Garay): el artículo del ensayo de Pfizer con 2.260 chicos de 12 a 15 años dice que no hubo «efectos adversos graves relacionados con la vacuna». Quienes deciden si un efecto está «relacionado» son los investigadores del propio ensayo, pagado por el fabricante. Es una crítica razonable, aunque no demuestra la causa de su enfermedad.', ['frenck2021']),
  DT('La miocarditis tras las vacunas de ARNm, que el libro atribuye al chico de 16 años, está confirmada en varones jóvenes (ver el tema de la COVID-19). No hemos podido comprobar la autopsia de su caso.', ['karlstad2022']),
  DT('Los casos de autismo no se pueden comprobar uno a uno. Los grandes estudios de la triple vírica y del tiomersal no encuentran más autismo en los vacunados: lo explicamos en la pestaña Ingredientes (tiomersal) y en el tema del calendario.', ['hviid2019', 'taylor2014']),
 ],
 'balance': 'Las historias del libro son testimonios: muestran el sufrimiento real de esas familias y que existen reacciones graves, pero no permiten saber si la vacuna fue la causa en cada caso ni con qué frecuencia ocurre. El libro acierta en que la notificación voluntaria recoge una parte pequeña de los efectos adversos, en que varios riesgos graves se confirmaron después de autorizar las vacunas y en que la relación causal la juzga a menudo quien tiene interés. Pero mezcla, sin distinguirlos, estudios sólidos con encuestas sesgadas, y no presenta los estudios grandes que no encuentran los efectos que atribuye a las vacunas, como el autismo.',
})

DEB.append({
 'id': 'covid',
 'h': 'Las vacunas de la COVID-19: lo que se supo después',
 'q': 'Miocarditis, documentos de Pfizer, menstruación, esperma y embarazo: qué está confirmado y qué no.',
 'libro': [
  DT('«Profiles of the Vaccine-Injured» dedica buena parte del libro a estas vacunas. Cita un documento de Pfizer publicado por orden judicial con 42.086 notificaciones de efectos adversos y 1.223 muertes en los tres primeros meses de uso; la miocarditis en jóvenes; cambios en la menstruación; una bajada del esperma; un «82 %» de abortos en vacunadas; un artículo científico que pedía no vacunar a los niños, y la denuncia de Brook Jackson, que trabajó en un centro del ensayo de Pfizer (Ventavia) y denunció irregularidades.', ['perfiles', 'pfizer536']),
 ],
 'comp': [
  DT('El documento de Pfizer (informe 5.3.6, hasta el 28 de febrero de 2021) es real, pero no es de un ensayo clínico: recoge notificaciones espontáneas tras la autorización, sin comprobar si la vacuna fue la causa, y el número de dosis distribuidas aparece tachado. Sin ese dato no se puede calcular cuántas muertes hubo por dosis.', ['pfizer536']),
  DT('Miocarditis y pericarditis: confirmadas. En 23 millones de personas de los países nórdicos, en varones de 16 a 24 años hubo 5,6 casos de más por cada 100.000 tras la segunda dosis de Pfizer y 18,4 tras la de Moderna (1 de cada 5.400). La ficha técnica de Comirnaty la recoge como efecto «muy raro» (hasta 1 de cada 10.000), una frecuencia media que esconde que en chicos jóvenes es mayor.', ['karlstad2022', 'fichas']),
  DT('Un reanálisis de los ensayos de Pfizer y Moderna hecho por investigadores independientes encontró 12,5 efectos adversos graves «de especial interés» de más por cada 10.000 vacunados que con placebo. Por separado, el resultado de cada ensayo tiene un margen de error amplio. Los autores piden comparar riesgo y beneficio por grupos de edad y publicar los datos de cada participante.', ['fraiman2022']),
  DT('Menstruación: la ficha técnica de Comirnaty incluye la «hemorragia menstrual abundante» como efecto de frecuencia no conocida, y dice que la mayoría de los casos no parecen graves.', ['fichas']),
  DT('Esperma: en 37 donantes de semen, la concentración bajó un 15 % y los espermatozoides móviles un 22 % a los 75-125 días de la vacuna; después se recuperaron.', ['gat2022']),
  DT('El «82 % de abortos» sale de una tabla del NEJM de 2021 que mezclaba embarazos vacunados al principio y al final. La tabla era confusa y la revista publicó una corrección, pero el 82 % es un cálculo erróneo: solo cuenta embarazos que ya habían terminado antes de la semana 20, que casi por definición son pérdidas. Una carta posterior del mismo registro, con embarazos seguidos hasta la semana 20, no encontró más abortos de lo esperado.', ['shimabukuro2021', 'zauche2021']),
  DT('El artículo que pedía no vacunar a los niños (Kostoff y otros, 2021) fue retirado por la revista en 2022: según la nota de retirada, una revisión externa concluyó que interpretaba mal los datos de los CDC y mostraba sesgos.', ['kostoff2022']),
  DT('La denuncia de Brook Jackson se archivó: el Gobierno de EE. UU. pidió retirarla y en noviembre de 2026 el Tribunal de Apelaciones del Quinto Circuito confirmó que podía hacerlo. No llegó a celebrarse un juicio sobre si sus acusaciones eran ciertas.', ['jackson2026']),
 ],
 'otros': [
  DT('En el ensayo con adolescentes de 12 a 15 años hubo 16 casos de COVID-19 en el grupo placebo y ninguno en el vacunado; los efectos leves fueron muy frecuentes (dolor en el brazo en el 79-86 %, cansancio en el 60-66 %).', ['frenck2021']),
 ],
 'balance': 'Varias críticas a estas vacunas se han confirmado: la miocarditis en varones jóvenes, más con Moderna; la hemorragia menstrual abundante, y una bajada temporal del esperma. La frecuencia media de la ficha técnica no refleja el riesgo en los grupos más afectados. Otras afirmaciones del libro no se sostienen: el documento de Pfizer no permite calcular tasas, el «82 %» es un error de cálculo y el artículo de Kostoff fue retirado. El equilibrio entre riesgo y beneficio depende mucho de la edad y del sexo, como piden analizar los autores del reanálisis de los ensayos.',
})

DEB.append({
 'id': 'gripemayores',
 'h': '¿Reduce la vacuna de la gripe las muertes en los mayores?',
 'q': 'Los estudios que dicen que reduce a la mitad las muertes y los que no encuentran efecto.',
 'libroLab': 'Lo que plantean los críticos',
 'libro': [
  DT('«Profiles of the Vaccine-Injured» sostiene que no está demostrado que la vacuna de la gripe reduzca las muertes de los mayores, y cita estudios que no encuentran ese efecto.', ['perfiles']),
 ],
 'comp': [
  DT('En EE. UU., la vacunación de los mayores de 65 años pasó del 15-20 % antes de 1980 al 65 % en 2001, pero las muertes atribuibles a la gripe en ese grupo no bajaron. Los autores, de los Institutos Nacionales de Salud de EE. UU., concluyen que los estudios observacionales, que calculaban hasta un 50 % menos de muertes en invierno, «sobreestiman sustancialmente» el beneficio.', ['simonsen2005']),
  DT('Un estudio de 72.527 mayores encontró que los vacunados morían un 61 % menos que los no vacunados antes de que empezara la temporada de gripe, cuando la vacuna no puede tener efecto. Es el «sesgo del vacunado sano»: se vacunan más quienes están mejor de salud. Ese sesgo bastaba para explicar todo el beneficio aparente durante la temporada.', ['jackson2006']),
  DT('Un estudio de Inglaterra y Gales aprovechó que la vacuna se ofrece a partir de los 65 años: a esa edad la vacunación sube de golpe, pero las hospitalizaciones y las muertes no bajaron. Con 170 millones de episodios de atención y 7,6 millones de muertes, los autores dicen que sus resultados son lo bastante precisos para descartar los de muchos estudios anteriores.', ['anderson2020']),
 ],
 'balance': 'Los datos dan buena parte de razón a los críticos: los estudios que atribuyen a la vacuna de la gripe una gran reducción de las muertes de los mayores están inflados por el sesgo del vacunado sano, y los diseños que lo evitan no encuentran menos muertes. No significa que la vacuna no proteja de contagiarse en una temporada concreta, pero sí que su efecto sobre la mortalidad de los mayores es, como mucho, pequeño y no está demostrado. El calendario español la recomienda cada temporada a partir de los 60 años.',
})

DEB.append({
 'id': 'vph',
 'h': 'La vacuna del VPH: cómo se hicieron los ensayos',
 'q': '¿Se recogieron bien los daños? Lo que encontraron investigadores del Centro Cochrane Nórdico.',
 'libroLab': 'Lo que plantean los críticos',
 'libro': [
  DT('Tres investigadores del Centro Cochrane Nórdico (Jørgensen, Gøtzsche y Jefferson) criticaron en 2018 la revisión Cochrane de la vacuna del VPH: dijeron que estaba incompleta y que no tuvo en cuenta pruebas importantes de sesgo. Después hicieron su propia revisión con los informes completos de los ensayos que los fabricantes entregan a la Agencia Europea del Medicamento, mucho más detallados que los artículos publicados.', ['jorgensen2018', 'jorgensen2020']),
 ],
 'comp': [
  DT('Su revisión (24 informes, 95.670 participantes) encontró: todos los estudios con alto riesgo de sesgo; los efectos graves recogidos de forma incompleta en el 72 % de los participantes, y casi todos los del grupo de comparación (99 %) recibieron otra vacuna o un producto activo, no un placebo inerte. A los 4 años, la vacuna redujo las lesiones precancerosas por VPH (367 frente a 490) y los tratamientos por ellas. En un análisis exploratorio, aumentó los trastornos graves del sistema nervioso (72 frente a 46: 1 caso más por cada 1.325 vacunados) y los efectos adversos generales.', ['jorgensen2020']),
  DT('Una revisora independiente, en la misma revista, señala que los resultados neurológicos son la parte más débil: son análisis exploratorios, decididos después, y ningún efecto grave concreto aumentó de forma clara por sí solo.', ['bastian2020']),
  DT('La revisión Cochrane de 2018, basada en los artículos publicados, no encontró más efectos graves con la vacuna.', ['arbyn2018']),
 ],
 'balance': 'La crítica principal está bien fundada: los ensayos de la vacuna del VPH casi no usaron placebo inerte y recogieron de forma incompleta los efectos graves, así que no permiten descartar efectos raros. El aumento de trastornos neurológicos es una señal exploratoria, no una prueba. Los mismos datos muestran que la vacuna reduce las lesiones precancerosas. En España se pone 1 dosis a los 12 años; el cribado del cáncer de cuello de útero sigue siendo necesario.',
})

# Tosferina: completar el tema existente con lo que plantea «The Unvaccinated Child».
for _d in DEB:
    if _d['id'] == 'tosferina':
        _d.setdefault('otros', []).extend([
         DT('En babuinos, la vacuna acelular (la que se usa hoy) protegió de los síntomas graves pero no de la infección: los animales vacunados llevaban la bacteria tanto tiempo como los no vacunados y la contagiaban. Es un estudio de la FDA en animales.', ['warfel2014']),
         DT('«The Unvaccinated Child» dice que no hay investigación sobre los efectos en el feto de vacunar de tosferina en el embarazo. Sí la hay: en 20.074 embarazadas del Reino Unido no hubo más muertes fetales ni otros problemas, y en 123.494 embarazos de EE. UU. no hubo más partos prematuros, aunque sí algo más de corioamnionitis (6,1 % frente a 5,5 %). En Inglaterra, la vacuna en el embarazo evitó el 91 % de los casos en bebés de menos de 3 meses.', ['unvax', 'donegan2014', 'kharbanda2014', 'amirthalingam2014']),
         DT('En el brote de 2023-2024 en España hubo 13 muertes: 6 bebés de menos de 4 meses y 7 adultos de más de 70 años.', ['renave_tos2024']),
        ])

DEB.append({
 'id': 'infosarampion',
 'h': 'Infografía «7 evidencias sobre el sarampión que no quieren que sepas»',
 'q': '¿Se sostienen sus siete puntos? Los comprobamos uno a uno, con los datos de España.',
 'libroLab': 'Lo que dice la infografía',
 'libro': [
  DT('1. La mortalidad por sarampión había bajado más de un 99 % antes de la vacuna, que en España empezó en 1978. Lo muestra con un gráfico de España, hecho con datos del estudio del Instituto de Salud Carlos III, y con gráficos de otros diez países y ciudades.', ['infosar']),
  DT('2. Los estudios que dicen que las vacunas han salvado millones de vidas usan modelos y datos manipulados. Cita al Instituto de Medicina de EE. UU.: «El nº de infecciones prevenidas por la inmunización es en realidad bastante pequeño comparado con otras intervenciones higiénicas como el agua potable, alimentación, condiciones de vida».', ['infosar']),
  DT('3. La primera vacuna del sarampión se autorizó en España en 1965 y se retiró en 1969 por reacciones adversas graves, entre ellas encefalitis. La de 1975 entró en el calendario en 1978, pero se aceptó poco: ese año la cobertura no pasó del 4 %.', ['infosar']),
  DT('4. La vacuna se fabrica con células de fetos abortados (WI-38 y MRC-5) «y otros tóxicos». Enumera los ingredientes de ProQuad (sarampión, rubeola, paperas y varicela).', ['infosar']),
  DT('5. Cita a la doctora Theresa Deisher: el ADN fetal de las vacunas podría integrarse en el ADN del niño («mutagénesis insercional») o causar enfermedades autoinmunes. Muestra dos gráficos que relacionan el autismo con la triple vírica y la varicela, y remite a los testimonios de padres de los documentales «Vaxxed».', ['infosar']),
  DT('6. Pasar el sarampión protege de otras enfermedades: cita un estudio japonés (menos muertes cardiovasculares) y uno italiano (menos linfomas).', ['infosar']),
  DT('7. Se han exagerado sus peligros: en 1977, el año antes de la vacuna, murieron de sarampión 49 personas en España, frente a 1.004 por accidentes de tráfico, 2.994 por atragantamiento o 113.662 por tumores en 2021.', ['infosar']),
 ],
 'comp': [
  DT('1. Las muertes, cierto. Según el estudio del Instituto de Salud Carlos III, en 1901 murieron de sarampión 18.463 personas y en 1977, 49: un 99,7 % menos, antes de la vacuna. Pero la infografía solo enseña las muertes. Los casos declarados no bajaron: entre 93.000 y 182.000 al año en los años setenta, y 220.096 todavía en 1986. Bajaron cuando subió la vacunación, que llegó al 80 % en 1985 y pasó del 90 % en 1993: 21.650 casos en 1990 y 244 en 1999. El gráfico del tema del vídeo muestra las dos líneas.', ['navarro2002', 'aep_cronosar']),
  DT('Los gráficos de otros países no los hemos comprobado uno a uno. Un estudio clásico de EE. UU. muestra lo mismo para las muertes: bajaron mucho antes de la vacuna. Pero tampoco esos gráficos enseñan los casos.', ['mckinlay1977']),
  DT('2. La frase existe: está en un informe de 2002 del Instituto de Medicina sobre la aplicación de varias vacunas y las defensas. Pero el contexto es otro. El comité discutía la «hipótesis de la higiene», es decir, si al evitar infecciones las vacunas podían aumentar las alergias o las enfermedades autoinmunes. Dice que las vacunas evitan pocas infecciones comparadas con todas las que evitan el agua potable o la alimentación; no habla de cuántos casos o muertes de sarampión evita la vacuna. El mismo informe concluye que las pruebas favorecen rechazar que varias vacunas aumenten el riesgo de infecciones o de diabetes tipo 1. Sobre los «datos manipulados», la infografía no dice qué estudio ni qué dato: remite a un libro.', ['iom2002']),
  DT('3. En lo esencial, cierto. Según el Comité Asesor de Vacunas de la AEP, en 1965 se autorizó una vacuna de la cepa Beckenham 31; en 1968 se usó en una campaña en 11 provincias con niños de 9 a 24 meses, y en 1969 se suspendió «por su reactogenicidad», es decir, por las reacciones que causaba. La que entró en el calendario en 1978, a los 9 meses, era otra, de la cepa Schwarz.', ['aep_cronosar']),
  DT('4. Que se fabrican con esas células, cierto. Según las fichas oficiales, el virus de la rubeola de M-M-RVaxPro y ProQuad se produce en células WI-38; el de la varicela de ProQuad y el de la rubeola de Priorix, en células MRC-5. Son líneas celulares de dos fetos abortados en los años sesenta. La lista de ingredientes coincide con la ficha de ProQuad. Pero que sean «tóxicos» no está demostrado: son sales, azúcares, gelatina, un antibiótico en trazas y líquidos de cultivo. Los riesgos conocidos son las alergias, sobre todo a la gelatina y a la neomicina.', ['fichas', 'kelso1993']),
  DT('5. El estudio de Deisher existe (2015). Midió en un vial de la vacuna de la rubeola de MSD unos 142 nanogramos de ADN de cadena sencilla y 35 de doble cadena, en fragmentos de unos 215 pares de bases, y vio que unas células de laboratorio lo absorbían. No demostró que ese ADN se integre en el de ningún niño vacunado: la mutagénesis insercional y la autoinmunidad son hipótesis. Sus gráficos del autismo son ecológicos: comparan medias de países por año de nacimiento, no niños concretos. Un estudio que siguió uno a uno a 657.461 niños daneses no encontró más autismo en los vacunados con triple vírica. Los testimonios de «Vaxxed» son relatos de casos: no permiten saber si el autismo habría aparecido igual sin la vacuna.', ['deisher2015', 'hviid2019']),
  DT('6. Los dos estudios existen y dicen eso. En Japón, entre 103.836 adultos de 40 a 79 años, quienes recordaban haber pasado el sarampión y las paperas murieron menos de enfermedades cardiovasculares: entre un 17 y un 20 % menos. En Italia, los enfermos de linfoma habían pasado el sarampión con menos frecuencia que los demás. Los dos son observacionales y se basan en lo que cada persona recordaba de su infancia. Los autores italianos dicen que el efecto puede deberse a «alguna otra exposición temprana».', ['kubota2015', 'montella2006']),
  DT('Lo que no cuenta la infografía: el sarampión también debilita las defensas. En 77 niños no vacunados, la infección borró entre el 11 y el 73 % de los anticuerpos que tenían contra otras infecciones; no pasó en bebés vacunados con la triple vírica. Y en los países ricos, las muertes por otras infecciones subían y bajaban con los casos de sarampión de los dos o tres años anteriores.', ['mina2019', 'mina2015']),
  DT('7. La cifra de 1977 es correcta: 49 muertes. Pero ese año se declararon 129.337 casos, así que murió 1 de cada 2.600 casos declarados. Comparar ese total con las muertes de cáncer o de tráfico de 2021 mezcla cosas distintas. Para decidir importan el riesgo de quien se contagia y lo probable que es contagiarse, no el total de muertes del país.', ['navarro2002']),
 ],
 'otros': [
  DT('La propia vacuna puede causar una enfermedad parecida, aunque leve. Según su ficha oficial, la erupción (a veces de tipo sarampión) es frecuente: hasta 1 de cada 10 vacunados. En personas con las defensas muy bajas vacunadas por error, el virus de la vacuna ha causado encefalitis, neumonitis y muertes; por eso está contraindicada en ellas.', ['ft_mmrvaxpro']),
  DT('Ese virus de la vacuna no se contagia: una revisión de 773 artículos no encontró ningún caso confirmado de transmisión de un vacunado a otra persona. En los brotes, algunos casos sospechosos resultan ser reacciones a una vacuna reciente, y los laboratorios tienen pruebas para distinguirlos.', ['greenwood2016', 'roy2017']),
  DT('Hoy el riesgo de contagio en España es bajo: 401 casos confirmados en 2025 en un país de 49,1 millones de habitantes, 1 de cada 120.000. El Ministerio lo atribuye a la alta vacunación y avisa de que, para una persona no inmune en contacto con un caso, el riesgo es alto. De los casos de 2025, el 59 % no estaba vacunado, el 8 % tenía una dosis y el 11,5 % dos; del 21 % no constaba.', ['sanidad_sar2026', 'ine_censo2025']),
 ],
 'balance': 'La infografía acierta en tres cosas: las muertes por sarampión habían caído más de un 99 % antes de la vacuna; la primera vacuna se retiró en 1969 por sus reacciones; y varias vacunas se fabrican con líneas celulares de dos fetos abortados. También es cierto que la vacuna puede dar una erupción parecida al sarampión y que es peligrosa para quien tiene las defensas muy bajas. Lo demás no lo demuestra. Enseña las muertes pero no los casos, que siguieron por encima de los 100.000 al año casi todos los años hasta 1986. La cita del Instituto de Medicina está sacada de su contexto. El gráfico del autismo es una correlación entre países que el seguimiento de 657.461 niños no confirma. Y los estudios de «protección» son observacionales, mientras que otros muestran que el sarampión borra parte de las defensas.',
 'pend': ['No hemos podido leer el artículo de 1999 de la Revista Española de Salud Pública que cita la infografía, porque su web bloquea el acceso automático. Quedan sin comprobar los casos de encefalitis de la vacuna de 1965 y la cobertura del 4 % en 1978.',
          'Tampoco hemos leído el libro «Entender duele», al que remite el punto 2, ni comprobado las cifras de causas de muerte de 2021 del punto 7.'],
})

ORDEN_DEB = ['video', 'responsabilidad', 'notificacion', 'retiradas', 'placebo', 'causalidad', 'calendario', 'perfiles', 'covid',
             'henryford', 'florida', 'aluminiodk', 'simultaneas', 'gripemayores', 'vph', 'tosferina', 'sarampion', 'infosarampion',
             'epidemiologia', 'historia', 'contaminacion']
assert sorted(ORDEN_DEB) == sorted(d['id'] for d in DEB), sorted(d['id'] for d in DEB)
DEB.sort(key=lambda d: ORDEN_DEB.index(d['id']))


# ======================= PESTAÑA «SIN VACUNAR» =======================
def SV(id_, h, alarma, pruebas, libro, rb=None):
    return {'id': id_, 'h': h, 'alarma': alarma, 'pruebas': pruebas, 'libro': libro, 'rb': rb or id_}

SINV_INTRO = [
 DT('En España ninguna vacuna es obligatoria: vacunar, retrasar o no vacunar es una decisión de cada familia. En un brote, la Ley Orgánica 3/1986 permite a las autoridades tomar medidas excepcionales, como hizo un juzgado de Granada en 2010 con un brote de sarampión.', ['ley3_1986', 'granada2010']),
 DT('Si decides no vacunar o retrasar alguna vacuna, conviene saber reconocer cuándo una de estas enfermedades se complica y qué tratamientos funcionan. Lo resumimos enfermedad por enfermedad, con la OMS y el manual de la AEP como fuentes. También analizamos «The Unvaccinated Child» (2017), una guía de dos naturópatas para tratar en casa a niños sin vacunar: qué consejos tienen apoyo y cuáles pueden ser peligrosos.', ['unvax']),
]
SINV_LIBRO = [
 DT('El libro propone tratar en casa con plantas, aceites esenciales, homeopatía y suplementos, y sostiene que la mayoría de estas enfermedades «no amenazan la vida» si la salud de base es buena. Acierta en algunos puntos: aconseja no tratar en casa la meningitis, recomienda vitamina A en el sarampión y rehidratar en las diarreas. Pero en la difteria y el tétanos omite o deja en segundo plano los tratamientos que salvan vidas.', ['unvax']),
 DT('Vitamina A: el libro propone una «descarga» que sube de 5.000 UI cada 3 horas el primer día a 18.000 UI cada 3 horas el cuarto (hasta 144.000 UI al día) y baja en los 4 días siguientes. La OMS recomienda dos dosis, una al diagnóstico y otra al día siguiente, y fueron dos dosis en días seguidos (200.000 UI) las que redujeron las muertes en menores de 2 años en los ensayos. No hemos encontrado estudios de la pauta del libro, y la vitamina A en exceso es tóxica.', ['unvax', 'who_sar', 'huiming2005']),
 DT('Plata coloidal (en gárgaras y gotas): no hay pruebas de que sirva y puede teñir la piel de gris azulado, normalmente para siempre (argiria).', ['unvax', 'nccih_plata']),
 DT('Plantas con berberina, como el sello de oro (goldenseal), que el libro usa como antibacterianas: no se deben dar a bebés, porque pueden agravar la ictericia del recién nacido y causar daño cerebral (kernícterus).', ['unvax', 'nccih_berb']),
 DT('Homeopatía: el libro propone remedios homeopáticos incluso como «prevención» (por ejemplo, Diphtherinum o Variolinum). Para el más estudiado, el Oscillococcinum contra la gripe, una revisión Cochrane hecha por investigadores de homeopatía concluye que no hay pruebas suficientes de que sirva.', ['unvax', 'mathie2015']),
]
SINV = [
 SV('difteria', 'Difteria',
   [DT('Dolor de garganta con una membrana grisácea pegada en la garganta o la nariz, cuello hinchado, dificultad para respirar o tragar. Puede afectar al corazón y a los nervios. Sin el tratamiento adecuado mata a cerca del 30 % de los no vacunados, más a los niños pequeños.', ['who_dif'])],
   [DT('Antitoxina diftérica lo antes posible, junto con antibióticos, en el hospital y con aislamiento. Los contactos reciben antibióticos. La antitoxina es escasa en Europa: en 2015, para el niño de Olot que murió, hubo que conseguirla de Rusia.', ['who_dif', 'aep21', 'min_olot2015'])],
   [DT('El libro presenta como tratamiento convencional solo los antibióticos y no menciona la antitoxina. Propone ajo, plantas con berberina, lomatium, aceites esenciales, gárgaras de plata coloidal, yodo y homeopatía. Ninguno neutraliza la toxina, que es lo que mata. Es el capítulo más peligroso del libro.', ['unvax', 'who_dif'])]),
 SV('tetanos', 'Tétanos',
   [DT('Tras una herida, de 3 a 21 días después: dificultad para abrir la boca, espasmos musculares dolorosos (espalda, abdomen), dificultad para tragar, convulsiones. Es una urgencia médica.', ['who_tet'])],
   [DT('Hospital, inmunoglobulina antitetánica inmediata, limpieza a fondo de la herida, fármacos para los espasmos, antibióticos y vacunación. Pasar el tétanos no da inmunidad: se puede volver a coger. Ante una herida de riesgo, según el estado de vacunación, se pone también gammaglobulina antitetánica para prevenirlo.', ['who_tet', 'aep38'])],
   [DT('El libro reconoce el tratamiento convencional, pero propone cuidados en casa: agua oxigenada en la herida, plantas con berberina, magnesio y cataplasmas de llantén. Incluso con cuidados intensivos muere una parte importante de los enfermos. No es una enfermedad para tratar en casa.', ['unvax', 'aep38'])], rb='tetanos'),
 SV('tosferina', 'Tosferina',
   [DT('Accesos de tos que acaban en un «gallo» o en vómitos y duran semanas. En bebés pequeños puede empezar con pausas en la respiración (apneas) o coloración azulada, incluso sin tos: es una urgencia. Casi todas las hospitalizaciones y muertes son de menores de 3 meses.', ['aep39'])],
   [DT('Antibiótico pronto, que acorta el contagio, y hospital en los bebés pequeños. La vacunación de la madre en el embarazo es lo que más protege a los recién nacidos.', ['aep39', 'amirthalingam2014'])],
   [DT('El libro sostiene que, una vez establecida la tos, los antibióticos no están indicados. El manual de la AEP pide un diagnóstico precoz para dar «rápidamente» el antibiótico y evitar contagios. Lo que sí es cierto es lo que el libro dice sobre la vacuna: su protección dura poco (ver el tema de la tosferina en Análisis crítico).', ['unvax', 'aep39'])]),
 SV('sarampion', 'Sarampión',
   [DT('Fiebre, tos, mocos y ojos rojos; a los 3-5 días, manchas que empiezan en la cara. Las complicaciones son más frecuentes en menores de 5 años: neumonía, otitis, diarrea con deshidratación, encefalitis. Años después puede aparecer una encefalitis mortal (PEES): 1 de cada 1.367 niños que lo pasaron antes de los 5 años en California, y entre 1 de cada 1.700 y 1 de cada 3.300 en Alemania.', ['who_sar', 'wendorf2017', 'schonberger2013'])],
   [DT('No hay tratamiento específico: líquidos, alimentación y vigilar las complicaciones. A los menores de 5 años, dos dosis de vitamina A (una al diagnóstico y otra al día siguiente), que reducen las muertes en los más pequeños.', ['who_sar', 'huiming2005'])],
   [DT('El libro acierta al recomendar vitamina A, aunque con una pauta distinta y mucho más larga (ver arriba). Afirma que, tratado pronto con remedios naturales, el sarampión puede no llegar a dar manchas: no hemos encontrado ninguna prueba. Da para la PEES una frecuencia de 5-10 por millón, muy inferior a la de los estudios recientes.', ['unvax', 'wendorf2017'])]),
 SV('poliomielitis', 'Polio',
   [DT('Fiebre, cansancio, dolor de cabeza, vómitos, rigidez de cuello y dolor en las piernas; 1 de cada 200 infecciones produce una parálisis irreversible.', ['who_polio'])],
   [DT('No tiene cura; solo se puede prevenir.', ['who_polio'])],
   [DT('El libro menciona un hecho real: la vacuna oral puede causar casos de polio derivados de la vacuna, que hoy son la mayoría de los casos en el mundo. En España, desde 2004, solo se usa la vacuna inactivada, que no lleva virus vivo. Que tratar pronto con remedios naturales reduzca la parálisis no tiene base.', ['unvax', 'aep33', 'who_polio'])]),
 SV('meningitis', 'Meningitis y sepsis (Hib, neumococo, meningococo)',
   [DT('Fiebre, rigidez de nuca, vómitos, confusión, molestia con la luz. En menores de 1 año: decaimiento y dificultad para despertarse, irritabilidad, llanto débil, no querer comer, fontanela abultada. Unas manchas en la piel que no palidecen al presionarlas pueden indicar sepsis meningocócica: es una urgencia.', ['who_menin'])],
   [DT('Antibióticos en el hospital lo antes posible, sin esperar a los resultados. Puede dejar secuelas como sordera o problemas de aprendizaje. Los contactos de un caso de meningococo reciben antibióticos.', ['who_menin'])],
   [DT('El libro aconseja no tratar la meningitis en casa y acudir al médico: es su consejo más prudente. Aun así propone plantas y plata coloidal como complemento, sin pruebas de beneficio.', ['unvax', 'nccih_plata'])], rb='enfMeningococicaInvasiva'),
 SV('hepatitisB', 'Hepatitis B',
   [DT('En los bebés casi nunca da síntomas, pero cuanto más pequeño es quien se contagia, más fácil es que la infección se haga crónica: ocurre en el 90 % de los contagios en el parto.', ['aep29'])],
   [DT('Si la madre tiene el virus, la vacuna y la inmunoglobulina en las primeras 24 horas de vida evitan la mayoría de los contagios. Por eso conviene que toda embarazada se haga el análisis, aunque no piense vacunar a su bebé.', ['aep29', 'calendario'])],
   [DT('El libro dice que la hepatitis B «no es una enfermedad común de la primera infancia». Es cierto si la madre no tiene el virus, pero no menciona el riesgo de cronificación del bebé que se contagia al nacer.', ['unvax', 'aep29'])]),
 SV('rotavirus', 'Rotavirus y otras diarreas',
   [DT('Lo peligroso es la deshidratación. Signos graves: el niño está muy decaído o no se le puede despertar, tiene los ojos hundidos, no puede beber, o al pellizcar la piel tarda 2 segundos o más en volver. Hay que consultar también si hay sangre en las heces.', ['who_diarrea'])],
   [DT('Suero de rehidratación oral (agua limpia, sal y azúcar en la proporción adecuada) y suplementos de zinc durante 10 a 14 días.', ['who_diarrea'])],
   [DT('El libro recomienda una bebida casera de rehidratación, en línea con lo que hace la OMS. Su descripción de la enfermedad es contradictoria: dice que se infecta 1 de cada 20.000 niños y también que casi todos la pasan antes de los 5 años.', ['unvax', 'who_diarrea'])]),
 SV('varicela', 'Varicela',
   [DT('Suele ser leve, pero se complica en un 10 % de los casos, sobre todo con infecciones de la piel; en España causaba antes de la vacuna unas 1.000-1.500 hospitalizaciones al año.', ['aep41'])],
   [DT('Para la fiebre, paracetamol: el manual de la AEP desaconseja el ibuprofeno durante la varicela por el riesgo de infecciones graves de la piel, y la aspirina está contraindicada por el síndrome de Reye.', ['aep41'])],
   [DT('El libro propone plantas, lisina, aceites esenciales y homeopatía (incluido Variolinum como «profiláctico»). No hemos encontrado pruebas de que eviten complicaciones.', ['unvax'])]),
 SV('rubeola', 'Rubeola',
   [DT('En los niños suele ser leve. El peligro es para el feto: en una embarazada, sobre todo en las primeras semanas, puede causar aborto, muerte fetal o el síndrome de rubeola congénita (cataratas, sordera, malformaciones del corazón).', ['aep36'])],
   [DT('No hay tratamiento específico. Si una embarazada no inmune ha estado en contacto con un caso, debe consultar enseguida.', ['aep36'])],
   [DT('El libro no menciona el síndrome de rubeola congénita, que es la razón principal de esta vacuna: no vacunar a un niño puede exponer a embarazadas de su entorno.', ['unvax', 'aep36'])]),
 SV('parotiditis', 'Paperas',
   [DT('Hinchazón de las glándulas de debajo de las orejas. La complicación más frecuente fuera de ellas es la meningitis aséptica (5 %). En varones después de la pubertad, más del 25 % tiene inflamación del testículo; la esterilidad por esa causa es excepcional.', ['aep32'])],
   [DT('No hay tratamiento específico: reposo, analgésicos y vigilar las complicaciones.', ['aep32'])],
   [DT('El libro la describe como «raramente grave» y propone frotar las glándulas con yodo, sin pruebas de beneficio.', ['unvax'])]),
]
