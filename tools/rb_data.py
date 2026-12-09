# Contenido de la pestaña «Riesgo y beneficio» (enfermedades infantiles).
# Se ejecuta desde riesgos.py después de debates_data.py (usa ref(), R, PM y DT).
# Todas las cifras proceden de fuentes leídas el 8/12/2026: manual de la AEP,
# fichas técnicas de CIMA, notas descriptivas de la OMS y resúmenes de PubMed.

AEPU = 'https://vacunasaep.org/documentos/manual/cap-%d'
def aep(n, enf, fecha):
    ref('aep%d' % n, 'Comité Asesor de Vacunas e Inmunizaciones (CAV-AEP). %s. Manual de inmunizaciones en línea de la AEP, capítulo %d. Actualizado en %s.' % (enf, n, fecha), AEPU % n, 'Sociedad científica (España)')
aep(21, 'Difteria', 'agosto de 2026')
aep(27, 'Haemophilus influenzae tipo b', 'agosto de 2026')
aep(29, 'Hepatitis B', 'agosto de 2026')
aep(30, 'Meningococos', 'agosto de 2026')
aep(31, 'Neumococo', 'agosto de 2026')
aep(32, 'Parotiditis', 'agosto de 2026')
aep(33, 'Poliomielitis', 'agosto de 2026')
aep(35, 'Rotavirus', 'agosto de 2026')
aep(36, 'Rubeola', 'agosto de 2026')
aep(37, 'Sarampión', 'agosto de 2026')
aep(38, 'Tétanos', 'agosto de 2026')
aep(39, 'Tosferina', 'noviembre de 2026')
aep(41, 'Varicela', 'agosto de 2026')
aep(42, 'Virus del papiloma humano', 'agosto de 2026')
aep(43, 'Virus respiratorio sincitial', 'mayo de 2026')

WHO = 'https://www.who.int/es/news-room/fact-sheets/detail/%s'
ref('who_hepb', 'Organización Mundial de la Salud. Hepatitis B. Nota descriptiva, 28 de julio de 2026.', WHO % 'hepatitis-b', 'Organismo internacional (OMS)')
ref('who_rub', 'Organización Mundial de la Salud. Rubéola. Nota descriptiva, 15 de julio de 2026.', WHO % 'rubella', 'Organismo internacional (OMS)')
ref('who_sar', 'Organización Mundial de la Salud. Sarampión. Nota descriptiva, 27 de noviembre de 2026.', WHO % 'measles', 'Organismo internacional (OMS)')

ref('dipietrantonj2021', 'Di Pietrantonj C y otros, 2021. Vaccines for measles, mumps, rubella, and varicella in children. Cochrane Database Syst Rev.', PM % '34806766', 'Revisión sistemática Cochrane (138 estudios, 23,5 millones de participantes)')
ref('arbyn2018', 'Arbyn M y otros, 2018. Prophylactic vaccination against human papillomaviruses to prevent cervical cancer and its precursors. Cochrane Database Syst Rev.', PM % '29740819', 'Revisión sistemática Cochrane (26 ensayos, 73.428 participantes)')
ref('razzini2026', 'Razzini y otros, 2026. Impact of universal nirsevimab prophylaxis in infants on hospital and primary care outcomes across two respiratory syncytial virus seasons in Galicia, Spain (NIRSE-GAL). Lancet Infect Dis.', PM % '41539320', 'Estudio poblacional prospectivo (Galicia)')
ref('sumsuzzman2025', 'Sumsuzzman y otros, 2025. Real-world effectiveness of nirsevimab against respiratory syncytial virus disease in infants: a systematic review and meta-analysis. Lancet Child Adolesc Health.', PM % '40319903', 'Revisión sistemática con metaanálisis (32 estudios)')

FT = {
 'hexyon': ('Hexyon', 'https://cima.aemps.es/cima/dochtml/ft/113829006/FT_113829006.html'),
 'infanrixhexa': ('Infanrix hexa', 'https://cima.aemps.es/cima/dochtml/ft/00152005/FT_00152005.html'),
 'vaxelis': ('Vaxelis', 'https://cima.aemps.es/cima/dochtml/ft/1151079004/FT_1151079004.html'),
 'prevenar20': ('Prevenar 20', 'https://cima.aemps.es/cima/dochtml/ft/1211612002/FT_1211612002.html'),
 'bexsero': ('Bexsero', 'https://cima.aemps.es/cima/dochtml/ft/112812001/FT_112812001.html'),
 'rotarix': ('Rotarix', 'https://cima.aemps.es/cima/dochtml/ft/05330009/FT_05330009.html'),
 'priorix': ('Priorix', 'https://cima.aemps.es/cima/dochtml/ft/62314/FT_62314.html'),
 'mmrvaxpro': ('M-M-RVaxPro', 'https://cima.aemps.es/cima/dochtml/ft/06337011/FT_06337011.html'),
 'varivax': ('Varivax', 'https://cima.aemps.es/cima/dochtml/ft/65709/FT_65709.html'),
 'varilrix': ('Varilrix', 'https://cima.aemps.es/cima/dochtml/ft/61671/FT_61671.html'),
 'gardasil9': ('Gardasil 9', 'https://cima.aemps.es/cima/dochtml/ft/1151007002/FT_1151007002.html'),
 'beyfortus': ('Beyfortus', 'https://cima.aemps.es/cima/dochtml/ft/1221689001/FT_1221689001.html'),
 'engerixjunior': ('Engerix-B Junior', 'https://cima.aemps.es/cima/dochtml/ft/60652/FT_60652.html'),
}
for k, (n, u) in FT.items():
    ref('ft_' + k, 'Ficha técnica de %s, sección 4.8 (reacciones adversas). CIMA, AEMPS. Consultada el 8/12/2026.' % n, u, 'Ficha oficial (AEMPS)')
FT_SHORT = {'ft_' + k: 'Ficha técnica de ' + n for k, (n, u) in FT.items()}


def C(lado, a, b, t, r):
    """Punto del gráfico: «1 de cada a» (o entre 1 de cada a y 1 de cada b).
    b=None con abierto=True significa «1 de cada a o menos»."""
    for x in r:
        assert x in R, x
    return {'l': lado, 'a': a, 'b': b, 't': t, 'r': r}

def CV(texto, refs, deb=(), ing=()):
    d = DT(texto, refs)
    d['deb'] = list(deb); d['ing'] = list(ing)
    return d

ABIERTO = 0  # b=0: «o menos» (sin límite inferior conocido)

RB_INTRO = [
 DT('En cada enfermedad verás lo que puede pasar si te contagias, cómo está en España, qué consigue la vacuna, sus riesgos graves conocidos, las críticas y lo que dicen los datos sobre ellas, y en qué edades la pone el calendario. Cada cifra lleva su fuente y su fecha. Esta web no da un veredicto.', []),
 DT('Según el Comité Asesor de Vacunas de la AEP, una vacuna se autoriza cuando las agencias reguladoras (como la EMA o la FDA) revisan los estudios y hacen «una evaluación final del cociente beneficio/riesgo». Esos estudios los presenta el propio fabricante que pide la autorización. Aquí no reproducimos esa valoración oficial: ponemos los datos de un lado y de otro para que los compares tú.', ['aep3']),
 DT('Para quien decida no vacunar, la pestaña «Si no vacunas» explica las señales de alarma de cada enfermedad y qué tratamientos funcionan.', []),
]
RB_CAVEAT = 'Cómo leer el gráfico: el riesgo de la enfermedad es lo que puede pasar si te contagias; el de la vacuna es por dosis o por persona vacunada. No se pueden comparar directamente: falta la probabilidad de contagiarte, que depende de cuánto circule la enfermedad, de tu edad y de tu situación. La escala va de «1 de cada 1» (todos) a «1 de cada 10 millones»; cada marca es diez veces más rara que la anterior.'
RB_GENERAL = [
 CV('Hay críticas que afectan a todas las vacunas por igual: con qué se comparan en los ensayos, cuántos efectos adversos no se notifican, lo que aún no se sabe sobre algunos efectos, si se ha estudiado el calendario completo, el estudio de Henry Ford, el de Medicaid de Florida y poner varias vacunas el mismo día. Están explicadas en la pestaña Análisis crítico. Quién firma y quién paga cada estudio citado está en la pestaña Quién paga.', [], deb=['placebo', 'notificacion', 'causalidad', 'calendario', 'henryford', 'florida', 'simultaneas']),
]
RB_CIERRE = 'La decisión depende de tu situación: coméntala con tu médico, enfermera o farmacéutico.'

HEXA_R = [
 DT('La vacuna hexavalente (Hexyon, Infanrix hexa o Vaxelis) protege a la vez de seis enfermedades: difteria, tétanos, tosferina, polio, Haemophilus influenzae tipo b y hepatitis B. Por eso sus riesgos se repiten en esas seis fichas.', ['ft_hexyon']),
 DT('Ficha técnica de Hexyon: las convulsiones con o sin fiebre son raras (entre 1 de cada 1.000 y 1 de cada 10.000), la reacción anafiláctica es rara y los episodios de hipotonía-hiporrespuesta (el bebé se queda flácido y sin responder un rato) son muy raros (menos de 1 de cada 10.000).', ['ft_hexyon']),
 DT('Ficha técnica de Infanrix hexa: el «colapso o estado similar al shock (episodio hipotónico-hiporreactivo)» es raro y las convulsiones, muy raras. Añade que las notificaciones tras su comercialización sugieren un posible aumento del riesgo de convulsiones y de estos episodios cuando se pone junto con Prevenar 13. En Vaxelis ambos efectos figuran con frecuencia no conocida.', ['ft_infanrixhexa', 'ft_vaxelis']),
]
HEXA_C = [
 C('vac', 1000, 10000, 'Convulsiones tras la hexavalente (Hexyon: raras)', ['ft_hexyon']),
 C('vac', 10000, ABIERTO, 'Episodio de hipotonía-hiporrespuesta (Hexyon: muy raro)', ['ft_hexyon']),
]
HEXA_OF = DT('El calendario común 2026 del Ministerio de Sanidad incluye la hexavalente a los 2, 4 y 11 meses.', ['calendario'])
TV_R = [
 DT('Revisión Cochrane de 2021 (138 estudios): la triple vírica, sola o con la varicela, se asocia a convulsiones febriles. El riesgo atribuible a la vacuna se estima entre 1 de cada 1.700 y 1 de cada 1.150 dosis. Para comparar, la revisión recuerda que entre el 2 y el 4 % de los niños sanos tienen al menos una convulsión febril antes de los 5 años.', ['dipietrantonj2021']),
 DT('La misma revisión encuentra asociación con la púrpura trombocitopénica idiopática (bajada de plaquetas): alrededor de 1 caso por cada 40.000 dosis, y añade que el riesgo tras la infección natural es mayor.', ['dipietrantonj2021']),
 DT('No encuentra asociación con encefalitis o encefalopatía, autismo, retraso cognitivo, diabetes tipo 1, asma, leucemia ni esclerosis múltiple. Sobre la enfermedad inflamatoria intestinal dice que las pruebas son insuficientes para decidir. La meningitis aséptica se asocia a vacunas con las cepas de paperas Urabe y Leningrado-Zagreb, pero no a las de cepa Jeryl Lynn.', ['dipietrantonj2021']),
 DT('Ficha técnica de Priorix: se ha notificado encefalitis con una frecuencia inferior a 1 caso por cada 10 millones de dosis; las convulsiones febriles son raras.', ['ft_priorix']),
 DT('Con la vacuna tetravírica (sarampión, rubeola, paperas y varicela en una sola inyección), las convulsiones febriles son más frecuentes por debajo de los 2 años; por eso se recomienda poner la primera dosis por separado (triple vírica y varicela) en menores de 2 años.', ['aep36']),
]
TV_C = [
 C('vac', 1150, 1700, 'Convulsión febril por la triple vírica (por dosis)', ['dipietrantonj2021']),
 C('vac', 40000, 40000, 'Bajada de plaquetas (PTI) por la triple vírica (por dosis)', ['dipietrantonj2021']),
 C('vac', 10000000, ABIERTO, 'Encefalitis notificada tras Priorix (por dosis)', ['ft_priorix']),
]

# Fuentes que usan la ficha del sarampión y los temas de Análisis crítico
# (definidas aquí porque rb_data.py se ejecuta antes que critica_data.py).
ref('navarro2002', 'Navarro García R (dir.), 2002. Análisis de la sanidad en España a lo largo del siglo XX. Instituto de Salud Carlos III, Fondo de Investigaciones Sanitarias (proyecto 99/0208). Leído completo. Incluye 33 tablas de mortalidad (datos del INE, 1900-1997) y 34 de morbilidad (casos de declaración obligatoria, 1940-1999), y una tabla de las vacunas puestas cada año de 1945 a 1990.', 'https://repositorioinstitucional.ceu.es/handle/10637/2177', 'Informe de investigación (financiado por el ISCIII)')
ref('infosar', '«7 evidencias sobre el sarampión que no quieren que sepas». Infografía de 12 páginas en PDF, firmada por la cuenta @inma.fernandez.diaz, la web La voz de los padres y las cuentas @autismo_integral y @por_que_callar. Leída completa.', '', 'Infografía crítica con las vacunas')
ref('sanidad_sar2026', 'Ministerio de Sanidad, Centro de Coordinación de Alertas y Emergencias Sanitarias. Evaluación de riesgo: aumento de casos y brotes de sarampión a nivel global. Restablecimiento de la circulación de sarampión en España. 2.ª actualización, 6 de abril de 2026. Leído completo.', 'https://www.sanidad.gob.es/areas/alertasEmergenciasSanitarias/alertasActuales/sarampionyrubeola/docs/20260406_Sarampion_ERR_v2.pdf', 'Organismo oficial (España)')
ref('ine_censo2025', 'Instituto Nacional de Estadística. Censo Anual de Población 2025: 49.128.297 residentes en España a 1 de enero de 2025. Nota de prensa del 2 de diciembre de 2025.', 'https://www.ine.es/dyngs/Prensa/CensoVariables2025.htm', 'Organismo oficial (España)')
ref('aep_cronosar', 'Comité Asesor de Vacunas e Inmunizaciones (CAV-AEP). Sarampión (vacuna triple vírica): cronología de la vacunación en España, 1965-2024. Versión 6, mayo de 2024.', 'https://vacunasaep.org/sites/vacunasaep.org/files/sarampion-cronologia-vacunacion-espana-1965-2024-v6-may2024.pdf', 'Sociedad científica (España)')
ref('iom2002', 'Institute of Medicine (EE. UU.), 2002. Immunization Safety Review: Multiple Immunizations and Immune Dysfunction. National Academies Press. doi:10.17226/10306. Su web bloquea el acceso automático: el contexto de la frase citada se ha comprobado en el resumen del informe y en resultados de búsqueda, no en el texto completo.', 'https://doi.org/10.17226/10306', 'Informe de un comité científico (EE. UU.)')
ref('kubota2015', 'Kubota Y, Iso H, Tamakoshi A, 2015. Association of measles and mumps with cardiovascular disease: The Japan Collaborative Cohort (JACC) study. Atherosclerosis.', PM % '26122188', 'Estudio de cohortes (103.836 adultos, Japón)')
ref('montella2006', 'Montella M y otros, 2006. Do childhood diseases affect NHL and HL risk? A case-control study from northern and southern Italy. Leuk Res.', PM % '16406019', 'Estudio de casos y controles (Italia)')
ref('mina2015', 'Mina MJ y otros, 2015. Long-term measles-induced immunomodulation increases overall childhood infectious disease mortality. Science.', PM % '25954009', 'Análisis de datos de población (países ricos)')
ref('mina2019', 'Mina MJ y otros, 2019. Measles virus infection diminishes preexisting antibodies that offer protection from other pathogens. Science.', PM % '31672891', 'Estudio de laboratorio (77 niños no vacunados y macacos)')
ref('greenwood2016', 'Greenwood KP y otros, 2016. A systematic review of human-to-human transmission of measles vaccine virus. Vaccine.', PM % '27083423', 'Revisión sistemática (773 artículos)')
ref('roy2017', 'Roy F y otros, 2017. Rapid identification of measles virus vaccine genotype by real-time PCR. J Clin Microbiol.', PM % '27852670', 'Estudio de laboratorio (Canadá, EE. UU. y Alemania)')

RB = []

RB.append({'id': 'difteria', 'h': 'Difteria',
 'enf': [
  DT('La mortalidad de la difteria no tratada oscila hoy entre el 5 y el 10 %, pero puede llegar a casi el 30 %, y es más alta en menores de 5 años.', ['aep21']),
 ],
 'esp': [
  DT('En 2015, tras casi 30 años sin casos de difteria respiratoria en España, murió un niño de 6 años que no estaba vacunado.', ['aep21']),
  DT('En la Unión Europea se notificaron 320 casos en 2022 (la mayoría de difteria cutánea), frente a una media de 27 al año entre 2016 y 2021, y 169 en 2023.', ['aep21']),
  DT('Más del 95 % de los niños en España tienen 3 o más dosis, pero a partir de los 30 años baja el porcentaje con anticuerpos protectores: entre los 40 y los 70 años solo lo tienen el 30-40 %.', ['aep21']),
 ],
 'logra': [
  DT('Los estudios de casos y controles muestran una eficacia superior al 85 %. Con tres o más dosis, el 95,5 % de los vacunados tiene anticuerpos protectores, y el 98,4 % tras las cinco dosis. Protege de la enfermedad grave, pero no de llevar la bacteria en la nariz y la garganta.', ['aep21']),
 ],
 'riesgo': [DT('Las reacciones anafilácticas inmediatas son excepcionales: de 0,65 a 3 casos por millón de dosis.', ['aep21'])] + HEXA_R,
 'cmp': [
  C('enf', 10, 20, 'Muerte si se contagia y no se trata (5-10 %)', ['aep21']),
 ] + HEXA_C + [
  C('vac', 333000, 1540000, 'Anafilaxia (0,65 a 3 por millón de dosis)', ['aep21']),
 ],
 'crit': [
  CV('Los libros críticos sostienen que la mortalidad por infecciones bajó sobre todo antes de las vacunas. «Tortugas hasta el final» reconoce que la difteria, la tosferina y el sarampión bajaron considerablemente gracias a las vacunas.', ['desv', 'tortugas'], deb=['historia'], ing=['aluminio']),
 ],
 'cal': [HEXA_OF],
 'pend': ['Número de casos de difteria en España en los últimos años: el manual de la AEP remite a una tabla de la RENAVE (2014-2024) que no está en el texto.'],
})

RB.append({'id': 'tetanos', 'h': 'Tétanos',
 'enf': [
  DT('Incluso con tratamiento en cuidados intensivos, el tétanos mata a entre el 10 y el 50 % de los enfermos; en los recién nacidos la mortalidad llega al 90 %, y también es peor en los ancianos.', ['aep38']),
  DT('No se transmite de persona a persona: las esporas de la bacteria están en el suelo y entran por heridas.', ['aep38']),
 ],
 'esp': [
  DT('Según el Centro Nacional de Epidemiología, entre 1983 y 2023 se notificaron en España 1.222 casos y 439 muertes. El manual de la AEP lo resume así: «El 74,6 % de los casos no estaba vacunado o tenía vacunación incompleta (24,6 %)».', ['aep38']),
 ],
 'logra': [
  DT('La efectividad es prácticamente del 100 %, y los casos en personas vacunadas son excepcionales.', ['aep38']),
 ],
 'riesgo': [
  DT('Se ha notificado neuritis braquial (dolor y debilidad en el hombro y el brazo) tras vacunas con toxoide tetánico. Haber tenido un síndrome de Guillain-Barré en las 6 semanas siguientes a una dosis es una precaución para la siguiente.', ['aep38']),
 ] + HEXA_R,
 'cmp': [
  C('enf', 2, 10, 'Muerte si enferma, aun con tratamiento (10-50 %)', ['aep38']),
 ] + HEXA_C,
 'crit': [
  CV('No hemos encontrado críticas específicas al tétanos en los libros; aplican las generales y las del aluminio como adyuvante.', [], ing=['aluminio']),
 ],
 'cal': [HEXA_OF, DT('El calendario incluye además recuerdos a los 6 y 14 años y una dosis hacia los 65 años.', ['calendario'])],
 'pend': [],
})

RB.append({'id': 'tosferina', 'h': 'Tosferina',
 'enf': [
  DT('La mortalidad se concentra en los menores de 3 meses: alrededor del 1 % en menores de 2 meses y del 0,5 % en lactantes mayores.', ['aep39']),
  DT('Entre 2005 y 2020 hubo en España 10.281 hospitalizaciones por tosferina, el 82,7 % en menores de 3 meses, y 56 muertes, todas en lactantes menores de tres meses.', ['aep39']),
 ],
 'esp': [
  DT('En 2024 se declararon en España 31.156 casos (64,1 por 100.000 habitantes), frente a 2.754 en 2023 (5,4 por 100.000).', ['aep39']),
 ],
 'logra': [
  DT('La eficacia de las vacunas acelulares actuales se estima en el 85 % para los cuadros típicos y en el 71-78 % para las formas leves.', ['aep39']),
  DT('Vacunar a la embarazada reduce la hospitalización por tosferina en un 75-88 % en bebés menores de 2 meses (registro europeo PERTINENT). Un estudio español de 2020 halló una eficacia del 65 % frente a la enfermedad leve y del 71 % frente a la grave con hospitalización en menores de 3 meses.', ['aep39']),
  DT('La protección de la vacuna acelular baja con los años: un metaanálisis calculó que la probabilidad de tosferina aumenta un 33 % por cada año desde la última dosis (ver Análisis crítico).', ['mcgirr2015']),
 ],
 'riesgo': HEXA_R + [
  DT('En el embarazo se usa la dTpa. Una revisión sistemática de 22 estudios vio más fiebre y más diagnósticos de corioamnionitis (infección de las membranas) en las vacunadas, pero no más partos prematuros ni ingresos en cuidados intensivos neonatales; la calidad de la evidencia iba de moderada a muy baja.', ['vygen2020']),
 ],
 'cmp': [
  C('enf', 100, 100, 'Muerte de un bebé menor de 2 meses que enferma (≈1 %)', ['aep39']),
  C('enf', 200, 200, 'Muerte de un lactante mayor que enferma (≈0,5 %)', ['aep39']),
 ] + HEXA_C,
 'crit': [
  CV('«Desvaneciendo ilusiones» sostiene que la inmunidad de la vacuna no es permanente y que hay brotes en niños bien vacunados. Los estudios médicos confirman que la protección de la vacuna acelular se pierde en pocos años; la discrepancia está en qué hacer.', ['desv', 'klein2012', 'mcgirr2015'], deb=['tosferina', 'historia']),
 ],
 'cal': [HEXA_OF, DT('El calendario 2026 incluye una dosis de dTpa en cada embarazo, preferentemente en las semanas 27 o 28, y un recuerdo a los 6 años.', ['calendario'])],
 'pend': [],
})

RB.append({'id': 'poliomielitis', 'h': 'Poliomielitis',
 'enf': [
  DT('Alrededor del 70 % de las infecciones no dan síntomas; entre el 1 y el 5 % producen meningitis aséptica y alrededor del 0,5 % acaban en parálisis.', ['aep33']),
  DT('De los que quedan paralizados mueren entre el 2 y el 5 % de los niños y el 15-30 % de los adultos; si se afecta el tronco del encéfalo (polio bulbar), entre el 25 y el 75 %.', ['aep33']),
 ],
 'esp': [
  DT('En 1989 se declararon los últimos dos casos en España: uno importado y otro probablemente asociado a la antigua vacuna oral de virus vivos. Desde 2004 solo se usa la vacuna inactivada.', ['aep33']),
 ],
 'logra': [
  DT('Tras 3 dosis de la vacuna inactivada, la seroconversión es cercana al 100 % frente a los 3 tipos de poliovirus.', ['aep33']),
 ],
 'riesgo': [
  DT('Puede dar reacciones locales y generales (fiebre, menos apetito), pero no se han comunicado efectos adversos graves relacionados con el componente de la polio.', ['aep33']),
 ] + HEXA_R,
 'cmp': [
  C('enf', 200, 200, 'Parálisis si se infecta (≈0,5 % de las infecciones)', ['aep33']),
 ] + HEXA_C,
 'crit': [
  CV('«Desvaneciendo ilusiones» recuerda que el virus de mono SV40 contaminó vacunas de la polio fabricadas hace décadas en células de riñón de mono. La contaminación está reconocida; no se ha demostrado que causara enfermedad en personas.', ['desv', 'shah2007'], deb=['contaminacion', 'historia']),
 ],
 'cal': [HEXA_OF, DT('Y un recuerdo con DTPa/VPI a los 6 años.', ['calendario'])],
 'pend': [],
})

RB.append({'id': 'haemophilusB', 'h': 'Haemophilus influenzae tipo b (Hib)',
 'enf': [
  DT('La meningitis por Hib mata a alrededor del 5-10 % de los enfermos y deja secuelas (sordera, parálisis cerebral, epilepsia) en una parte importante de los supervivientes.', ['aep27']),
 ],
 'esp': [
  DT('Antes de la vacuna, en España había entre 8,4 y 26 casos de enfermedad invasora por 100.000 niños menores de 5 años.', ['aep27']),
  DT('En 2023 se registraron 674 casos de enfermedad invasora por H. influenzae de cualquier tipo (1,39 por 100.000), la cifra más alta en 9 años, y 382 en 2024. Estas cifras incluyen tipos que la vacuna no cubre.', ['aep27']),
 ],
 'logra': [
  DT('Más del 95 % de los niños vacunados desde los 2 meses alcanza anticuerpos protectores a corto plazo y más del 90 %, a largo plazo.', ['aep27']),
 ],
 'riesgo': [
  DT('Las reacciones adversas son poco comunes: reacciones en el lugar de la inyección en el 5-30 %, que se pasan en 12-24 horas; fiebre o irritabilidad son infrecuentes.', ['aep27']),
 ] + HEXA_R,
 'cmp': [
  C('enf', 10, 20, 'Muerte por meningitis por Hib (5-10 %)', ['aep27']),
 ] + HEXA_C,
 'crit': [
  CV('No hemos encontrado críticas específicas al Hib en los libros; aplican las generales y las del aluminio como adyuvante.', [], ing=['aluminio']),
 ],
 'cal': [HEXA_OF],
 'pend': ['Casos de Hib (solo tipo b) en niños españoles en 2024: el manual da el total de H. influenzae de todos los tipos.'],
})

RB.append({'id': 'hepatitisB', 'h': 'Hepatitis B',
 'enf': [
  DT('Cuando la infección ocurre en la edad adulta se cronifica en menos del 5 % de los casos; en lactantes y en la primera infancia, en cerca del 95 %.', ['who_hepb', 'aep29']),
  DT('La hepatitis crónica puede llevar a cirrosis y cáncer de hígado, que pueden ser mortales. La forma aguda es fulminante en el 1-2 % de los casos.', ['who_hepb', 'aep29']),
  DT('En el mundo, unos 240 millones de personas tenían infección crónica en 2024, y la hepatitis B causó unos 1,1 millones de muertes ese año.', ['who_hepb']),
 ],
 'esp': [
  DT('Los casos de hepatitis B aguda han bajado de 968 en 2008 a 369 en 2023 (0,50 por 100.000); el 76,4 % fueron hombres y la mediana de edad, 48 años.', ['aep29']),
 ],
 'logra': [
  DT('El manual de la AEP la describe como «muy efectiva en la prevención de la enfermedad». Según la OMS, la proporción de niños menores de 5 años con infección crónica bajó de alrededor del 5 % antes de la vacunación a algo menos del 1 % en 2019.', ['aep29', 'who_hepb']),
 ],
 'riesgo': [
  DT('No hay asociación entre esta vacuna y la esclerosis múltiple, ni con el síndrome de Guillain-Barré o las convulsiones, según los estudios previos a su autorización y los de farmacovigilancia.', ['aep29']),
  DT('La ficha técnica de Engerix-B Junior lista efectos notificados tras su comercialización (anafilaxia, encefalitis, convulsiones, neuritis, entre otros) con frecuencia «desconocida (no se puede estimar a partir de los datos disponibles)».', ['ft_engerixjunior']),
 ] + HEXA_R,
 'cmp': [
  C('enf', 1.05, 1.05, 'Infección crónica si se contagia un recién nacido (≈95 %)', ['aep29', 'who_hepb']),
  C('enf', 50, 100, 'Hepatitis fulminante (1-2 % de los casos agudos)', ['aep29']),
 ] + HEXA_C,
 'crit': [
  CV('Aplican las críticas generales y las del aluminio como adyuvante.', [], ing=['aluminio']),
  CV('Un estudio de 2026 con datos de Medicaid de Florida asocia la vacuna de la hepatitis B combinada con la triple vírica con más diagnósticos de autismo. Sus autores lo llaman «sugerente, no definitivo»; solo hemos podido leer el resumen.', ['mitteldorf2026'], deb=['florida']),
 ],
 'cal': [HEXA_OF],
 'pend': [],
})

RB.append({'id': 'enfNeumococicaInvasiva', 'h': 'Neumococo',
 'enf': [
  DT('En 2021 las infecciones por neumococo causaron casi 180.000 muertes en el mundo en menores de 20 años, sobre todo en menores de 5. En los países ricos, la mortalidad infantil por neumococo se debe casi siempre a la meningitis.', ['aep31']),
 ],
 'esp': [
  DT('En 2024 hubo en España 634 casos de enfermedad neumocócica invasora. En niños y adolescentes (0-14 años) los serotipos más frecuentes fueron el 3 (56 casos), 24F (36), 15A (27), 10A (21) y 8 (18).', ['aep31']),
 ],
 'logra': [
  DT('Las vacunas conjugadas han mostrado una efectividad excelente frente a la enfermedad invasora por los serotipos que incluyen. Frente al serotipo 3 es menor: 63-72 % con la VNC13. Algunos estudios muestran una reducción del 40 % de la neumonía neumocócica y del 60 % de las muertes asociadas a neumonía.', ['aep31']),
 ],
 'riesgo': [
  DT('Ficha técnica de Prevenar 20: en niños de 6 semanas a menos de 5 años, las convulsiones (incluidas las febriles) son poco frecuentes (entre 1 de cada 100 y 1 de cada 1.000). Los datos de los ensayos en lactantes reflejan que se puso junto a otras vacunas del calendario.', ['ft_prevenar20']),
  DT('El perfil de seguridad es similar entre las distintas vacunas conjugadas.', ['aep31']),
 ],
 'cmp': [
  C('vac', 100, 1000, 'Convulsiones con Prevenar 20 en menores de 5 años (poco frecuentes)', ['ft_prevenar20']),
 ],
 'crit': [
  CV('Aplican las críticas generales, la de varias vacunas el mismo día (la fiebre aumenta al poner la hexavalente con Prevenar) y las del aluminio como adyuvante.', [], deb=['simultaneas'], ing=['aluminio']),
 ],
 'cal': [DT('El calendario común 2026 incluye la vacuna conjugada frente al neumococo a los 2, 4 y 11 meses.', ['calendario'])],
 'pend': ['Mortalidad de la enfermedad neumocócica invasora en niños en España (letalidad «1 de cada X»): no la hemos encontrado en el manual de la AEP. Por eso el gráfico no tiene dato de la enfermedad.'],
})

RB.append({'id': 'enfMeningococicaInvasiva', 'h': 'Meningococo (B, C, ACWY)',
 'enf': [
  DT('La enfermedad meningocócica invasora mata de media a alrededor del 10 % de los enfermos (más en la sepsis que en la meningitis) y deja secuelas graves permanentes, como amputaciones, en el 10-30 % de los supervivientes.', ['aep30']),
  DT('Más del 95 % de los enfermos estaban sanos y sin factores de riesgo conocidos; puede matar en pocas horas.', ['aep30']),
 ],
 'esp': [
  DT('En 2025 se confirmaron 369 casos en España (0,76 por 100.000), más que en 2024 (0,68 por 100.000). El manual da dos cifras distintas para 2024: 331 y 336 casos.', ['aep30']),
 ],
 'logra': [
  DT('La vacuna del meningococo C, introducida en España en 2000, redujo la incidencia hasta un 95 % respecto a la última temporada antes de vacunar.', ['aep30']),
  DT('Frente al meningococo B, en programas infantiles de Reino Unido, Italia, Portugal, Australia del Sur y España se han estimado efectividades de aproximadamente el 70-95 %.', ['aep30']),
 ],
 'riesgo': [
  DT('Ficha técnica de Bexsero (meningococo B) en niños hasta 10 años: las convulsiones (incluidas las febriles) son poco frecuentes; el síndrome de Kawasaki, raro; y las reacciones alérgicas, incluida la anafilaxia, de frecuencia no conocida.', ['ft_bexsero']),
  DT('La fiebre fue más frecuente cuando Bexsero se puso junto con las vacunas del calendario (61 %) que sola (38 %). En un estudio en Reino Unido tras 3 millones de dosis en menores de 18 meses se registraron 55 convulsiones, 3 casos de Kawasaki y 3 muertes súbitas en los 3 días siguientes a la vacunación; ninguno superó la incidencia esperada sin vacuna, y los autores concluyen que se confirma la seguridad.', ['aep30']),
 ],
 'cmp': [
  C('enf', 10, 10, 'Muerte si enferma (≈10 %)', ['aep30']),
  C('enf', 3, 10, 'Secuelas graves en los supervivientes (10-30 %)', ['aep30']),
  C('vac', 100, 1000, 'Convulsiones con Bexsero (poco frecuentes)', ['ft_bexsero']),
  C('vac', 1000, 10000, 'Síndrome de Kawasaki con Bexsero (raro)', ['ft_bexsero']),
 ],
 'crit': [
  CV('Aplican las críticas generales, en especial la de varias vacunas el mismo día: la fiebre aumenta al combinar el meningococo B con las demás.', [], deb=['simultaneas']),
  CV('Su inclusión no se decidió por coste-efectividad: la Comisión de Salud Pública concluyó en 2022, en su análisis para España, que vacunar frente al meningococo B no era coste-efectivo al precio de la vacuna, y la recomendó por la gravedad de la enfermedad, la demanda social y la equidad.', ['aep30']),
 ],
 'cal': [
  DT('El calendario común 2026 incluye el meningococo B a los 2, 4 y 12 meses, el C a los 4 y 12 meses y el ACWY a los 12 años.', ['calendario']),
 ],
 'pend': [],
})

RB.append({'id': 'rotavirus', 'h': 'Rotavirus',
 'enf': [
  DT('Causa gastroenteritis aguda. En Europa provoca entre 75.000 y 150.000 hospitalizaciones y hasta 600.000 visitas médicas al año. En el mundo aún causa unas 200.000 muertes al año.', ['aep35']),
 ],
 'esp': [
  DT('Las vacunas frente al rotavirus han mostrado en España una efectividad de entre el 83 y el 96 %. La Comisión de Salud Pública aprobó en 2024 incluirla en el calendario de toda España.', ['aep35']),
 ],
 'logra': [
  DT('En el gran ensayo de Rotarix (63.225 bebés), la protección frente a la gastroenteritis grave y la hospitalización fue del 85 %. En un ensayo en 6 países europeos, incluida España, la protección en el segundo año fue del 72 % frente a cualquier gastroenteritis por rotavirus, del 86 % frente a la grave y del 92 % frente a la hospitalización.', ['aep35']),
 ],
 'riesgo': [
  DT('Puede causar invaginación intestinal (un trozo de intestino se mete dentro de otro; se trata en el hospital): de 1 a 5 casos por cada 100.000 vacunados según el manual de la AEP.', ['aep35']),
  DT('Ficha técnica de Rotarix: hasta 6 casos adicionales por cada 100.000 lactantes, sobre una incidencia habitual de 25 a 101 por 100.000 lactantes al año, sobre todo en los 7 días siguientes a la vacunación.', ['ft_rotarix']),
 ],
 'balance': [
  DT('La AEP hace la cuenta para España, con 350.000 nacimientos al año: la vacunación supondría de 4 a 16 invaginaciones al año, frente a 4.122 hospitalizaciones y 13.200 visitas a urgencias evitadas. Esta comparación sí es directa: ambas cifras son para los mismos niños y el mismo año.', ['aep35']),
 ],
 'cmp': [
  C('vac', 16700, 16700, 'Invaginación intestinal (Rotarix: hasta 6 por 100.000)', ['ft_rotarix']),
  C('vac', 20000, 100000, 'Invaginación intestinal (AEP: 1-5 por 100.000)', ['aep35']),
 ],
 'crit': [
  CV('«Tortugas hasta el final» critica que en el ensayo de Rotarix el «placebo» llevaba todos los componentes de la vacuna menos el virus. «Desvaneciendo ilusiones» recuerda que en 2009 se encontró un circovirus porcino en las dos vacunas del rotavirus; no se ha demostrado que cause enfermedad en personas.', ['tortugas', 'desv'], deb=['placebo', 'contaminacion']),
 ],
 'cal': [
  DT('El calendario común 2026 incluye la vacuna del rotavirus, por boca, a partir de las 6 semanas de vida.', ['calendario']),
 ],
 'pend': ['Muertes por rotavirus en España: no las hemos encontrado en el manual de la AEP. Por eso el gráfico no tiene dato de la enfermedad.'],
})

RB.append({'id': 'sarampion', 'h': 'Sarampión',
 'enf': [
  DT('Una de cada 3.000 personas que enferman muere y una de cada 1.000 sufre una encefalitis, que puede dejar secuelas neurológicas. En 1 de cada 100.000 casos aparece años después una panencefalitis esclerosante subaguda, progresiva y mortal.', ['aep37']),
  DT('Las complicaciones son más frecuentes en menores de 5 años y en mayores de 30. El sarampión también debilita el sistema inmunitario.', ['who_sar']),
  DT('Datos de España: en 1977, el año antes de que la vacuna entrara en el calendario, se declararon 129.337 casos y murieron 49 personas, 1 de cada 2.600 casos declarados. Como no se declaraban todos los casos, la proporción real era algo menor.', ['navarro2002']),
  DT('El sarampión borra parte de las defensas: en 77 niños no vacunados, la infección eliminó entre el 11 y el 73 % de los anticuerpos que tenían contra otras infecciones. No ocurrió en bebés vacunados con la triple vírica.', ['mina2019']),
 ],
 'esp': [
  DT('Casos confirmados en España: 14 en 2023, 229 en 2024 y 401 en 2025, es decir, 1 de cada 120.000 habitantes en 2025; y 86 hasta el 8 de marzo de 2026. De los casos de 2025, el 52 % tenía 30 años o más; el 59 % no estaba vacunado, el 8 % tenía una dosis y el 11,5 % dos, y del 21 % no constaba.', ['sanidad_sar2026', 'ine_censo2025']),
  DT('El Ministerio de Sanidad considera bajo el riesgo de contagio para la población en general, gracias a la alta vacunación. Pero avisa de que es alto para una persona no inmune que está en contacto con un caso.', ['sanidad_sar2026']),
  DT('En enero de 2026, el comité europeo de la OMS que verifica la eliminación concluyó, con los datos de 2024, que la transmisión del sarampión se había restablecido en España. El país tenía el certificado de eliminación desde 2016.', ['sanidad_sar2026']),
  DT('En el mundo se estiman 72.000 muertes por sarampión en 2025, sobre todo en menores de 5 años no vacunados o sin la pauta completa.', ['who_sar']),
 ],
 'logra': [
  DT('Revisión Cochrane de 2021: la efectividad para prevenir el sarampión es del 95 % con una dosis y del 96 % con dos (certeza moderada).', ['dipietrantonj2021']),
  DT('Para impedir la transmisión hace falta una cobertura completa igual o superior al 95 %.', ['aep37']),
 ],
 'riesgo': TV_R + [
  DT('La propia vacuna puede causar una enfermedad parecida, aunque leve. Según su ficha oficial, la erupción (a veces de tipo sarampión) es frecuente: hasta 1 de cada 10 vacunados. En personas con las defensas muy bajas vacunadas por error, el virus de la vacuna ha causado encefalitis, neumonitis y muertes; por eso está contraindicada en ellas.', ['ft_mmrvaxpro']),
  DT('El virus de la vacuna del sarampión no se contagia a otras personas: una revisión de 773 artículos no encontró ningún caso confirmado. En los brotes, algunos casos sospechosos resultan ser reacciones a una vacuna reciente, y los laboratorios tienen pruebas para distinguirlos.', ['greenwood2016', 'roy2017']),
 ],
 'cmp': [
  C('enf', 1000, 1000, 'Encefalitis si enferma', ['aep37']),
  C('enf', 3000, 3000, 'Muerte si enferma', ['aep37']),
  C('enf', 2600, 2600, 'Muerte por caso declarado en España en 1977', ['navarro2002']),
  C('enf', 100000, 100000, 'Panencefalitis esclerosante subaguda', ['aep37']),
 ] + TV_C + [
  C('vac', 10, 100, 'Erupción, a veces de tipo sarampión (por vacunado)', ['ft_mmrvaxpro']),
 ],
 'crit': [
  CV('La infografía «7 evidencias sobre el sarampión que no quieren que sepas» acierta en que las muertes habían caído más de un 99 % antes de la vacuna y en que la primera vacuna se retiró en 1969 por sus reacciones. Lo demás no lo demuestra. La comprobamos punto por punto.', ['infosar'], deb=['infosarampion']),
  CV('«Desvaneciendo ilusiones» sostiene que las madres vacunadas pasan menos anticuerpos a sus bebés. Está confirmado; los estudios concluyen que hay que proteger a los bebés vacunando a tiempo.', ['desv', 'leuridan2010'], deb=['sarampion']),
  CV('«Tortugas hasta el final» acusa de manipulación al estudio danés de 2002 sobre la triple vírica y el autismo. Lo explicamos en Análisis crítico.', ['tortugas'], deb=['epidemiologia'], ing=['celulashumanas', 'gelatina']),
  CV('Un estudio de 2026 con datos de Medicaid de Florida asocia la triple vírica, sola o con la vacuna de la hepatitis B, con más diagnósticos de autismo. Sus autores lo llaman «sugerente, no definitivo»; solo hemos podido leer el resumen.', ['mitteldorf2026'], deb=['florida']),
 ],
 'cal': [
  DT('El calendario común 2026 incluye la triple vírica a los 12 meses y a los 3-4 años.', ['calendario']),
 ],
 'pend': ['Muertes por sarampión en España en 2024 y 2025: el informe del Ministerio no las da.'],
})

RB.append({'id': 'rubeola', 'h': 'Rubeola',
 'enf': [
  DT('En niños suele ser leve. El peligro está en el embarazo: si una mujer se infecta al principio de la gestación, hay un 90 % de probabilidades de que el virus pase al feto, con riesgo de aborto, muerte fetal o síndrome de rubéola congénita (sordera, defectos oculares, cardiopatías, retraso del desarrollo).', ['who_rub']),
  DT('Antes de la vacuna, nacían con síndrome de rubéola congénita 4 de cada 1.000 nacidos vivos.', ['who_rub']),
  DT('La encefalitis aparece en aproximadamente 1 de cada 6.000 casos, según la ficha técnica de Priorix.', ['ft_priorix']),
 ],
 'esp': [
  DT('La transmisión endémica se considera eliminada y, desde 2013, los casos confirmados son excepcionales. El segundo estudio nacional de seroprevalencia mostró inmunidad superior al 95 % en casi todas las edades.', ['aep36']),
 ],
 'logra': [
  DT('Más del 95 % de las personas sin anticuerpos los desarrolla tras una dosis, y más del 99 % tras la segunda.', ['aep36']),
 ],
 'riesgo': TV_R,
 'cmp': [
  C('enf', 1.11, 1.11, 'El virus pasa al feto si la madre se infecta al principio del embarazo (90 %)', ['who_rub']),
  C('enf', 6000, 6000, 'Encefalitis si enferma', ['ft_priorix']),
 ] + TV_C,
 'crit': [
  CV('Aplican las críticas generales y las de los estudios sobre la triple vírica; algunos virus de la triple vírica se cultivan en células humanas (ver la ficha de cada vacuna).', [], deb=['epidemiologia'], ing=['celulashumanas']),
 ],
 'cal': [DT('El calendario común 2026 incluye la triple vírica a los 12 meses y a los 3-4 años.', ['calendario'])],
 'pend': [],
})

RB.append({'id': 'parotiditis', 'h': 'Paperas (parotiditis)',
 'enf': [
  DT('La complicación más frecuente fuera de las glándulas salivales es la meningitis aséptica (5 %). La inflamación de los testículos (orquitis) supera el 25 % después de la pubertad; la esterilidad tras ella es excepcional.', ['aep32']),
  DT('La encefalitis aparece en 2-4 de cada 1.000 casos, según la ficha técnica de Priorix.', ['ft_priorix']),
 ],
 'esp': [
  DT('La incidencia bajó de 748 casos por 100.000 habitantes en 1984 a menos de 10. En 2023 España declaró 553 casos, uno de los tres países europeos con más.', ['aep32']),
 ],
 'logra': [
  DT('Revisión Cochrane: con vacunas de cepa Jeryl Lynn, la efectividad frente a las paperas es del 72 % con una dosis y del 86 % con dos (certeza moderada).', ['dipietrantonj2021']),
  DT('Es el componente menos eficaz de la triple vírica: en estudios de campo, alrededor del 80 % con una sola dosis.', ['aep32']),
 ],
 'riesgo': TV_R,
 'cmp': [
  C('enf', 20, 20, 'Meningitis aséptica si enferma (5 %)', ['aep32']),
  C('enf', 4, 4, 'Orquitis tras la pubertad (más del 25 %)', ['aep32']),
  C('enf', 250, 500, 'Encefalitis si enferma (2-4 por 1.000)', ['ft_priorix']),
 ] + TV_C,
 'crit': [
  CV('Aplican las críticas generales y las de los estudios sobre la triple vírica.', [], deb=['epidemiologia'], ing=['gelatina']),
 ],
 'cal': [DT('El calendario común 2026 incluye la triple vírica a los 12 meses y a los 3-4 años.', ['calendario'])],
 'pend': [],
})

RB.append({'id': 'varicela', 'h': 'Varicela',
 'enf': [
  DT('Suele ser benigna, pero las complicaciones son frecuentes (2-6 %). Antes de vacunar había en España unas 1.000-1.500 hospitalizaciones y 5-6 muertes al año relacionadas con la varicela.', ['aep41']),
  DT('Si la madre la pasa entre 5 días antes y 2 días después del parto, el 15-30 % de los recién nacidos tiene varicela neonatal, habitualmente grave y con una mortalidad de hasta el 30 %.', ['aep41']),
 ],
 'esp': [
  DT('Con la vacunación infantil en dos dosis desde 2016, los casos bajaron de 300-600 por 100.000 habitantes a menos de 20 desde 2020. Hoy la mayoría de los casos son en vacunados y muy leves.', ['aep41']),
 ],
 'logra': [
  DT('Una dosis tiene una efectividad del 81-83 % frente a cualquier forma y del 95-100 % frente a las moderadas y graves; con dos dosis, del 92-95 % frente a cualquier forma.', ['aep41']),
 ],
 'riesgo': [
  DT('Las reacciones son en general leves y aparecen en el 5-35 % de los vacunados: dolor o enrojecimiento local, y a veces fiebre o un exantema leve. Es muy raro que un niño sano vacunado contagie el virus de la vacuna.', ['aep41']),
  DT('Ficha técnica de Varivax: en los ensayos, el herpes zóster tras la vacuna fue de al menos 14 casos por 100.000 personas-año, frente a 77 tras la varicela natural; todos leves.', ['ft_varivax']),
  DT('Ficha técnica de Varilrix: se ha observado encefalitis tras vacunas de virus vivos de la varicela, con desenlaces mortales en algunos casos, sobre todo en personas inmunodeprimidas. No da frecuencia.', ['ft_varilrix']),
  DT('Si se pone junto a la triple vírica, aplica el riesgo de convulsiones febriles de la revisión Cochrane (entre 1 de cada 1.700 y 1 de cada 1.150 dosis).', ['dipietrantonj2021']),
 ],
 'cmp': [
  C('enf', 17, 50, 'Complicaciones si enferma (2-6 %)', ['aep41']),
  C('vac', 1150, 1700, 'Convulsión febril con triple vírica + varicela (por dosis)', ['dipietrantonj2021']),
 ],
 'crit': [
  CV('Aplican las críticas generales. El virus de la vacuna se cultiva en células humanas (MRC-5) y algunas presentaciones llevan gelatina.', [], ing=['celulashumanas', 'gelatina']),
 ],
 'cal': [DT('El calendario común 2026 incluye la varicela a los 15 meses y a los 3-4 años, y a los 12 años en quien no la pasó ni se vacunó.', ['calendario'])],
 'pend': [],
})

RB.append({'id': 'vph', 'h': 'Virus del papiloma humano (VPH)',
 'enf': [
  DT('En España hay unos 2.000 casos de cáncer de cuello de útero y 739 muertes al año. Alrededor del 70 % los causan los tipos 16 y 18 del VPH.', ['aep42']),
 ],
 'esp': [
  DT('España tiene unas de las tasas de cáncer de cuello de útero más bajas de Europa: 7,1 casos y 3,1 muertes por 100.000 mujeres al año.', ['aep42']),
 ],
 'logra': [
  DT('En los ensayos, la vacuna nonavalente tuvo una eficacia del 94,4 % frente a las lesiones precancerosas CIN2+ por los tipos de la vacuna y del 100 % frente a CIN3.', ['aep42']),
  DT('Revisión Cochrane (26 ensayos): en chicas y mujeres de 15 a 26 años sin VPH de alto riesgo, la vacuna reduce las lesiones CIN2+ por VPH 16/18 de 164 a 2 por cada 10.000 (certeza alta). Los ensayos no fueron lo bastante largos para medir el cáncer. Todos menos uno los financió el fabricante.', ['arbyn2018']),
 ],
 'riesgo': [
  DT('Revisión Cochrane: los efectos adversos graves fueron similares con la vacuna y en el grupo control (669 frente a 656 por cada 10.000). Hubo 14 muertes por cada 10.000 con vacuna y 11 en el grupo control (diferencia no significativa, certeza baja), más en mujeres mayores de 25 años; se juzgó que no estaban relacionadas con la vacuna.', ['arbyn2018']),
  DT('Ficha técnica de Gardasil 9: tras su comercialización se han notificado reacciones anafilácticas, púrpura trombocitopénica, encefalomielitis aguda diseminada y síndrome de Guillain-Barré, con frecuencia no conocida.', ['ft_gardasil9']),
  DT('Como con otras vacunas en adolescentes, puede haber desmayos (síncope vasovagal); se recomienda quedarse sentado 15 minutos. Según la AEP, la evidencia acumulada ha descartado una relación causal con enfermedades autoinmunes, neurológicas y otras.', ['aep42']),
 ],
 'balance': [
  DT('En los mismos ensayos (por cada 10.000 mujeres de 15-26 años sin VPH de alto riesgo): lesiones precancerosas CIN2+ por VPH 16/18, 164 sin vacuna y 2 con vacuna; efectos adversos graves de cualquier causa, 656 sin vacuna y 669 con vacuna (estos últimos, en todas las edades).', ['arbyn2018']),
 ],
 'cmp': [],
 'crit': [
  CV('Hay revisiones que discuten si el aluminio de estas vacunas tiene que ver con algunos síntomas notificados; lo explicamos en la ficha del aluminio.', [], ing=['aluminio']),
 ],
 'cal': [DT('El calendario común 2026 incluye una dosis a los 12 años, para chicos y chicas, y rescate hasta los 18 años.', ['calendario'])],
 'pend': ['Riesgo de cáncer por persona infectada («1 de cada X»): no lo hemos encontrado en las fuentes consultadas; por eso esta ficha usa la comparación de los ensayos en lugar del gráfico.'],
})

RB.append({'id': 'vrs', 'h': 'Virus respiratorio sincitial (VRS) en bebés',
 'enf': [
  DT('En España, más del 80 % de los niños menores de un año se exponen al VRS, y las tasas de hospitalización rondan el 2 % en el primer año, con uso frecuente de oxígeno y ventilación mecánica.', ['aep43']),
 ],
 'esp': [
  DT('España vigila el VRS con el sistema centinela SiVIRA desde la temporada 2021-2022.', ['aep43']),
 ],
 'logra': [
  DT('Lo que se pone a los bebés (nirsevimab, Beyfortus) no es una vacuna sino un anticuerpo ya hecho. En el ensayo, redujo un 70,1 % las infecciones respiratorias por VRS atendidas por el médico y un 78,4 % las hospitalizaciones (0,8 % frente a 4,1 %).', ['aep43']),
  DT('En Galicia (NIRSE-GAL), con un 94,4 % de bebés inmunizados, las hospitalizaciones por infección respiratoria por VRS bajaron un 85,9 % en la primera temporada frente a temporadas anteriores. El estudio lo financiaron Sanofi y AstraZeneca.', ['razzini2026']),
  DT('Un metaanálisis de 27 estudios en condiciones reales encuentra que los bebés con nirsevimab tienen menos hospitalizaciones por VRS (odds ratio 0,17) y menos ingresos en UCI (0,19), pero no estancias más cortas.', ['sumsuzzman2025']),
 ],
 'riesgo': [
  DT('Ficha técnica de Beyfortus (2.966 lactantes): lo más frecuente fue la erupción (0,7 %), la fiebre (0,5 %) y las reacciones en el lugar de la inyección (0,3 %), no graves. La hipersensibilidad figura con frecuencia no conocida.', ['ft_beyfortus']),
  DT('En el ensayo, los eventos adversos fueron similares con nirsevimab y con placebo, sin reacciones de hipersensibilidad notables.', ['aep43']),
 ],
 'cmp': [
  C('enf', 50, 50, 'Hospitalización en el primer año (≈2 % de todos los bebés)', ['aep43']),
  C('vac', 143, 143, 'Erupción leve con Beyfortus (0,7 %, no grave)', ['ft_beyfortus']),
 ],
 'crit': [
  CV('Aplican las críticas generales sobre los ensayos y la farmacovigilancia.', [], deb=['placebo', 'notificacion']),
 ],
 'cal': [DT('El calendario común 2026 incluye una dosis del anticuerpo a los nacidos entre el 1 de abril y el 31 de marzo del año siguiente, en menores de 6 meses, antes y durante la temporada de VRS.', ['calendario'])],
 'pend': ['El dato de hospitalización es para todos los bebés en su primer año, no solo para los que se infectan.'],
})

RB_PEND = [
 'Datos de los adultos (gripe, COVID-19, herpes zóster y VRS en mayores): segunda tanda, todavía no incluida.',
]
