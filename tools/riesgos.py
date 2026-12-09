#!/usr/bin/env python3
# Genera riesgos.json: lo que dice la investigación sobre ingredientes de vacunas.
# Todo el texto procede de fuentes leídas el 8/12/2026 (resúmenes de PubMed,
# texto completo de PMC, FDA y manual de la AEP). Ver README.
import json, sys

PM = 'https://pubmed.ncbi.nlm.nih.gov/%s/'
PMC = 'https://pmc.ncbi.nlm.nih.gov/articles/%s/'
FDA = 'https://www.fda.gov/vaccines-blood-biologics/safety-availability-biologics/common-ingredients-fda-approved-vaccines'
AEP1 = 'https://vacunasaep.org/documentos/manual/cap-1'
AEP3 = 'https://vacunasaep.org/documentos/manual/cap-3'
MINT = 'https://www.sanidad.gob.es/areas/promocionPrevencion/vacunaciones/seguridad/mitos/docs/tiomersalyVacunas.pdf'

R = {}
def ref(i, cita, url, tipo):
    R[i] = {'c': cita, 'u': url, 't': tipo}

# --- referencias ---
ref('jefferson2004', 'Jefferson T y otros, 2004. Adverse events after immunisation with aluminium-containing DTP vaccines: systematic review of the evidence. Lancet Infect Dis.', PM % '14871632', 'Revisión sistemática con metaanálisis')
ref('andersson2025', 'Andersson NW, Bech Svalgaard I, Hoffmann SS, Hviid A, 2025. Aluminum-adsorbed vaccines and chronic diseases in childhood: a nationwide cohort study. Ann Intern Med 178(10). Texto completo leído.', PM % '40658954', 'Estudio de cohortes nacional (Dinamarca)')
ref('daley2023', 'Daley MF y otros, 2023. Association between aluminum exposure from vaccines before age 24 months and persistent asthma at age 24 to 59 months. Acad Pediatr.', PM % '36180331', 'Estudio observacional (EE. UU.)')
ref('mitkus2011', 'Mitkus RJ y otros, 2011. Updated aluminum pharmacokinetics following infant exposures through diet and vaccination. Vaccine.', PM % '22001122', 'Modelo toxicológico (FDA)')
ref('masson2022', 'Masson JD y otros, 2022. Clearance, biodistribution, and neuromodulatory effects of aluminum-based adjuvants. Systematic review and meta-analysis: what do we learn from animal studies? Crit Rev Toxicol.', PM % '36112128', 'Revisión sistemática de estudios en animales')
ref('matsumura2023', 'Matsumura N y otros, 2023. Critical evaluation on roles of macrophagic myofasciitis and aluminum adjuvants in HPV vaccine-induced adverse events. Cancer Sci.', PM % '36601818', 'Revisión')
ref('boretti2021', 'Boretti A, 2021. Reviewing the association between aluminum adjuvants in the vaccines and autism spectrum disorder. J Trace Elem Med Biol.', PM % '33930617', 'Revisión narrativa')
ref('bergfors2003', 'Bergfors E y otros, 2003. Unexpectedly high incidence of persistent itching nodules and delayed hypersensitivity to aluminium in children after the use of adsorbed vaccines from a single manufacturer. Vaccine.', PM % '14604572', 'Estudio de seguimiento (Suecia)')
ref('lidholm2022', 'Lidholm AG y otros, 2022. Long-term clinical course and prognosis of vaccine-related persistent itching nodules (1997-2019). Vaccine X.', PM % '35600985', 'Estudio de seguimiento (Suecia)')
ref('lidholm2023', 'Lidholm AG y otros, 2023. Long-term prognosis of vaccine-induced contact allergy to aluminium: Third patch-test. Contact Dermatitis.', PM % '37548037', 'Estudio de seguimiento (Suecia)')
ref('trollfors2020', 'Trollfors B, 2020. Itching nodules and aluminium allergy following vaccination with aluminium-adsorbed vaccines - Not a negligible problem. Acta Paediatr.', PM % '32776543', 'Editorial')
ref('chung2014', 'Chung EH, 2014. Vaccine allergies. Clin Exp Vaccine Res.', PMC % 'PMC3890451', 'Revisión')
ref('fda', 'FDA (Administración de Alimentos y Medicamentos de EE. UU.). Common Ingredients in FDA-Approved Vaccines. Contenido vigente a 03/02/2026.', FDA, 'Organismo oficial')
ref('aep1', 'Comité Asesor de Vacunas de la AEP. Manual de inmunizaciones en línea, capítulo 1: Generalidades de las inmunizaciones (actualizado en enero de 2026).', AEP1, 'Sociedad científica (España)')
ref('aep3', 'Comité Asesor de Vacunas de la AEP. Manual de inmunizaciones en línea, capítulo 3: Seguridad de las inmunizaciones. Contraindicaciones y precauciones (actualizado en abril de 2025).', AEP3, 'Sociedad científica (España)')
ref('min_tio', 'Ministerio de Sanidad. Tiomersal y vacunas.', MINT, 'Organismo oficial')
ref('taylor2014', 'Taylor LE y otros, 2014. Vaccines are not associated with autism: an evidence-based meta-analysis of case-control and cohort studies. Vaccine.', PM % '24814559', 'Metaanálisis')
ref('hviid2003', 'Hviid A y otros, 2003. Association between thimerosal-containing vaccine and autism. JAMA.', PM % '14519711', 'Estudio de cohortes nacional (Dinamarca)')
ref('thompson2007', 'Thompson WW y otros, 2007. Early thimerosal exposure and neuropsychological outcomes at 7 to 10 years. N Engl J Med.', PM % '17898097', 'Estudio observacional (EE. UU.)')
ref('yoshimasu2014', 'Yoshimasu K y otros, 2014. A meta-analysis of the evidence on the impact of prenatal and early infancy exposures to mercury on autism and attention deficit/hyperactivity disorder in the childhood. Neurotoxicology.', PM % '24952233', 'Metaanálisis')
ref('pichichero2008', 'Pichichero ME y otros, 2008. Mercury levels in newborns and infants after receipt of thimerosal-containing vaccines. Pediatrics.', PM % '18245396', 'Estudio en bebés (mediciones en sangre)')
ref('burbacher2005', 'Burbacher TM y otros, 2005. Comparison of blood and brain mercury levels in infant monkeys exposed to methylmercury or vaccines containing thimerosal. Environ Health Perspect.', PM % '16079072', 'Estudio en animales (monos)')
ref('barbaud2022', 'Barbaud A y otros, 2022. Allergies and COVID-19 vaccines: An ENDA/EAACI Position paper. Allergy.', PM % '35112371', 'Documento de consenso (alergólogos europeos)')
ref('sellaturay2022', 'Sellaturay P y otros, 2022. The polysorbate containing AstraZeneca COVID-19 vaccine is tolerated by polyethylene glycol (PEG) allergic patients. Clin Exp Allergy.', PM % '34822190', 'Estudio pequeño (8 pacientes)')
ref('tang2023', 'Tang Y y otros, 2023. Polysorbate 80 as a possible allergenic component in cross-allergy to docetaxel and fosaprepitant: A literature review. J Oncol Pharm Pract.', PM % '37817680', 'Revisión de la literatura')
ref('gajdova1993', 'Gajdová M y otros, 1993. Delayed effects of neonatal exposure to Tween 80 on female reproductive organs in rats. Food Chem Toxicol.', PM % '8473002', 'Estudio en animales (ratas)')
ref('olshansky2017', 'Olshansky SJ, Hayflick L, 2017. The role of the WI-38 cell strain in saving lives and reducing morbidity. AIMS Public Health.', PMC % 'PMC5689800', 'Artículo de análisis (uno de los autores creó la línea WI-38)')
ref('klute2025', 'Klute S y otros, 2025. Mutation T9I in Envelope confers autophagy resistance to SARS-CoV-2 Omicron. iScience. (Describe el origen de las células MRC-5 que usa en el laboratorio.)', PM % '40687831', 'Estudio de laboratorio')
ref('czerniel2025', 'Czerniel J y otros, 2025. Development and validation of in vitro assessment protocol of novel intravenous nanoemulsions for parenteral nutrition. Pharmaceutics. (Describe el origen de las células MRC-5 que usa en el laboratorio.)', PM % '40284488', 'Estudio de laboratorio')
ref('chen2017', 'Chen Y y otros, 2017. The hUC-MSCs cell line CCRC-1 represents a novel, safe and high-yielding HDCs for the production of human viral vaccines. Sci Rep.', PM % '28970485', 'Estudio de laboratorio')
ref('yang2010', 'Yang H y otros, 2010. Risk assessment of residual DNA in biological products: a probabilistic approach. Vaccine.', PM % '20226252', 'Modelo teórico de riesgo')
ref('deisher2015', 'Deisher TA y otros, 2015. Epidemiologic and molecular relationship between vaccine manufacture and autism spectrum disorder prevalence. Issues Law Med.', PM % '26103708', 'Estudio ecológico y de laboratorio')
ref('hviid2019', 'Hviid A y otros, 2019. Measles, mumps, rubella vaccination and autism: a nationwide cohort study. Ann Intern Med.', PM % '30831578', 'Estudio de cohortes nacional (Dinamarca)')
ref('sipahi2025', 'Sipahi Cimen S y otros, 2025. Allergic adverse reactions following measles-mumps-rubella vaccination in children with food allergy: a prospective multicenter study. Pediatr Allergy Immunol Pulmonol.', PM % '41212098', 'Estudio prospectivo (202 niños)')
ref('sarti2020', 'Sarti L y otros, 2020. Diagnosis and management of hypersensitivity reactions to vaccines. Expert Rev Clin Immunol.', PM % '32838592', 'Revisión')
ref('kelso1993', 'Kelso JM y otros, 1993. Anaphylaxis to measles, mumps, and rubella vaccine mediated by IgE to gelatin. J Allergy Clin Immunol.', PM % '8473675', 'Caso clínico')
ref('sakaguchi1996', 'Sakaguchi M y otros, 1996. Food allergy to gelatin in children with systemic immediate-type reactions, including anaphylaxis, to vaccines. J Allergy Clin Immunol.', PM % '8977505', 'Estudio clínico (26 niños con reacción y controles)')
ref('pellegrini2009', 'Pellegrini M y otros, 2009. MF59-adjuvanted versus non-adjuvanted influenza vaccines: integrated analysis from a large safety database. Vaccine.', PM % '19751689', 'Análisis agrupado de 64 ensayos clínicos')
ref('manzotti2026', 'Manzotti y otros, 2026. Revisión sistemática y metaanálisis sobre la seguridad de las vacunas antigripales con MF59 en mayores de 60 años. Vaccines (Basel).', PM % '42042836', 'Revisión sistemática con metaanálisis')
ref('lippi2010', 'Lippi G y otros, 2010. Vaccination, squalene and anti-squalene antibodies: facts or fiction? Eur J Intern Med.', PM % '20206873', 'Revisión')
ref('phillips2009', 'Phillips CJ y otros, 2009. Antibodies to squalene in US Navy Persian Gulf War veterans with chronic multisymptom illness. Vaccine.', PM % '19379786', 'Estudio observacional (579 personas)')
ref('asa2002', 'Asa PB y otros, 2002. Antibodies to squalene in recipients of anthrax vaccine. Exp Mol Pathol.', PM % '12127050', 'Estudio pequeño')
ref('verstraeten2008', 'Verstraeten T y otros, 2008. Analysis of adverse events of potential autoimmune aetiology in a large integrated safety database of AS04 adjuvanted vaccines. Vaccine.', PM % '18845199', 'Análisis agrupado de ensayos clínicos')
ref('angelo2014', 'Angelo MG y otros, 2014. Pooled analysis of large and long-term safety data from the human papillomavirus-16/18-AS04-adjuvanted vaccine clinical trial programme. Pharmacoepidemiol Drug Saf.', PM % '24644063', 'Análisis agrupado de ensayos clínicos')
ref('goud2021', 'Goud R y otros, 2021. Risk of Guillain-Barré syndrome following recombinant zoster vaccine in Medicare beneficiaries. JAMA Intern Med.', PM % '34724025', 'Estudio observacional (EE. UU., mayores de 65)')
ref('dosreis2026', 'Dos Reis y otros, 2026. Riesgo de Guillain-Barré tras la vacuna recombinante del herpes zóster en beneficiarios de Medicare. Drug Saf.', PM % '41910703', 'Estudio observacional (EE. UU., mayores de 65)')
ref('kluberg2026', 'Kluberg y otros, 2026. Riesgo de Guillain-Barré tras la vacuna recombinante del herpes zóster en mayores de 50 años. Infect Dis Ther.', PM % '43102804', 'Estudio observacional (EE. UU., mayores de 50)')
ref('fry2025', 'Fry SE y otros, 2025. Effectiveness and safety of respiratory syncytial virus vaccine for US adults aged 60 years or older. JAMA Netw Open.', PM % '40343698', 'Estudio observacional (EE. UU.)')
ref('trusinska2026', 'Trusinska D y otros, 2026. Real-world evidence on RSV vaccine uptake, effectiveness, and safety in older adults: a systematic review and meta-analysis. Lancet Reg Health Eur.', PM % '41767892', 'Revisión sistemática con metaanálisis')
ref('mitkus2013', 'Mitkus RJ y otros, 2013. Pharmacokinetic modeling as an approach to assessing the safety of residual formaldehyde in infant vaccines. Vaccine.', PM % '23583892', 'Modelo toxicológico (FDA)')

# Peso de la evidencia (clasificación de esta web)
S, M, L, T = 'solida', 'moderada', 'limitada', 'teorica'

ref('ball2001', 'Ball LK, Ball R, Pratt RD, 2001. An assessment of thimerosal use in childhood vaccines. Pediatrics.', PM % '11331700', 'Evaluación de riesgos (FDA)')
ref('hewitson2010', 'Hewitson L y otros, 2010. Delayed acquisition of neonatal reflexes in newborn primates receiving a thimerosal-containing hepatitis B vaccine: influence of gestational age and birth weight. J Toxicol Environ Health A.', PM % '20711932', 'Estudio en animales (20 monos)')
ref('hewitson2009', 'Hewitson L y otros (con Wakefield AJ), 2009. Mismo título. Neurotoxicology. Artículo retirado («WITHDRAWN») a petición del editor.', PM % '19800915', 'Artículo retirado')
ref('gadad2015', 'Gadad BS y otros (entre ellos Hewitson L y Sackett GP), 2015. Administration of thimerosal-containing vaccines to infant rhesus macaques does not result in autism-like behavior or neuropathology. Proc Natl Acad Sci U S A.', PM % '26417083', 'Estudio en animales (monos)')

import os as _os
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'debates_data.py'), encoding='utf-8').read())
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'rb_data.py'), encoding='utf-8').read())
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'fund_data.py'), encoding='utf-8').read())
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'critica_data.py'), encoding='utf-8').read())
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'navarro_data.py'), encoding='utf-8').read())
exec(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'esencial_data.py'), encoding='utf-8').read())

def P(titulo, peso, texto, refs):
    for r in refs:
        assert r in R, r
    return {'h': titulo, 'p': peso, 't': texto, 'r': refs}

ING = {}

ING['aluminio'] = {
 'resumen': 'Es el adyuvante más usado. Los efectos comprobados son locales: más enrojecimiento, endurecimiento y dolor en el sitio de la inyección y, en una pequeña parte de los niños, bultos que pican durante años junto con alergia de contacto al aluminio, que suelen desaparecer con el tiempo. En animales se ha visto que parte del aluminio inyectado permanece y se desplaza por el cuerpo, y los autores de esa revisión piden más estudios para fijar el nivel seguro. Un estudio de EE. UU. vio una asociación pequeña con el asma que sus propios autores piden confirmar. El estudio más grande, con 1,2 millones de niños en Dinamarca, no encontró más enfermedades autoinmunes, alergias, asma ni autismo, pero ha recibido críticas serias por su diseño (ver «El gran estudio danés del aluminio» en Análisis crítico).',
 'puntos': [
  P('Reacciones en el sitio de la inyección', M,
    'Una revisión sistemática encontró que, en niños de hasta 18 meses, las vacunas con hidróxido de aluminio causaban más enrojecimiento y endurecimiento que las mismas vacunas sin aluminio (OR 1,87), aunque menos reacciones de todo tipo en conjunto (OR 0,21). En niños de 10 a 16 años se asociaron a dolor local que duraba hasta 14 días (OR 2,05). Los autores no encontraron pruebas de que las sales de aluminio causen efectos graves o duraderos, pero señalan que faltan estudios de buena calidad. La FDA dice que estas vacunas «solo raramente» se han asociado a reacciones locales graves.',
    ['jefferson2004', 'fda']),
  P('Bultos que pican y alergia de contacto al aluminio', S,
    'En ensayos de una vacuna de la tosferina de un solo fabricante hechos en Gotemburgo (Suecia) en los años noventa, 645 de unos 76.000 niños vacunados (0,8 %) tuvieron bultos persistentes que picaban mucho en el sitio de la inyección; el 77 % de ellos tenía alergia de contacto al aluminio, frente al 8 % de sus hermanos sin síntomas. Los autores no saben por qué la frecuencia fue tan alta con esas vacunas. En el seguimiento durante más de 20 años de 745 niños afectados, el 86 % se recuperó, tras una mediana de 6,6 años, y solo el 3 % de los que recibieron después una dosis de recuerdo tuvo picor e hinchazón leves y pasajeros. La alergia de contacto también tiende a desaparecer: de 20 personas con prueba positiva en una segunda revisión, 15 la tenían negativa en la tercera, unos 20 años después de la primera. Un editorial lo calificó de «problema no despreciable».',
    ['bergfors2003', 'lidholm2022', 'lidholm2023', 'trollfors2020', 'chung2014']),
  P('Enfermedades autoinmunes, alergias, asma, autismo y TDAH', S,
    'Un estudio con 1.224.176 niños daneses calculó cuánto aluminio había recibido cada uno con las vacunas en sus dos primeros años y siguió 50 enfermedades crónicas. No encontró aumento en ninguna. Por cada miligramo más de aluminio, el riesgo relativo fue de 0,98 para enfermedades autoinmunes, 0,99 para alergias y asma, y 0,93 para trastornos del neurodesarrollo (autismo y TDAH). Límites que reconocen los autores: no revisaron historias clínicas y no pueden descartar efectos pequeños en enfermedades raras. El estudio ha recibido muchas críticas: un suplemento publicado por error, resultados que salen casi todos «protectores» y la falta de comparación con los niños sin aluminio. Las explicamos, con las respuestas de los autores y de la revista, en la pestaña Análisis crítico.',
    ['andersson2025', 'annals2025']),
  P('Asma: una señal sin confirmar', L,
    'Un estudio con 326.991 niños de EE. UU. (que recibieron de media unos 4 mg de aluminio con las vacunas antes de los 2 años) encontró que, por cada miligramo más, el asma persistente era algo más frecuente: un 26 % más en niños con eccema y un 19 % más sin eccema. Los autores destacan que el efecto es pequeño, que puede deberse a otros factores no controlados y que hace falta más investigación. El estudio danés de 1,2 millones de niños, posterior, incluyó el asma y no encontró aumento (0,96 por miligramo).',
    ['daley2023', 'andersson2025']),
  P('Cuánto aluminio queda en el cuerpo', M,
    'Un modelo de la FDA que suma el aluminio de las vacunas y el de la alimentación en el primer año de vida concluye que la cantidad en el cuerpo queda claramente por debajo del nivel de seguridad fijado por la agencia sanitaria de EE. UU. (ATSDR), y califica el riesgo de «extremadamente bajo». La FDA recuerda que la principal fuente de aluminio es la comida y el agua.',
    ['mitkus2011', 'fda']),
  P('Estudios en animales: el aluminio puede quedarse y desplazarse', L,
    'Una revisión sistemática de estudios en animales encontró que, cuando se buscó, se documentó siempre que el aluminio de los adyuvantes persiste en el cuerpo, se desplaza a otros órganos y puede tener efectos sobre el sistema nervioso. Los estudios usaban métodos muy distintos y eran difíciles de comparar. Los autores concluyen que se necesitan claramente más estudios para fijar el nivel exacto de seguridad. Son datos en animales, no en personas.',
    ['masson2022']),
  P('Miofascitis macrofágica', L,
    'Es una lesión que se ve al microscopio en el músculo donde se puso una vacuna con hidróxido de aluminio. Una revisión de 2023 concluye que es una reacción inflamatoria local y que no explica síntomas generales en otras partes del cuerpo. La valoración de la OMS sobre este tema no se pudo consultar (pendiente).',
    ['matsumura2023']),
  P('Una revisión que sí lo relaciona con el autismo', L,
    'Una revisión narrativa de 2021 sostiene que el aluminio de las vacunas es una causa del autismo. Se basa en estudios con ratones, en mediciones de aluminio en el cerebro de personas con autismo y en la observación de que los niños que reciben vacunas con aluminio tienen más autismo. No aporta datos nuevos. El estudio danés de 1,2 millones de niños, posterior, no encontró más autismo con más aluminio.',
    ['boretti2021', 'andersson2025']),
  P('Lo que plantea un libro crítico: el efecto acumulado', T,
    '«Tortugas hasta el final» (capítulo 6) señala que el ensayo de una vacuna nueva no puede detectar los efectos a largo plazo de la acumulación gradual de aluminio en un bebé, y que esos efectos «aún no se conocen bien». La revisión de estudios en animales citada arriba también pide más investigación para fijar el nivel seguro. El estudio danés de 1,2 millones de niños sí midió el aluminio acumulado hasta los 2 años y no vio más enfermedades crónicas, aunque no puede descartar efectos pequeños en enfermedades raras. Más en la pestaña Análisis crítico.',
    ['tortugas', 'masson2022', 'andersson2025']),
 ],
 'cantidad': 'Cada vacuna indica su cantidad en la ficha técnica (por ejemplo, Cervarix: 0,5 mg de aluminio por dosis). En el estudio de EE. UU. sobre el asma, los niños habían recibido de media unos 4 mg en total con todas las vacunas de sus dos primeros años. La FDA indica que la fuente más habitual de aluminio es la comida y el agua.',
 'cantidadRefs': ['daley2023', 'fda'],
 'importa': 'Si después de una vacuna aparece en el sitio de la inyección un bulto que pica mucho y dura semanas, coméntalo con el pediatra o el médico. Los investigadores suecos aconsejaron que a esos niños se les informara de los productos con aluminio, como vacunas y antitranspirantes. En el seguimiento posterior, las dosis de recuerdo apenas causaron molestias.',
 'importaRefs': ['bergfors2003', 'lidholm2022'],
}

ING['tiomersal'] = {
 'resumen': 'Ninguna de las vacunas de esta web lleva tiomersal (mercurio). En España solo lo llevan las vacunas multidosis contra la gripe pandémica. La sospecha de que causaba autismo se ha estudiado en más de un millón de niños sin encontrar relación. El mercurio del tiomersal (etilmercurio) se elimina de la sangre mucho más rápido que el de la comida (metilmercurio). Un estudio en monos vio, en cambio, que deja en el cerebro una proporción mayor de mercurio inorgánico, y sus autores piden más estudios.',
 'puntos': [
  P('Autismo', S,
    'Un metaanálisis de estudios con más de 1,25 millones de niños no encontró relación entre el tiomersal y el autismo (OR 1,00; intervalo 0,77 a 1,31). Un estudio danés de 467.450 niños tampoco la encontró (RR 0,85) ni vio que a más tiomersal hubiera más riesgo. Otro metaanálisis de 2014 obtuvo un OR de 0,99 para el autismo y de 0,91 para el TDAH con el tiomersal. Ese mismo trabajo sí asoció el mercurio del medio ambiente con ambos trastornos (OR 1,66 y 1,60), aunque pide prudencia porque había pocos estudios.',
    ['taylor2014', 'hviid2003', 'yoshimasu2014']),
  P('Desarrollo neuropsicológico', M,
    'Un estudio de 1.047 niños de 7 a 10 años en EE. UU. analizó muchas pruebas y encontró pocas asociaciones, pequeñas y en los dos sentidos: por ejemplo, peor resultado en una prueba de articulación del habla y mejor en una de motricidad fina. Los autores concluyen que no apoya una relación causal.',
    ['thompson2007']),
  P('Cuánto dura en el cuerpo', M,
    'En bebés vacunados, el mercurio en sangre bajó a la mitad en 3,7 días y volvió al nivel previo a la vacuna en 30 días; se detectó en las heces, lo que sugiere que también se elimina por el intestino. Los autores advierten que las guías basadas en el metilmercurio, el de la comida, pueden no servir para evaluar el tiomersal.',
    ['pichichero2008']),
  P('Estudio en monos: más mercurio inorgánico en el cerebro', L,
    'En monos recién nacidos, el mercurio del tiomersal se eliminó de la sangre más rápido que el metilmercurio y su concentración en el cerebro fue unas 3 veces menor. Pero una parte mayor del que llegó era mercurio inorgánico (34 % frente a 7 %). Los autores concluyen que el metilmercurio no es una buena referencia y que hace falta conocer mejor la toxicidad del tiomersal en el desarrollo.',
    ['burbacher2005']),
  P('Qué dicen los organismos en España', S,
    'Según el Ministerio de Sanidad, el etilmercurio «no se acumula en el cuerpo» y en España solo lo llevan las vacunas multidosis contra la gripe pandémica. La AEP recuerda que, desde 2002, las vacunas infantiles de Europa y EE. UU. no lo llevan, salvo algunas de la gripe en envase multidosis, y que las revisiones del Instituto de Medicina de EE. UU. de 2004 y 2011 no hallaron relación con el autismo.',
    ['min_tio', 'aep3']),
  P('Por qué se retiró de las vacunas infantiles en EE. UU.', M,
    'En 1999 la Academia Americana de Pediatría y el Servicio de Salud Pública de EE. UU. pidieron retirar el tiomersal de las vacunas, en parte por una evaluación de riesgos de la FDA. Esa evaluación calculó que, con el calendario de entonces, el mercurio acumulado por un bebé en sus primeros 6 meses podía superar las guías de la agencia ambiental de EE. UU. (EPA) para el metilmercurio. No encontró pruebas de daño, salvo reacciones de hipersensibilidad local.',
    ['ball2001']),
  P('Monos recién nacidos: un estudio con retraso de reflejos y otro sin efectos', L,
    'Un estudio puso a 13 macacos recién nacidos una vacuna de la hepatitis B con tiomersal y los comparó con 7 sin ella (4 con suero salino y 3 sin inyección). Los vacunados tardaron más en adquirir tres reflejos (búsqueda, hocico y succión), sobre todo los de menor peso o edad gestacional. Una versión anterior del mismo estudio (Neurotoxicology, 2009), en la que figuraba como autor Andrew Wakefield, fue retirada «a petición del editor»; el aviso de retirada no da el motivo. «Desvaneciendo ilusiones» (capítulo 14) presenta este estudio como prueba de daño y critica su retirada. Un estudio posterior, con dos de los mismos autores (Hewitson y Sackett), siguió a monos vacunados con los calendarios de los años 90 y de 2008 y no encontró conductas ni lesiones cerebrales parecidas a las del autismo.',
    ['hewitson2010', 'hewitson2009', 'desv', 'gadad2015']),
 ],
 'cantidad': 'En las vacunas de esta web: ninguna. Las fichas técnicas no lo incluyen en su composición.',
 'cantidadRefs': [],
 'importa': 'Según la AEP, una alergia no grave al tiomersal (por ejemplo, de contacto) no es motivo para no vacunarse de la gripe. Una revisión describe reacciones retardadas (de tipo IV, que empiezan a las 48 horas) tras vacunas con tiomersal, aluminio o antibióticos, que en general se consideran inofensivas.',
 'importaRefs': ['aep3', 'chung2014'],
}

ING['polisorbato80'] = {
 'resumen': 'El riesgo comprobado es la alergia, que es rara, y los prospectos de 14 vacunas la mencionan. Los alergólogos lo estudian junto con el PEG (polietilenglicol), porque puede haber reacciones cruzadas entre los dos, aunque pacientes alérgicos al PEG toleraron una vacuna con polisorbato 80. Los efectos sobre los órganos reproductores que a veces se citan vienen de un estudio en ratas recién nacidas inyectadas en el abdomen durante cuatro días, que no se comparó con las vacunas.',
 'puntos': [
  P('Alergia', M,
    'Los alergólogos europeos (EAACI/ENDA) recomiendan incluir el polisorbato 80 en las pruebas de alergia de personas con: anafilaxia a medicamentos o productos con PEG, anafilaxia repetida sin causa conocida, sospecha de alergia a una vacuna de ARNm o alergia confirmada al PEG. Su objetivo es que más personas con alergias puedan vacunarse con seguridad. Una revisión sobre dos medicamentos, docetaxel y fosaprepitant, concluye que el polisorbato 80 es la causa principal de las alergias a ambos y de la alergia cruzada entre ellos; la mayoría de esas reacciones no fueron graves.',
    ['barbaud2022', 'tang2023']),
  P('Personas alérgicas al PEG', L,
    'En un estudio británico, 8 pacientes alérgicos al PEG recibieron la vacuna de AstraZeneca contra la COVID-19, que lleva polisorbato 80, y ninguno tuvo reacción, ni siquiera 2 con prueba cutánea positiva al polisorbato 80. Es un estudio de muy pocas personas.',
    ['sellaturay2022']),
  P('Estudio en ratas recién nacidas', L,
    'Se inyectó a ratas hembra recién nacidas, en el abdomen y durante cuatro días seguidos, 0,1 ml de una solución de polisorbato 80 al 1, 5 o 10 %. Maduraron antes, tuvieron alteraciones del ciclo, útero y ovarios más pequeños y cambios propios de un exceso de estrógenos. Es un estudio en animales, con otra vía de administración, y no se comparó con la cantidad de una vacuna.',
    ['gajdova1993']),
  P('Para qué se usa', S,
    'Al describir el adyuvante AS03, la FDA presenta el polisorbato 80 como un emulsionante: «ayuda a que los ingredientes se mezclen y evita que se separen».',
    ['fda']),
 ],
 'cantidad': 'Varía según la vacuna y figura en su ficha técnica. Por ejemplo, el adyuvante de Fluad lleva 1,175 mg por dosis y el de Bimervax, 1,18 mg.',
 'cantidadRefs': [],
 'importa': 'Si alguna vez has tenido una reacción alérgica grave a un medicamento, una vacuna o un producto con PEG o polisorbato, dilo antes de vacunarte: el alergólogo puede hacer pruebas.',
 'importaRefs': ['barbaud2022'],
}

ING['celulashumanas'] = {
 'resumen': 'Las fichas técnicas no incluyen células humanas entre los componentes de estas vacunas: indican que algunos de sus virus se producen en las líneas celulares MRC-5 o WI-38. Estas líneas proceden de dos fetos abortados en los años sesenta y se multiplican en el laboratorio desde entonces. En la fabricación pueden quedar restos de ADN de esas células. Que ese ADN cause cáncer o autismo es un riesgo teórico: la hipótesis del autismo procede de un estudio ecológico, y los grandes estudios de la triple vírica no encuentran relación con el autismo.',
 'puntos': [
  P('De dónde vienen las células', S,
    'WI-38 se obtuvo en 1962 en el Instituto Wistar (Filadelfia, EE. UU.) a partir de un feto humano abortado. Las células se pasan de un recipiente a otro, de modo que una sola fuente da células casi sin límite; uno de los autores que lo cuentan creó esta línea. MRC-5 procede del tejido pulmonar de un feto varón de 14 semanas, abortado en 1966, según dos artículos de laboratorio de 2025 que usan estas células. La publicación original de 1970 no tiene resumen en PubMed y no se ha podido leer. Un estudio de 2017 señala que MRC-5 es la línea de este tipo más usada para fabricar vacunas y que obtener líneas nuevas de tejido fetal es muy difícil, por razones técnicas y éticas; propone usar cordón umbilical como alternativa.',
    ['olshansky2017', 'klute2025', 'czerniel2025', 'chen2017']),
  P('Restos de ADN: riesgo teórico', T,
    'La AEP explica que la fabricación está pensada para eliminar los componentes de los cultivos celulares, pero que pueden quedar pequeñas cantidades. En teoría, el ADN residual podría transmitir genes que favorecen el cáncer o virus latentes; un artículo de 2010 propone un modelo matemático para calcular ese riesgo. Las fichas técnicas de estas vacunas no mencionan restos de ADN. El límite de ADN residual que fija la OMS no se pudo consultar porque su página no estaba disponible (pendiente).',
    ['aep1', 'yang2010']),
  P('Hipótesis del autismo', L,
    'Un trabajo de 2015 midió ADN humano en dos vacunas de EE. UU. que no están en esta web, Meruvax II y Havrix: entre 35 y 276 nanogramos por vial según el tipo de ADN y la vacuna (en Meruvax II, en fragmentos de unos 215 pares de bases). Comprobó en cultivos que algunas células captan ese ADN. Además, comparó a lo largo de los años la cobertura de la triple vírica con la frecuencia del autismo en Noruega, Suecia y Reino Unido, y concluyó que eso «puede demostrar» una relación causal. Es un estudio ecológico, que compara tendencias de países y no a personas, y está publicado en una revista de derecho y medicina.',
    ['deisher2015']),
  P('Lo que dicen los estudios con personas', S,
    'Un estudio con 657.461 niños daneses no encontró más autismo en los vacunados con la triple vírica (HR 0,93; intervalo 0,85 a 1,02), ni en los grupos de mayor riesgo (por ejemplo, con hermanos con autismo), ni agrupación de casos tras la vacuna. Un metaanálisis de 2014 tampoco encontró relación (OR 0,84).',
    ['hviid2019', 'taylor2014']),
  P('Beneficio estimado', L,
    'Los autores del artículo sobre WI-38, entre ellos su creador, estiman que las vacunas desarrolladas con esta línea han evitado o tratado unos 4.500 millones de casos de enfermedad y unos 10,3 millones de muertes en el mundo.',
    ['olshansky2017']),
 ],
 'cantidad': 'Las fichas técnicas de estas vacunas no indican cantidades de ADN residual.',
 'cantidadRefs': [],
 'importa': 'Ni las fichas técnicas ni el manual de la AEP consultados recogen precauciones médicas relacionadas con estas células. Si tienes dudas, pregunta a tu médico o enfermera. Más abajo tienes la lista de vacunas que se fabrican con ellas.',
 'importaRefs': [],
}

ING['huevo'] = {
 'resumen': 'Según sus fichas técnicas, el virus de varias vacunas de la gripe se cultiva en huevos de gallina, y algunos virus de la triple vírica y la tetravírica en células de embrión de pollo, así que puede quedar una cantidad mínima de proteína de huevo. El riesgo es la alergia. Los estudios muestran que incluso los niños con alergia grave al huevo pueden recibir la triple vírica y la vacuna de la gripe con muy poco riesgo, y la AEP indica que pueden vacunarse en su centro de salud.',
 'puntos': [
  P('Gripe', S,
    'Según una revisión de 2014, en 28 estudios más de 4.300 personas alérgicas al huevo recibieron la vacuna de la gripe sin reacciones graves; 656 de ellas habían tenido anafilaxia al comer huevo.',
    ['chung2014']),
  P('Triple vírica', M,
    'Estas vacunas contienen cantidades «mínimas o insignificantes» de proteína de huevo, por lo que el riesgo de anafilaxia es bajo incluso con alergia grave al huevo. En un estudio de 202 niños con alergia al huevo o a la leche, 12 tuvieron una reacción alérgica a la triple vírica: 10 urticaria, 1 hinchazón (angioedema) y 1 anafilaxia. Tenían más riesgo los que tenían niveles altos de anticuerpos IgE frente a la clara de huevo. El 62 % de esos niños recibió Tresivac, que no figura entre las vacunas comercializadas en España, y el 38 % Priorix.',
    ['chung2014', 'sipahi2025']),
  P('Qué dicen las guías', S,
    'La AEP indica que los niños con anafilaxia al huevo pueden recibir la triple vírica, la tetravírica y cualquier vacuna de la gripe en el centro de salud, esperando después 15 a 30 minutos como con todas las vacunas. Incluye la alergia al huevo, de cualquier tipo, entre las falsas contraindicaciones de la triple vírica. Una revisión de 2020 coincide: una alergia alimentaria conocida, al huevo o a la leche, no impide vacunarse.',
    ['aep1', 'aep3', 'sarti2020']),
 ],
 'cantidad': 'Las fichas de las vacunas de la gripe avisan de que pueden quedar trazas de huevo (ovoalbúmina). Solo la de Fluenz da una cantidad máxima: menos de 0,024 microgramos por dosis.',
 'cantidadRefs': [],
 'importa': 'Avisa siempre de cualquier alergia antes de vacunarte y espera en el centro el tiempo que te indiquen (15-30 minutos).',
 'importaRefs': ['aep3'],
}

ING['gelatina'] = {
 'resumen': 'La gelatina, de origen bovino o porcino, se usa como estabilizante en algunas vacunas de virus vivos. Es el componente que más reacciones alérgicas ha causado, aunque son raras. En Japón bajaron mucho al retirarla de las vacunas.',
 'puntos': [
  P('Alergia', M,
    'Una revisión indica que la gelatina causa más reacciones alérgicas que los demás componentes de las vacunas y que en Japón, al introducir vacunas sin gelatina, las reacciones alérgicas bajaron de forma marcada. Se ha descrito una anafilaxia a la triple vírica causada por anticuerpos IgE frente a la gelatina. En otro estudio, 24 de 26 niños con reacciones alérgicas generales a vacunas tenían anticuerpos IgE frente a la gelatina, y ninguno de los niños sin reacción; algunos también reaccionaban a alimentos con gelatina.',
    ['chung2014', 'kelso1993', 'sakaguchi1996']),
 ],
 'cantidad': 'Figura en la composición de la ficha técnica de cada vacuna.',
 'cantidadRefs': [],
 'importa': 'Si eres alérgico a la gelatina, o tu hijo ha reaccionado al comer alimentos con gelatina, dilo antes de vacunarte: una revisión recomienda un estudio alérgico previo.',
 'importaRefs': ['sarti2020', 'sakaguchi1996'],
}

ING['antibioticos'] = {
 'resumen': 'Algunos antibióticos (neomicina, polimixina B, estreptomicina, gentamicina) se usan en la fabricación para evitar contaminaciones y pueden quedar en cantidades muy pequeñas o indetectables. Los antibióticos que más alergias causan, como las penicilinas, no se usan.',
 'puntos': [
  P('Alergia', M,
    'Según la FDA, los antibióticos que más reacciones alérgicas graves causan (penicilinas, cefalosporinas y sulfamidas) no se usan para fabricar vacunas, y las cantidades mínimas que pueden quedar no se han asociado claramente a reacciones graves. La AEP añade que tampoco hay fluoroquinolonas y que, muy rara vez, pueden causar reacciones (aminoglucósidos, polimixina B). Una revisión describe reacciones retardadas leves, como un bultito en el sitio de la inyección a las 48-96 horas.',
    ['fda', 'aep1', 'chung2014']),
 ],
 'cantidad': 'Como trazas: la ficha técnica indica cuáles pueden quedar.',
 'cantidadRefs': [],
 'importa': 'Si has tenido una anafilaxia a un antibiótico concreto, evita las vacunas que lo contengan y dilo antes de vacunarte. Ser alérgico a la penicilina no impide vacunarse.',
 'importaRefs': ['chung2014', 'sarti2020', 'aep3'],
}

ING['latex'] = {
 'resumen': 'No es un componente de la vacuna: según su ficha técnica o su prospecto, el tapón de algunas jeringas (Triaxis, HBVAXPRO) contiene látex de caucho natural, y avisan de que puede causar reacciones alérgicas graves a personas alérgicas al látex. Las reacciones al látex al vacunarse son raras.',
 'puntos': [
  P('Alergia', L,
    'La alergia al látex más frecuente es la de contacto. Una revisión indica que tras una vacunación es rara y que solo se ha descrito una anafilaxia. La AEP no considera la alergia leve o de contacto al látex motivo para no vacunar.',
    ['chung2014', 'aep3']),
 ],
 'cantidad': 'No aplicable: está en el envase, no en la vacuna.',
 'cantidadRefs': [],
 'importa': 'Si tienes alergia al látex, dilo antes de vacunarte. Una revisión recomienda estudio alérgico previo y otra propone usar material de látex sintético, que no contiene las impurezas que causan la alergia.',
 'importaRefs': ['sarti2020', 'chung2014'],
}

ING['escualeno'] = {
 'resumen': 'Forma parte de los adyuvantes MF59 (Fluad) y SQBA (Bimervax). Hace que haya más reacciones leves y pasajeras en los primeros días, como dolor o dolor muscular, sin más efectos graves ni autoinmunes. La idea de que los anticuerpos contra el escualeno causaron el síndrome de la Guerra del Golfo no se ha confirmado.',
 'puntos': [
  P('Reacciones y efectos graves', S,
    'Con datos de 64 ensayos clínicos (20.447 personas con MF59 y 7.526 sin él), las vacunas con MF59 dieron más reacciones locales o generales en los 3 días siguientes (58,5 % frente a 46,9 %), pero menos efectos adversos no buscados (26,8 % frente a 39,2 %). Los posibles efectos autoinmunes fueron igual de raros en ambos grupos (0,71 y 0,67 por cada 1.000 personas). Una revisión sistemática de 2026 en mayores de 60 años no encontró diferencias en Guillain-Barré ni en encefalitis; solo algo más de dolor muscular (RR 1,35).',
    ['pellegrini2009', 'manzotti2026', 'aep3']),
  P('Anticuerpos contra el escualeno', M,
    'Un estudio pequeño de 2002 relacionó los anticuerpos contra el escualeno con lotes de vacuna del ántrax que lo contenían, en militares con síndrome de la Guerra del Golfo. Después, en 579 militares de la Marina de EE. UU., el 43,5 % tenía esos anticuerpos y no había relación con la enfermedad. Una revisión de 2010 concluye que el escualeno apenas provoca anticuerpos, que también aparecen en personas sanas y que las vacunas con MF59 no los aumentan.',
    ['asa2002', 'phillips2009', 'lippi2010']),
  P('Un caso aparte: Pandemrix y la narcolepsia', M,
    'Pandemrix, una vacuna de la gripe pandémica de 2009 que no está en el calendario, llevaba el adyuvante AS03, que contiene escualeno. Según la AEP, en varios países se vio que aumentaba los casos de narcolepsia en personas predispuestas, sobre todo jóvenes. La EMA pidió seguir investigando los mecanismos biológicos.',
    ['aep3']),
 ],
 'cantidad': 'Fluad y Bimervax: 9,75 mg de escualeno por dosis, según la ficha técnica.',
 'cantidadRefs': [],
 'importa': 'Las reacciones de los primeros días (dolor, dolor muscular) suelen ser leves y pasajeras. Los signos de alarma son los del prospecto de cada vacuna.',
 'importaRefs': ['manzotti2026'],
}

ING['as01as04'] = {
 'resumen': 'Son adyuvantes combinados. AS04 (Cervarix) lleva aluminio y MPL (monofosforil lípido A). AS01 (Shingrix y Arexvy) lleva MPL, obtenido de la bacteria Salmonella minnesota según sus fichas técnicas, y QS-21, un extracto de la corteza del árbol Quillaja saponaria. Con AS04 no se han visto más enfermedades autoinmunes. Con Shingrix, algunos estudios en mayores de 65 años encuentran unos pocos casos más de síndrome de Guillain-Barré por millón de dosis, y otros no. Los estudios analizan la vacuna completa y no separan el efecto del adyuvante.',
 'puntos': [
  P('AS04 y enfermedades autoinmunes', S,
    'En más de 68.000 participantes de ensayos clínicos, las enfermedades autoinmunes fueron igual de frecuentes con vacunas con AS04 que sin ellas (RR 0,98). En 57.580 personas de los ensayos de Cervarix no aumentaron las enfermedades del sistema inmunitario. La AEP añade que, tras distribuir más de 16 millones de dosis de Cervarix, la vigilancia no detectó problemas.',
    ['verstraeten2008', 'angelo2014', 'aep3']),
  P('Shingrix (AS01B) y síndrome de Guillain-Barré', M,
    'En mayores de 65 años de EE. UU. (Medicare), un estudio encontró más riesgo en las 6 semanas tras la vacuna (RR 2,84): unos 3 casos de más por cada millón de dosis. Los autores concluyen que el balance beneficio-riesgo sigue siendo favorable. Otro estudio, con 3,4 millones de personas, encontró 6,6 casos de más por millón, solo tras la primera dosis. En cambio, un estudio en mayores de 50 años con datos de aseguradoras no encontró aumento significativo (RR 1,16). El prospecto lo recoge como efecto «muy raro».',
    ['goud2021', 'dosreis2026', 'kluberg2026']),
  P('Arexvy (AS01E) y síndrome de Guillain-Barré', M,
    'En mayores de 60 años de EE. UU. se vieron unos 5,2 casos de más por millón de dosis con Arexvy, sin significación estadística. Con Abrysvo, una vacuna del VRS sin adyuvante, se vieron 18,2 casos de más por millón, y esta diferencia sí fue significativa. Una revisión sistemática de 2026 da entre 5,2 y 6,5 casos por millón para Arexvy y entre 9,0 y 18,2 para Abrysvo. Conclusión de esta web: como la vacuna sin adyuvante dio cifras iguales o mayores, estos datos no permiten atribuir el riesgo al adyuvante. El prospecto de Arexvy lo recoge como efecto «muy raro».',
    ['fry2025', 'trusinska2026']),
 ],
 'cantidad': 'Según la ficha técnica: Shingrix, 50 µg de QS-21 y 50 µg de MPL; Arexvy, 25 µg de cada uno; Cervarix, 50 µg de MPL y 0,5 mg de aluminio.',
 'cantidadRefs': [],
 'importa': 'Los prospectos de Shingrix y Arexvy describen el síndrome de Guillain-Barré como un trastorno que «generalmente, comienza con sensación de hormigueo y debilidad en las extremidades y que puede progresar a parálisis». Si lo notas después de vacunarte, busca atención médica.',
 'importaRefs': [],
}

ING['formaldehido'] = {
 'resumen': 'Se usa en la fabricación para inactivar virus y toxinas, y puede quedar en cantidades muy pequeñas. El cuerpo lo produce de forma natural, y un bebé recién nacido tiene mucho más formaldehído propio que el que aporta una vacuna. El riesgo de cáncer conocido se debe a respirarlo de forma continuada, sobre todo en el trabajo.',
 'puntos': [
  P('Cantidad comparada con la del propio cuerpo', M,
    'Según la FDA, un recién nacido de peso medio (de 6 a 8 libras, unos 2,7 a 3,6 kg) tiene en el cuerpo entre 50 y 70 veces más formaldehído que el máximo que podría recibir con una dosis de vacuna o con todas las vacunas a lo largo del tiempo. Un modelo de la FDA calculó que una dosis de 200 µg desaparece del sitio de la inyección en unos 30 minutos y supone menos del 1 % del formaldehído propio de un bebé de 2 meses.',
    ['fda', 'mitkus2013']),
  P('Cáncer', M,
    'La FDA explica que la exposición excesiva al formaldehído puede causar cáncer, pero que el mayor riesgo viene de respirarlo, sobre todo en personas que lo usan en su trabajo, y que no hay pruebas que relacionen el cáncer con la exposición poco frecuente a cantidades diminutas inyectadas, como en las vacunas.',
    ['fda']),
  P('Alergia', L,
    'La AEP lo incluye entre los componentes que muy rara vez pueden causar reacciones alérgicas o tóxicas.',
    ['aep1']),
 ],
 'cantidad': 'Como trazas: la ficha técnica indica si puede haber restos.',
 'cantidadRefs': [],
 'importa': 'Si tienes alergia conocida al formaldehído, coméntalo antes de vacunarte.',
 'importaRefs': ['aep1'],
}

out = {
 'fecha': '8 y 9 de diciembre de 2026',
 'pendientes': [
  'OMS, Comité Consultivo Mundial sobre Seguridad de las Vacunas (GACVS): sus páginas sobre aluminio y tiomersal en who.int devolvieron error 404.',
  'OMS: recomendaciones sobre sustratos celulares y límite de ADN residual (Serie de Informes Técnicos 978, anexo 3): la página devolvió error 404.',
  'Jacobs JP y otros, 1970, Nature (publicación original de MRC-5): sin resumen en PubMed y sin texto completo accesible.',
  'CDC (EE. UU.): bloquea las descargas automáticas; no se ha usado.',
  'Informes del Instituto de Medicina de EE. UU. de 2011 y 2013: la web de las National Academies bloquea el acceso automático; se citan a través del documento de referencias de «Tortugas hasta el final».',
  'Revisiones clínicas de la FDA sobre Rotarix y RotaTeq y prospecto de VAQTA citados por «Tortugas hasta el final»: el libro los aloja en Google Drive; no se han abierto.',
 ],
 'refs': R,
 'ing': ING,
 'debates': DEB,
 'librosNota': LIBROS_NOTA,
 'noIncluido': NO_INCLUIDO,
 'esencial': {'intro': ESEN_INTRO, 'items': ESEN, 'leer': ESEN_LEER},
 'fund': {'intro': FUND_INTRO, 'pend': FUND_PEND, 'cats': [{'k': k, 'n': n, 'd': d} for k, n, d in FUND_CATS], 'items': FUND},
 'sinvac': {'intro': SINV_INTRO, 'libro': SINV_LIBRO, 'items': SINV},
 'rb': {'intro': RB_INTRO, 'caveat': RB_CAVEAT, 'general': RB_GENERAL, 'cierre': RB_CIERRE, 'items': RB, 'pend': RB_PEND},
}
# Comprobación: todas las referencias usadas existen y todas las definidas se usan
used = set()
for v in ING.values():
    for p in v['puntos']:
        used.update(p['r'])
    used.update(v['cantidadRefs']); used.update(v['importaRefs'])
for d in DEB:
    for sec in ('libro', 'comp', 'web', 'otros'):
        for it in d.get(sec, []):
            used.update(it['r'])
for it in RB_INTRO + RB_GENERAL:
    used.update(it['r'])
for it in SINV_INTRO + SINV_LIBRO:
    used.update(it['r'])
for c in SINV:
    for sec in ('alarma', 'pruebas', 'libro'):
        for it in c[sec]:
            used.update(it['r'])
for it in ESEN:
    used.update(it['r'])
for c in RB:
    for sec in ('enf', 'esp', 'logra', 'riesgo', 'balance', 'crit', 'cal', 'cmp'):
        for it in c.get(sec, []):
            used.update(it['r'])
unused = set(R) - used
assert not unused, unused
assert set(FUND) == set(R), (set(R) - set(FUND), set(FUND) - set(R))
assert all(f['cat'] in [c[0] for c in FUND_CATS] for f in FUND.values())
SHORT={'lamerato2020':'Lamerato y otros (borrador)','henryford2025':'Henry Ford Health 2025','sciencefeedback2025':'Science Feedback 2025','michiganpublic2025':'Michigan Public 2025','tortugas':'Tortugas hasta el final','desv':'Desvaneciendo ilusiones','tortugasrefs':'Referencias de «Tortugas»','fichas':'Fichas técnicas (CIMA)','calendario':'Calendario 2026','iom2011':'IOM 2011','iom2013':'IOM 2013','mmwr1999':'CDC 1999','vanpanhuis2013':'van Panhuis 2013','ruizpalacios2006':'Ruiz-Palacios 2006','vygen2020':'Vygen-Bonnet 2020','mcgirr2015':'McGirr 2015','mckeever2004':'McKeever 2004','mckinlay1977':'McKinlay 1977','destefano2013':'DeStefano 2013','grimaldi2014':'Grimaldi-Bensouda 2014','fda':'FDA','aep1':'AEP, manual cap. 1','aep3':'AEP, manual cap. 3','min_tio':'Ministerio de Sanidad','dosreis2026':'Dos Reis 2026','sipahi2025':'Sipahi Cimen 2025','olshansky2017':'Olshansky y Hayflick 2017'}
import re as _re
SHORT.update(FT_SHORT)
SHORT.update(CRIT_SHORT)
SHORT.update({'andersson2025s':'Suplemento de Andersson 2025','mitteldorf2026':'Mitteldorf y Hooker 2026','hulscher2026':'Hulscher 2026 (blog)','hulscher2026r':'Hulscher y otros 2026 (revisión)','jim2026':'Journal of Independent Medicine','ima2026':'IMA 2026','defender2026':'The Defender 2026','sciencefeedback2025b':'Science Feedback 2025 (Mawson)','hooker2020':'Hooker y Miller 2020','andersson2025c':'Corrección de Andersson 2025','annals2025':'Comentarios y respuestas en Annals','jablonowski2026':'Jablonowski y Hooker 2026','wakefield1998':'Wakefield 1998 (retirado)'})
SHORT.update({'aep%d'%n:'AEP, manual cap. %d'%n for n in (21,27,29,30,31,32,33,35,36,37,38,39,41,42,43)})
SHORT.update({'who_hepb':'OMS 2026 (hepatitis B)','who_rub':'OMS 2026 (rubéola)','who_sar':'OMS 2026 (sarampión)','dipietrantonj2021':'Di Pietrantonj 2021 (Cochrane)','arbyn2018':'Arbyn 2018 (Cochrane)'})
for k,v in R.items():
    m=_re.match(r'([a-z]+)(\d{4})$',k)
    v['s']=SHORT.get(k) or (m.group(1).capitalize()+' '+m.group(2))
json.dump(out, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(ING), 'ingredientes', len(R), 'referencias')
