# Contenido de la pestaña «Debates»: lo que plantean dos libros críticos con las
# vacunas, comprobado contra sus fuentes primarias y contrastado con otras.
# Se ejecuta desde riesgos.py (usa ref(), R y PM). Fuentes leídas el 8/12/2026.

AHRQ_LAZ = 'https://digital.ahrq.gov/sites/default/files/docs/publication/r18hs017045-lazarus-final-report-2011.pdf'
IOM13 = 'https://nap.nationalacademies.org/catalog/13563/the-childhood-immunization-schedule-and-safety-stakeholder-concerns-scientific-evidence'
IOM11 = 'https://nap.nationalacademies.org/catalog/13164/adverse-effects-of-vaccines-evidence-and-causality'
CIMA = 'https://cima.aemps.es/cima/publico/home.html'

# --- libros (fuentes secundarias, con posición propia) ---
ref('tortugas', 'Autores anónimos, 2022. Tortugas hasta el final: ciencia y mitos sobre las vacunas. Versión en español traducida automáticamente del inglés (el PDF lo indica en la primera página). Incluye un documento aparte con las referencias y citas textuales de cada fuente.', '', 'Libro crítico con las vacunas')
ref('desv', 'Humphries S, Bystrianyk R. Desvaneciendo ilusiones: las enfermedades, las vacunas y la historia olvidada. Ediciones Octaedro, 1.ª edición en español, 2015. ISBN 978-84-9921-688-0.', '', 'Libro crítico con las vacunas')
ref('tortugasrefs', 'Documento de referencias de «Tortugas hasta el final» (Turtles Book – Spanish References). Reproduce citas textuales de las fuentes que usa el libro.', '', 'Documento de referencias del libro')

# --- ensayos clínicos y placebo ---
ref('werzberger1992', 'Werzberger A y otros, 1992. A controlled trial of a formalin-inactivated hepatitis A vaccine in healthy children. N Engl J Med.', PM % '1320740', 'Ensayo clínico aleatorizado')
ref('ruizpalacios2006', 'Ruiz-Palacios GM y otros, 2006. Safety and efficacy of an attenuated vaccine against severe rotavirus gastroenteritis. N Engl J Med.', PM % '16394298', 'Ensayo clínico aleatorizado (63.225 bebés)')
ref('vesikari2006', 'Vesikari T y otros, 2006. Safety and efficacy of a pentavalent human-bovine (WC3) reassortant rotavirus vaccine. N Engl J Med.', PM % '16394299', 'Ensayo clínico aleatorizado (68.038 bebés)')
ref('block2007', 'Block SL y otros, 2007. Efficacy, immunogenicity, and safety of a pentavalent human-bovine (WC3) reassortant rotavirus vaccine at the end of shelf life. Pediatrics.', PM % '17200266', 'Ensayo clínico aleatorizado (1.312 bebés)')
ref('rid2014', 'Rid A y otros, 2014. Placebo use in vaccine trials: recommendations of a WHO expert panel. Vaccine.', PM % '24768580', 'Recomendaciones de un panel de expertos de la OMS')
ref('fichas', 'Fichas técnicas de las vacunas de esta web, secciones 4.8 (reacciones adversas) y 5.1 (propiedades y ensayos clínicos). CIMA, AEMPS.', CIMA, 'Fichas oficiales (AEMPS)')

# --- notificación de efectos adversos ---
ref('lazarus2011', 'Lazarus R y otros, 2011. Electronic Support for Public Health–Vaccine Adverse Event Reporting System (ESP:VAERS). Informe final de la subvención R18 HS 017045, Agencia de Investigación y Calidad Sanitaria de EE. UU. (AHRQ).', AHRQ_LAZ, 'Informe de un proyecto financiado por el Gobierno de EE. UU.')
ref('hazell2006', 'Hazell L, Shakir SA, 2006. Under-reporting of adverse drug reactions: a systematic review. Drug Saf.', PM % '16689555', 'Revisión sistemática (37 estudios)')
ref('varricchio2004', 'Varricchio F y otros, 2004. Understanding vaccine safety information from the Vaccine Adverse Event Reporting System. Pediatr Infect Dis J.', PM % '15071280', 'Artículo de los responsables del sistema (FDA y CDC)')

# --- informes del Instituto de Medicina de EE. UU. (IOM) ---
ref('iom2011', 'Institute of Medicine (EE. UU.), 2011. Adverse Effects of Vaccines: Evidence and Causality. National Academies Press. El informe no se pudo abrir (la web de las National Academies bloquea el acceso automático): se usan las citas textuales que reproduce el documento de referencias de «Tortugas hasta el final».', IOM11, 'Informe de expertos (citado a través del libro)')
ref('iom2013', 'Institute of Medicine (EE. UU.), 2013. The Childhood Immunization Schedule and Safety: Stakeholder Concerns, Scientific Evidence, and Future Studies. National Academies Press. El informe no se pudo abrir (la web de las National Academies bloquea el acceso automático): se usan las citas textuales que reproduce el documento de referencias de «Tortugas hasta el final».', IOM13, 'Informe de expertos (citado a través del libro)')
ref('gidengil2021', 'Gidengil C y otros, 2021. Safety of vaccines used for routine immunization in the United States: an updated systematic review and meta-analysis. Vaccine.', PM % '34049735', 'Revisión sistemática con metaanálisis (338 estudios)')
ref('glanz2013', 'Glanz JM y otros, 2013. A population-based cohort study of undervaccination in 8 managed care organizations across the United States. JAMA Pediatr.', PM % '23338829', 'Estudio de cohortes (323.247 niños, EE. UU.)')
ref('destefano2013', 'DeStefano F y otros, 2013. Increasing exposure to antibody-stimulating proteins and polysaccharides in vaccines is not associated with risk of autism. J Pediatr.', PM % '23545349', 'Estudio de casos y controles (1.008 niños)')

# --- vacunas el mismo día ---
ref('shneyer2009', 'Shneyer E y otros, 2009. Reduced rate of side effects associated with separate administration of MMR and DTaP-Hib-IPV vaccinations. Isr Med Assoc J.', PM % '20166340', 'Estudio de seguimiento (191 madres, Israel)')

# --- estudios epidemiológicos criticados ---
ref('madsen2002', 'Madsen KM y otros, 2002. A population-based study of measles, mumps, and rubella vaccination and autism. N Engl J Med.', PM % '12421889', 'Estudio de cohortes nacional (Dinamarca)')
ref('grimaldi2014', 'Grimaldi-Bensouda L y otros, 2014. Autoimmune disorders and quadrivalent human papillomavirus vaccination of young female subjects. J Intern Med.', PM % '24206418', 'Estudio de casos y controles (Francia)')
ref('mckeever2004', 'McKeever TM y otros, 2004. Vaccination and allergic disease: a birth cohort study. Am J Public Health.', PM % '15249303', 'Estudio de cohortes (Reino Unido)')
ref('fombonne2006', 'Fombonne E y otros, 2006. Pervasive developmental disorders in Montreal, Quebec, Canada: prevalence and links with immunizations. Pediatrics.', PM % '16818529', 'Estudio de prevalencia (27.749 niños, Canadá)')

# --- historia ---
ref('mckinlay1977', 'McKinlay JB, McKinlay SM, 1977. The questionable contribution of medical measures to the decline of mortality in the United States in the twentieth century. Milbank Mem Fund Q Health Soc. Sin resumen en PubMed: se usan las citas que reproduce «Tortugas hasta el final».', PM % '413067', 'Análisis histórico de mortalidad (citado a través del libro)')
ref('armstrong1999', 'Armstrong GL y otros, 1999. Trends in infectious disease mortality in the United States during the 20th century. JAMA.', PM % '9892452', 'Estudio descriptivo de mortalidad (EE. UU.)')
ref('mmwr1999', 'CDC, 1999. Achievements in public health, 1900-1999: control of infectious diseases. MMWR.', PM % '10458535', 'Organismo oficial (EE. UU.)')
ref('roush2007', 'Roush SW, Murphy TV, 2007. Historical comparisons of morbidity and mortality for vaccine-preventable diseases in the United States. JAMA.', PM % '18000199', 'Comparación histórica (EE. UU.)')
ref('vanpanhuis2013', 'van Panhuis WG y otros, 2013. Contagious diseases in the United States from 1888 to the present. N Engl J Med.', PMC % 'PMC4175560', 'Análisis de datos históricos (EE. UU.)')

# --- contaminación ---
ref('shah2007', 'Shah KV, 2007. SV40 and human cancer: a review of recent data. Int J Cancer.', PM % '17131333', 'Revisión')

# --- sarampión y anticuerpos maternos ---
ref('papania1999', 'Papania M y otros, 1999. Increased susceptibility to measles in infants in the United States. Pediatrics.', PM % '10545585', 'Estudio de cohortes retrospectivo (128 bebés)')
ref('leuridan2010', 'Leuridan E y otros, 2010. Early waning of maternal measles antibodies in era of measles elimination: longitudinal study. BMJ.', PM % '20483946', 'Estudio longitudinal (207 madres y bebés, Bélgica)')
ref('silfverdal2009', 'Silfverdal SA y otros, 2009. Breast-feeding and a subsequent diagnosis of measles. Acta Paediatr.', PM % '19133867', 'Estudio de cohortes (10.207 personas, Reino Unido)')

# --- tosferina ---
ref('christie1994', 'Christie CD y otros, 1994. The 1993 epidemic of pertussis in Cincinnati. Resurgence of disease in a highly immunized population of children. N Engl J Med.', PM % '8202096', 'Estudio de un brote (EE. UU.)')
ref('klein2012', 'Klein NP y otros, 2012. Waning protection after fifth dose of acellular pertussis vaccine in children. N Engl J Med.', PM % '22970945', 'Estudio de casos y controles (EE. UU.)')
ref('mcgirr2015', 'McGirr A, Fisman DN, 2015. Duration of pertussis immunity after DTaP immunization: a meta-analysis. Pediatrics.', PM % '25560446', 'Metaanálisis (11 estudios)')
ref('vygen2020', 'Vygen-Bonnet S y otros, 2020. Safety and effectiveness of acellular pertussis vaccination during pregnancy: a systematic review. BMC Infect Dis.', PM % '32054444', 'Revisión sistemática (22 estudios)')
ref('calendario', 'Ministerio de Sanidad. Calendario común de vacunación e inmunización a lo largo de toda la vida, 2026 (ver pestaña Calendario).', 'https://www.sanidad.gob.es/areas/promocionPrevencion/vacunaciones/calendario/docs/CalendarioVacunacion_Todalavida.pdf', 'Organismo oficial (España)')


def DT(texto, refs):
    for r in refs:
        assert r in R, r
    return {'t': texto, 'r': refs}

DEB = []

DEB.append({
 'id': 'placebo',
 'h': 'Con qué se comparan las vacunas en los ensayos',
 'q': '¿Se prueban las vacunas frente a un placebo inerte, como el suero salino?',
 'libro': [
  DT('«Tortugas hasta el final» (capítulo 1) sostiene que en los ensayos de las vacunas infantiles el grupo de comparación casi nunca recibe un placebo inerte, sino otra vacuna o un «placebo» con los demás componentes de la vacuna (por ejemplo, el adyuvante). Según el libro, así no se puede conocer la frecuencia real de efectos adversos, porque se compara una vacuna con algo que también puede causarlos.', ['tortugas']),
  DT('Pone dos ejemplos. En el gran ensayo de Rotarix, el placebo «consistía en todos los componentes de Rotarix, pero sin partículas de rotavirus», según una revisión clínica de la FDA que cita su documento de referencias. En el ensayo de la vacuna de la hepatitis A VAQTA (1992), el placebo llevaba hidróxido de aluminio y tiomersal, según el artículo original tal como lo cita ese documento.', ['tortugas', 'tortugasrefs']),
 ],
 'comp': [
  DT('Ensayo de Rotarix: 63.225 bebés recibieron la vacuna o placebo. En los 31 días siguientes a cada dosis hubo invaginación intestinal en 6 vacunados y en 7 del grupo placebo. El resumen publicado no describe qué llevaba el placebo. La revisión de la FDA que cita el libro está alojada en Google Drive y no se ha abierto (pendiente).', ['ruizpalacios2006']),
  DT('Ensayo de RotaTeq: 34.035 bebés vacunados y 34.003 con placebo; invaginación en 12 y 15 respectivamente durante el año siguiente a la primera dosis. Tampoco el resumen describe el placebo. En otro ensayo de RotaTeq, el documento de referencias del libro cita que «el placebo era idéntico a la vacuna salvo que no contenía los virus ni trazas de tripsina»; esa frase no figura en el resumen de PubMed.', ['vesikari2006', 'block2007', 'tortugasrefs']),
  DT('Ensayo de la hepatitis A (1992): 1.037 niños, doble ciego y controlado con placebo. La composición del placebo (300 µg de aluminio y tiomersal) solo la hemos visto en la cita del documento de referencias del libro; el artículo completo no está en abierto (pendiente). VAQTA no está entre las vacunas del calendario común de esta web.', ['werzberger1992', 'tortugasrefs']),
 ],
 'web': [
  DT('Hemos revisado las secciones 4.8 y 5.1 de las fichas técnicas de 47 vacunas de esta web en CIMA (las dos de Comirnaty están en la web de la EMA y no se revisaron así; la sección 5.1 de Diftavax vino vacía). La palabra «placebo» aparece en 25 de ellas. Solo 4 dicen que se usó suero salino: Enflonsia, Trumenba y Triaxis (en un estudio de 48 embarazadas) como grupo de comparación, y Prevenar 20 para mantener el ciego frente a una segunda vacuna. Ninguna ficha dice que el placebo llevara adyuvante. En la mayoría no se describe qué contenía.', ['fichas']),
  DT('Varias vacunas se compararon con otra vacuna en lugar de con placebo. La ficha de Gardasil 9 lo dice expresamente: «No fue aceptable la utilización de placebo», y el ensayo principal la comparó con la vacuna anterior de 4 tipos. Prevenar 20 se comparó con Prevenar 13. Beyfortus se comparó con palivizumab en uno de sus ensayos y con placebo en otros. En las fichas de las hexavalentes (Hexyon, Infanrix hexa, Vaxelis) no se describe ningún ensayo de la propia vacuna con placebo.', ['fichas']),
  DT('Cuando hay placebo, la ficha da las cifras de los dos grupos. Por ejemplo, RotaTeq: reacción adversa en el 47 % de los vacunados y en el 45,8 % del grupo placebo; efectos graves en el 0,1 % y el 0,2 %. Rotarix en prematuros: efectos graves en el 5,1 % frente al 6,8 %.', ['fichas']),
 ],
 'otros': [
  DT('Un panel de expertos de la OMS explica que, cuando ya existe una vacuna eficaz, dejar a un grupo sin ella (con placebo) es controvertido por motivos éticos, y solo lo considera aceptable en cuatro situaciones concretas. Es la razón habitual para comparar una vacuna nueva con otra ya autorizada.', ['rid2014']),
 ],
 'balance': 'El libro acierta en que muchas fichas no dicen qué llevaba el placebo y en que varias vacunas se probaron frente a otra vacuna: eso mide la diferencia entre ambas, no el efecto frente a no vacunarse. Hay razones éticas documentadas para hacerlo así. La idea del libro de que el «placebo» sin antígeno causó los efectos vistos en el grupo de comparación es una hipótesis: no hemos encontrado datos que permitan comprobarla en un sentido ni en otro.',
 'pend': ['Revisiones clínicas de la FDA sobre Rotarix y RotaTeq citadas por el libro (alojadas en Google Drive; no se han abierto).', 'Texto completo de Werzberger 1992 (NEJM, no está en abierto).'],
})

DEB.append({
 'id': 'notificacion',
 'h': 'Efectos adversos que no se notifican',
 'q': '¿Cuántos efectos adversos llegan a los sistemas de farmacovigilancia?',
 'libro': [
  DT('«Tortugas hasta el final» (capítulo 3) sostiene que los sistemas de notificación voluntaria, como el VAERS de EE. UU., recogen solo una pequeña parte de los efectos adversos y que por eso no sirven para saber con qué frecuencia ocurren. Cita un proyecto de Harvard Pilgrim financiado por el Gobierno de EE. UU. que intentó automatizar la notificación.', ['tortugas']),
 ],
 'comp': [
  DT('El informe final de ese proyecto (Lazarus y otros, 2011) dice que, en 376.452 personas que recibieron 1,4 millones de dosis, el sistema automático identificó 35.570 posibles reacciones (2,6 % de las vacunaciones). Son posibles reacciones detectadas en la historia clínica, no casos confirmados. El informe afirma que «se notifican menos del 1 % de los efectos adversos de las vacunas» y que la evaluación prevista no pudo hacerse porque los contactos necesarios en los CDC ya no estaban disponibles y no respondieron.', ['lazarus2011']),
 ],
 'otros': [
  DT('Una revisión sistemática de 37 estudios sobre medicamentos en general (no solo vacunas) calculó que, de mediana, no se notifica el 94 % de las reacciones adversas. En atención primaria, en cinco estudios, la infranotificación fue del 95 % para todas las reacciones y del 80 % para las graves.', ['hazell2006']),
  DT('Los responsables del VAERS (FDA y CDC) reconocen sus límites: calidad variable de los informes, notificación sesgada, infranotificación e imposibilidad de saber si la vacuna causó el problema en cada caso. Su función es detectar señales de alarma y generar hipótesis, no calcular frecuencias.', ['varricchio2004']),
  DT('El informe del Instituto de Medicina de EE. UU. de 2013 dice, según la cita del libro, que los sistemas de vigilancia «funcionan muy bien para detectar efectos adversos que aparecen a corto plazo».', ['iom2013', 'tortugasrefs']),
 ],
 'balance': 'Las dos partes coinciden en que la notificación voluntaria recoge una fracción pequeña de los efectos adversos y en que no sirve para calcular su frecuencia. Por eso las frecuencias de las fichas técnicas proceden de ensayos clínicos y de estudios activos. El informe de Lazarus da la cifra de «menos del 1 %» como dato de contexto; no es un resultado medido en su propio proyecto.',
 'practico': 'En España puedes comunicar tú mismo cualquier efecto adverso, aparezca o no en el prospecto. Según los prospectos, puedes hacerlo con tu médico, farmacéutico o enfermero, o directamente en el Sistema Español de Farmacovigilancia: www.notificaRAM.es.',
 'pend': [],
})

DEB.append({
 'id': 'causalidad',
 'h': 'Lo que aún no se sabe sobre algunos efectos adversos',
 'q': '¿Está estudiado si las vacunas causan cada efecto adverso que se les atribuye?',
 'libro': [
  DT('«Tortugas hasta el final» (capítulo 2) sostiene que se ha investigado poco cómo podrían producirse los efectos adversos graves y que el gran informe de 2011 del Instituto de Medicina de EE. UU. (IOM) no pudo decidir sobre la mayoría de los que revisó.', ['tortugas']),
 ],
 'comp': [
  DT('Según las citas del informe que reproduce el documento de referencias del libro: el IOM revisó 158 parejas de vacuna y efecto adverso. Las pruebas apoyaban de forma convincente una relación causal en 14 y la favorecían en 4; favorecían rechazarla en 5. En «la gran mayoría» las pruebas eran insuficientes para aceptarla o rechazarla. El informe añade que la epidemiología no puede detectar riesgos muy pequeños ni grupos de personas especialmente susceptibles.', ['iom2011', 'tortugasrefs']),
 ],
 'otros': [
  DT('Una revisión sistemática de 2021 (338 estudios), que actualiza otra de la agencia AHRQ de EE. UU., encontró pocas asociaciones entre las vacunas y efectos adversos graves. Con evidencia alta: la triple vírica no aumenta el autismo y sí aumenta las convulsiones por fiebre. Los autores reconocen que los efectos raros son difíciles de estudiar y que, para varias vacunas nuevas, las pruebas eran insuficientes.', ['gidengil2021']),
 ],
 'balance': '«Pruebas insuficientes» no significa que haya riesgo ni que no lo haya: significa que no se sabe. Ambas fuentes coinciden en que los efectos muy raros son difíciles de estudiar.',
 'pend': ['Informe del IOM de 2011: no se pudo abrir (bloqueo de la web de las National Academies). Las cifras proceden de las citas del libro.'],
})

DEB.append({
 'id': 'calendario',
 'h': 'El calendario completo y los niños no vacunados',
 'q': '¿Se ha estudiado la seguridad del calendario entero o se ha comparado a niños vacunados con no vacunados?',
 'libro': [
  DT('«Tortugas hasta el final» (capítulo 6) sostiene que cada vacuna se estudia por separado y que no hay estudios que comparen la salud de niños totalmente vacunados con la de niños sin ninguna vacuna, ni del efecto acumulado del calendario completo. Pone como ejemplo el aluminio: un ensayo de una vacuna nueva no puede detectar efectos de su acumulación a largo plazo, que según el libro «aún no se conocen bien».', ['tortugas']),
 ],
 'comp': [
  DT('Según las citas del informe del IOM de 2013 que reproduce el documento de referencias: «los elementos clave del calendario completo […] no se han examinado sistemáticamente», y «ningún estudio ha comparado» a niños sin vacunar con niños con todas las vacunas. El mismo informe dice que no encontró pruebas de que el calendario no sea seguro, que un ensayo con un grupo sin vacunar no sería ético y que los niños no vacunados se benefician de la protección de los vacunados, lo que sesga las comparaciones. Recomendó usar la base de datos de seguridad de vacunas de EE. UU. (VSD), donde hacia un 1 % de los niños de 2 años no estaban vacunados.', ['iom2013', 'tortugasrefs']),
 ],
 'otros': [
  DT('Un estudio de 323.247 niños de esa base de datos (EE. UU.) encontró que el 48,7 % había ido con retraso en alguna vacuna antes de los 2 años. Los niños con retraso tuvieron menos visitas en consulta (razón de tasas 0,89) y más ingresos en el hospital (1,21) que los vacunados a tiempo. Es un estudio de uso de servicios sanitarios, no de enfermedades concretas.', ['glanz2013']),
  DT('Un estudio de casos y controles con 1.008 niños sumó todos los antígenos que cada niño había recibido con las vacunas hasta los 2 años y no encontró relación con el autismo.', ['destefano2013']),
  DT('Sobre el aluminio acumulado: un estudio de 1,2 millones de niños daneses midió el aluminio total recibido con las vacunas hasta los 2 años y no vio más enfermedades crónicas; una revisión de estudios en animales pide más investigación para fijar el nivel seguro. Están en la ficha del aluminio, en la pestaña Ingredientes.', ['andersson2025', 'masson2022']),
 ],
 'balance': 'Es cierto, y el propio IOM lo dice, que no existe un estudio publicado que compare a niños totalmente vacunados con niños sin ninguna vacuna, y que el calendario completo no se ha examinado como un todo. El IOM explica por qué es difícil hacerlo y concluye que no tiene pruebas de que el calendario sea inseguro. Hay estudios parciales (antígenos acumulados, aluminio acumulado, niños con retraso en las vacunas), que no sustituyen esa comparación. Hay un borrador sin publicar que compara niños con y sin vacunas: ver el tema siguiente, sobre el estudio de Henry Ford.',
 'pend': ['Informe del IOM de 2013: no se pudo abrir (bloqueo de la web de las National Academies). Las citas proceden del documento de referencias del libro.'],
})

SEN = 'https://www.hsgac.senate.gov/wp-content/uploads/'
ref('lamerato2020', 'Lamerato L, Chatfield A, Tang A, Zervos M (Henry Ford Health System y Wayne State University). Impact of Childhood Vaccination on Short and Long-Term Chronic Health Outcomes in Children: A Birth Cohort Study. Borrador sin fecha ni publicación, no revisado por otros científicos; según Michigan Public, terminado en 2020. Copia incorporada al registro de la audiencia del Senado de EE. UU. del 9/9/2025.', SEN + 'Entered-into-hearing-record-Impact-of-Childhood-Vaccination-on-Short-and-Long-Term-Chronic-Health-Outcomes-in-Children-A-Birth-Cohort-Study.pdf', 'Borrador de estudio sin publicar')
ref('siri2025', 'Siri A, 5/9/2025. Declaración escrita para la audiencia «How the Corruption of Science has Impacted Public Perception and Policies Regarding Vaccines», Subcomité Permanente de Investigaciones del Senado de EE. UU. (presidente: Ron Johnson), 9/9/2025.', SEN + 'Siri-Testimony-1.pdf', 'Testimonio ante el Senado (abogado)')
ref('henryford2025', 'Henry Ford Health, 2025. Fact-Check: Debunking the Top Myths Around Viral «Vaccine Study». Nota de prensa.', 'https://www.henryford.com/news/2025/09/henry-ford-health-vaccine-study-fact-check', 'Institución donde se hizo el estudio')
ref('sciencefeedback2025', 'Science Feedback, 22/9/2025. Henry Ford study used to promote misinformation about vaccine safety. Recoge el análisis del bioestadístico Jeffrey Morris (Universidad de Pensilvania) y del infectólogo Jake Scott (Stanford).', 'https://science.feedback.org/review/significant-flaws-henry-ford-study-childhood-vaccines-harm/', 'Organización de verificación de datos')
ref('michiganpublic2025', 'Cwiek S, 6/11/2025. Henry Ford Health didn\'t publish a vaccine study. Was it «buried» or just «rejected science»? Michigan Public (radio pública, NPR).', 'https://www.michiganpublic.org/health/2025-11-06/henry-ford-health-didnt-publish-a-vaccine-study-was-it-buried-or-just-rejected-science', 'Reportaje periodístico')

DEB.append({
 'id': 'henryford',
 'h': 'El estudio de Henry Ford: niños vacunados frente a no vacunados',
 'q': '¿Qué dice el estudio sin publicar que presentó Aaron Siri en el Senado de EE. UU.?',
 'libroLab': 'Lo que dice quien lo presentó',
 'libro': [
  DT('El abogado Aaron Siri presentó el estudio en una audiencia del Senado de EE. UU. el 9 de septiembre de 2025. En su declaración escrita se describe como socio director de un despacho con «una gran práctica centrada en vacunas», que incluye cientos de demandas por daños de vacunas y contra agencias sanitarias. Cuenta que en 2017 él y la organización ICAN, a la que representa su despacho, pidieron al doctor Marcus Zervos, jefe de enfermedades infecciosas de Henry Ford Health, que comparara a niños vacunados y no vacunados, y que recibió el estudio terminado a principios de 2020.', ['siri2025']),
  DT('Siri sostiene que el estudio es sólido, que sus análisis de sensibilidad confirman los resultados y que no se envió a publicar por sus resultados: según él, la doctora Lamerato «no quería incomodar a los médicos» y el doctor Zervos «no quería perder su trabajo». Es su versión; los autores no han dado la suya en público (Michigan Public les pidió comentarios y no respondieron).', ['siri2025', 'michiganpublic2025']),
 ],
 'compLab': 'Lo que dice el borrador (leído completo)',
 'comp': [
  DT('Diseño: 18.468 niños nacidos entre 2000 y 2016 y afiliados al seguro de Henry Ford en Detroit (EE. UU.), seguidos desde el nacimiento hasta que dejaban el seguro o hasta finales de 2017. 1.957 no recibieron ninguna vacuna y 16.511 recibieron al menos una (mediana de 18 vacunas). Datos de historias clínicas y del registro de vacunas de Michigan. Sin financiación externa. Excluye a niños con enfermedades congénitas.', ['lamerato2020']),
  DT('Resultado principal: tras ajustar por sexo, raza, peso al nacer, prematuridad y problemas en el parto, los vacunados tuvieron 2,54 veces más riesgo de que se les diagnosticara alguna enfermedad crónica (intervalo 2,16 a 2,97). Por enfermedades: asma 4,29; enfermedades atópicas 3,03; autoinmunes 5,96 (con solo 2 casos entre los no vacunados); trastornos del neurodesarrollo 5,53 (9 casos entre los no vacunados), entre ellos retraso del desarrollo 3,28 y trastornos del habla 4,47. Las otitis fueron 7 veces más frecuentes. A los 10 años, el 43 % de los vacunados y el 83 % de los no vacunados seguían sin ninguna enfermedad crónica diagnosticada.', ['lamerato2020']),
  DT('Sin diferencias: cáncer, alergia alimentaria, trastornos neurológicos, convulsiones (tras el ajuste), salud mental (tras el ajuste) y autismo (23 casos en vacunados y 1 en no vacunados; riesgo 0,62, intervalo 0,10 a 3,69). TDAH: 262 casos en vacunados y ninguno en no vacunados, por lo que no se pudo calcular el riesgo; lo mismo con la diabetes (42 frente a 0).', ['lamerato2020']),
  DT('Diferencias entre los grupos que el propio borrador recoge: los vacunados tenían más prematuridad (6 % frente a 2 %) y más bajo peso al nacer; se les siguió el doble de tiempo (mediana de 970 días frente a 461), e iban más al médico (7 visitas al año frente a 2; casi 5 en los no vacunados que tenían una enfermedad crónica).', ['lamerato2020']),
  DT('Cómo lo tratan los autores: repitieron el análisis solo con niños seguidos al menos 1, 3 y 5 años (riesgo de 2,84 a 4,05) y solo con niños que tuvieron al menos una visita (1,87). Reconocen como limitaciones que es un estudio retrospectivo, que no pueden descartar factores no medidos, que no tenían datos socioeconómicos, de dieta ni de estilo de vida, y que los niños no vacunados usan menos la sanidad, lo que «podría introducir un sesgo». Concluyen: «Nuestros resultados preliminares no pueden probar causalidad y merecen más investigación».', ['lamerato2020']),
  DT('Es un borrador: algunas cifras del resumen no coinciden con sus tablas (por ejemplo, autoinmunes 4,79 en el resumen y 5,96 en la tabla; asma 4,25 y 4,29).', ['lamerato2020']),
 ],
 'otros': [
  DT('Henry Ford Health dice que el borrador «no demostró nada»: la primera revisión interna encontró «graves fallos en los datos y la metodología» y se abandonó. Cita como problema comparar grupos de tamaños muy distintos, seguidos durante tiempos diferentes y con características de partida distintas. Niega haberlo ocultado: «simplemente se rechazó por fallos científicos». Según Michigan Public, su responsable clínico afirma que los datos estaban incompletos y que el análisis no era el adecuado, la institución dice que el borrador se filtró y ha enviado un requerimiento a los autores de un documental sobre el estudio.', ['henryford2025', 'michiganpublic2025']),
  DT('Críticas de expertos externos, recogidas por Science Feedback y Michigan Public. Un niño que va 7 veces al año al médico tiene más ocasiones de recibir un diagnóstico que uno que va 2 veces; el TDAH, por ejemplo, suele requerir varias visitas para diagnosticarse (Jeffrey Morris). Que no hubiera ni un caso de TDAH entre unos 1.900 niños no vacunados es «muy improbable» salvo que no se diagnosticaran (Jake Scott). Las otitis, 7 veces más frecuentes, apuntan en la misma dirección, porque no hay pruebas de que las vacunas las aumenten (Scott). Repetir el análisis con niños seguidos 5 años no lo corrige, porque en ese grupo los vacunados eran unas 20 veces más y llegaban a la edad en que se diagnostican esos trastornos (Morris). Morris propone comparar grupos emparejados por año de nacimiento y con el mismo seguimiento.', ['sciencefeedback2025', 'michiganpublic2025']),
  DT('Un dato independiente sobre el uso de la sanidad: en un estudio de 323.247 niños de EE. UU., los que iban con retraso en sus vacunas tuvieron menos visitas en consulta que los vacunados a tiempo (razón 0,89). Ese estudio no incluye solo a niños sin ninguna vacuna.', ['glanz2013']),
  DT('Un estudio publicado con 1,2 millones de niños daneses midió el aluminio recibido con las vacunas hasta los 2 años y no encontró más asma, alergias, enfermedades autoinmunes ni trastornos del neurodesarrollo. No compara vacunados con no vacunados, sino distintas cantidades de exposición.', ['andersson2025']),
 ],
 'balance': 'El borrador aborda la pregunta que el IOM dejó abierta en 2013: comparar a niños sin ninguna vacuna con niños vacunados. Pero no se ha publicado ni revisado por otros científicos, y sus propios autores lo llaman preliminar y dicen que no prueba causalidad. Los dos grupos difieren en visitas al médico, en tiempo de seguimiento y en riesgo al nacer, y eso puede producir más diagnósticos en los vacunados aunque su salud fuera la misma. Los autores intentaron corregirlo; Henry Ford Health y los expertos citados consideran insuficientes esas correcciones. Si se ocultó por sus resultados o se descartó por sus fallos es una disputa entre Siri y la institución que no podemos comprobar. Con lo disponible, el estudio no permite saber si las vacunas causan esas enfermedades.',
 'pend': ['El documental «An Inconvenient Study» no se ha visto.', 'Los análisis originales de Jeffrey Morris (en X y en The Conversation) no se han abierto; se citan a través de Science Feedback y Michigan Public.', 'El borrador no indica cuántos niños de cada grupo entraron en los análisis de 1, 3 y 5 años.'],
})

JIM = 'https://journalofindependentmedicine.org/'
ref('mitteldorf2026', 'Mitteldorf J, Hooker B, 18/11/2026. Health Correlates of Vaccination: Lessons from Florida\'s Medicaid Data. Journal of Independent Medicine, vol. 2, n.º 6. doi:10.71189/JIM/2026/V02N06A06. Leído solo el resumen: el texto completo exige registrarse.', JIM + 'articles/v02n06a06/', 'Estudio retrospectivo (EE. UU.), revista de la Independent Medical Alliance')
ref('hulscher2026', 'Hulscher N, 19/11/2026. «Breaking study: over 3x higher autism rates in children who took multiple MMR and hepatitis B vaccinations compared to unvaccinated children». The Focal Points (Substack de Peter McCullough).', 'https://www.thefocalpoints.com/p/breaking-study-over-3x-higher-autism', 'Blog')
ref('hulscher2026r', 'Hulscher N, Leake JS, Troupe S, Rogers C, Cosgrove K, Mead MN, Craven B, Radetich M, Wakefield A, McCullough PA, 13/5/2026. Determinants of Autism Spectrum Disorder. Journal of Independent Medicine, vol. 2, n.º 3. doi:10.71189/JIM/2026/V02N03A05. Leído solo el resumen.', JIM + 'articles/v02n03a05/', 'Revisión narrativa')
ref('defender2026', 'Baletti B, 19/11/2026. Study of 14,000 Children Links Vaccination to Higher Rates of Chronic Illness. The Defender (web de noticias de Children\'s Health Defense); leído en la copia de Aletho News.', 'https://alethonews.com/2026/11/20/study-of-14000-children-links-vaccination-to-higher-rates-of-chronic-illness/', 'Prensa de una organización crítica (CHD)')
ref('ima2026', 'Independent Medical Alliance, 18/11/2026. Journal of Independent Medicine Closes 2026 by Challenging Old Assumptions… (presentación del número de noviembre).', 'https://imahealth.org/journal-of-independent-medicine-challenging-old-assumptions/', 'Editorial de la revista')
ref('jim2026', 'Journal of Independent Medicine. About / Editors (página de presentación de la revista). Consultada el 8/12/2026.', JIM + 'about/', 'Presentación de la revista')
ref('hooker2020', 'Hooker BS, Miller NZ, 2020. Analysis of health outcomes in vaccinated and unvaccinated children: Developmental delays, asthma, ear infections and gastrointestinal disorders. SAGE Open Med.', PM % '32537156', 'Estudio observacional (EE. UU.)')
ref('wakefield1998', 'Wakefield AJ y otros, 1998. Ileal-lymphoid-nodular hyperplasia, non-specific colitis, and pervasive developmental disorder in children. Lancet. Artículo retirado por la revista (así figura en PubMed).', PM % '9500320', 'Serie de 12 casos (artículo retirado)')
ref('sciencefeedback2025b', 'Science Feedback, 31/1/2025. Flawed analysis of Florida Medicaid data used to promote false claim that vaccines cause autism. Analiza el estudio de Mawson y otros publicado en Science, Public Health Policy and the Law.', 'https://science.feedback.org/review/flawed-analysis-florida-medicaid-data-used-promote-false-claim-vaccines-cause-autism/', 'Verificador de datos')

DEB.append({
 'id': 'florida',
 'h': 'El estudio de Medicaid de Florida (2026): vacunas, autismo, asma y TDAH',
 'q': '¿Qué encontraron Mitteldorf y Hooker en los historiales de 14.235 niños de Florida?',
 'libroLab': 'Lo que dice quien lo difunde',
 'libro': [
  DT('El blog The Focal Points, de Peter McCullough, lo presentó el 19 de noviembre de 2026 como «estudio de última hora» con este titular: más de 3 veces más autismo en los niños que recibieron varias dosis de triple vírica y de hepatitis B que en los no vacunados. Lo firma Nicolas Hulscher, que se presenta como epidemiólogo y administrador de la Fundación McCullough.', ['hulscher2026']),
  DT('Cifras que da el blog: 14.235 niños, de ellos 4.532 sin ninguna vacuna registrada, seguidos de 1990 a 2010 (156.585 años-paciente). Autismo, frente a niños sin vacunas registradas: +64 % con una dosis de triple vírica, +95 % con una de triple vírica y una de hepatitis B y +218 % en la categoría con más dosis de ambas. Con la vacuna de la gripe, 4 veces más asma y 3 veces más autismo. Infecciones respiratorias diagnosticadas cada año: 47 % en los totalmente vacunados frente a 21 % en los no vacunados. Retraso del desarrollo: +150 % en los más vacunados.', ['hulscher2026']),
  DT('El blog reconoce que, al tener en cuenta las visitas al médico, el aumento del autismo se mantuvo solo «en algunas comparaciones»: con la triple vírica y la hepatitis B, en los niños con exactamente 3 revisiones al año, y con la de la gripe, en los niños con 1 o 2.', ['hulscher2026']),
  DT('El blog dice que el resultado coincide con otros 12 estudios de vacunados frente a no vacunados reunidos en una revisión propia, «Determinants of Autism Spectrum Disorder». Esa revisión la firman Hulscher, McCullough y otros, entre ellos Andrew Wakefield; según su resumen, de 136 estudios sobre vacunas o sus componentes, 29 no encontraron relación con el autismo u otros trastornos del neurodesarrollo y 107 «infirieron un posible vínculo».', ['hulscher2026', 'hulscher2026r']),
 ],
 'compLab': 'Lo que dice el resumen del estudio (el texto completo no se ha podido leer)',
 'comp': [
  DT('Autores y revista: Josh Mitteldorf y Brian Hooker, publicado el 18 de noviembre de 2026 en el Journal of Independent Medicine. Datos de Medicaid de Florida (el seguro público para familias con pocos ingresos) de 1990 a 2010: 14.235 niños con historial completo desde el nacimiento hasta los 10 años y nueve diagnósticos estudiados.', ['mitteldorf2026']),
  DT('Cómo intentan corregir el sesgo de las visitas al médico: agrupan cada año de cada niño según el número de revisiones del niño sano registradas, y comparan vacunados y no vacunados solo dentro de cada grupo. Así, dicen, igualan la tendencia a ir al médico.', ['mitteldorf2026']),
  DT('Resultados que da el resumen: las vacunas con resultados «menos perjudiciales» fueron la DTP-Hib, la del papiloma y la neumocócica; las «más perjudiciales», la de la gripe, la triple vírica y las combinaciones de difteria y tétanos. La de la gripe tuvo la correlación más alta con el total de diagnósticos (R = 0,172) y se asoció con 4 veces más asma y 3 veces más autismo. Los totalmente vacunados tuvieron más diagnósticos de infección respiratoria (47 % frente a 21 % al año). El número total de vacunas se asoció con más del doble de TDAH, autismo y asma, y con más diagnósticos en 8 de las 9 enfermedades.', ['mitteldorf2026']),
  DT('Más datos, según The Defender, la web de noticias de Children\'s Health Defense: 9.703 niños tenían al menos una vacuna registrada y 4.532 ninguna. En total hubo 4.360 diagnósticos de asma, 2.267 de TDAH, 4.411 de retraso del desarrollo y 152 de autismo. El estudio también vio asociaciones en sentido contrario: menos otitis con las vacunas de la hepatitis A y de la gripe, y menos TDAH con la del Hib; los autores piden prudencia porque podrían deberse al mismo sesgo.', ['defender2026']),
  DT('Limitaciones que reconocen los propios autores (según The Defender): el estudio no puede demostrar causa y puede haber factores de confusión; por ejemplo, un niño con asma tiene más motivos para recibir la vacuna de la gripe. Como los datos van por años y no por fechas, no siempre saben si la vacuna fue antes que el diagnóstico. Los datos pueden estar incompletos porque los niños pueden recibir atención fuera de Medicaid. No hay datos de semanas de gestación ni de salud de la madre. En aquellos años el autismo y el TDAH se diagnosticaban menos y el calendario tenía la mitad de vacunas. Llaman a sus resultados «sugerentes, no definitivos» y piden repetir el análisis con datos más amplios y completos. La propia revista, al presentar el número, advierte que por ser observacional sus correlaciones no demuestran causa.', ['defender2026', 'ima2026']),
  DT('Lo que no hemos podido ver: los intervalos de confianza, cuántos niños hay en cada grupo de revisiones, cómo se decidió exactamente quién estaba vacunado y quién financió el estudio.', ['mitteldorf2026']),
 ],
 'otros': [
  DT('Quién lo firma. The Defender presenta a Josh Mitteldorf como investigador independiente y a Brian Hooker como director científico de Children\'s Health Defense, la organización que edita esa web.', ['defender2026']),
  DT('En un estudio anterior de 2020 sobre niños vacunados y no vacunados, Hooker declaró ser asesor científico pagado de Focus for Health, miembro del patronato de Children\'s Health Defense y contratista pagado de esa organización, y padre de un hijo con autismo. Ese estudio de 2020, con datos de tres consultas de EE. UU., asoció la vacunación en el primer año con más retraso del desarrollo (OR 2,18), asma (OR 4,49) e infecciones de oído (OR 2,13); sus autores advierten que solo permitía calcular asociaciones sin ajustar.', ['hooker2020']),
  DT('La revista la edita la Independent Medical Alliance (antes FLCCC Alliance). Se presenta como revisada por otros científicos y dice que funcionará sin financiación de farmacéuticas ni de agencias gubernamentales.', ['jim2026']),
  DT('Andrew Wakefield, coautor de la revisión que cita el blog, firmó el artículo de 1998 en The Lancet sobre la triple vírica, que la revista retiró.', ['wakefield1998', 'hulscher2026r']),
  DT('No hemos encontrado críticas publicadas de este estudio de 2026. Sí las hay de un análisis anterior con datos de Medicaid de Florida (Mawson y otros, 2025, niños nacidos de 1999 a 2002), que también asoció las vacunas con trastornos del neurodesarrollo. Science Feedback le reprochaba tres cosas: no tener en cuenta que los niños vacunados van más al médico; decidir quién estaba vacunado solo por las facturas a Medicaid, de modo que un niño vacunado por otro programa público (Vaccines for Children) podía contarse como no vacunado; y contar solo los diagnósticos hechos entre los 5 y los 9 años. Añade que ese análisis lo financió el National Vaccine Information Center, una organización que Science Feedback describe como contraria a las vacunas.', ['sciencefeedback2025b']),
  DT('Qué cambia en el estudio de 2026, según su resumen: sí intenta corregir las visitas al médico (agrupando por revisiones del niño sano) y cuenta los diagnósticos desde el nacimiento hasta los 10 años. Los propios autores reconocen que los niños pueden recibir atención fuera de Medicaid; sin el texto completo no sabemos cuántos de los «no vacunados» podrían estar vacunados por otra vía.', ['mitteldorf2026', 'sciencefeedback2025b']),
  DT('Estudios grandes con otros resultados: 657.461 niños daneses sin más autismo con la triple vírica (HR 0,93; intervalo 0,85 a 1,02), tampoco en hermanos de niños con autismo; 1,2 millones de niños daneses sin más asma, alergias, enfermedades autoinmunes ni trastornos del neurodesarrollo según el aluminio recibido con las vacunas. Ninguno de los dos compara con niños sin ninguna vacuna.', ['hviid2019', 'andersson2025']),
 ],
 'balance': 'Es un estudio publicado con un diseño que intenta corregir el sesgo más criticado en estos trabajos, el de las visitas al médico, y encuentra asociaciones entre vacunas y varios diagnósticos. Pero no hemos podido leer el texto completo: no sabemos con qué margen de error se calcula cada cifra, cómo se clasificó a los vacunados ni quién lo pagó, y hay pocos casos de autismo (152 en total). Los propios autores lo llaman «sugerente, no definitivo». Uno de ellos es director científico de Children\'s Health Defense, lo difunde la Fundación McCullough y lo publica la revista de una organización que se presenta como independiente de farmacéuticas y gobiernos. Eso no invalida los datos; es la misma información que esta web da de los estudios pagados por fabricantes (ver la pestaña Financiación). Los estudios grandes de Dinamarca no encuentran relación entre la triple vírica y el autismo.',
 'pend': ['Texto completo del estudio: la revista exige registrarse y no hemos creado una cuenta. Si nos lo pasas en PDF, lo leemos y completamos este apartado.', 'Financiación y conflictos de interés declarados en el estudio de 2026 (están en el texto completo).', 'Críticas publicadas a este estudio concreto: no hemos encontrado ninguna a 8 de diciembre de 2026. Un buscador atribuye una crítica a un «profesor Morris», pero no hemos encontrado dónde se publicó.', 'Texto completo de la revisión «Determinants of Autism Spectrum Disorder», incluida su tabla 4 con los 12 estudios de vacunados frente a no vacunados.'],
})

ref('andersson2025c', 'Annals of Internal Medicine, 2025. Correction: Aluminum-Adsorbed Vaccines and Chronic Diseases in Childhood. Ann Intern Med 2025;178(10):1527. El artículo publicado dice: «corregido el 17 de julio de 2025 para incluir la versión correcta del material suplementario».', PM % '40674587', 'Corrección publicada por la revista')
ref('annals2025', 'Comentarios de lectores (15/7/2025 a 9/3/2026), respuestas de los autores (22/7 y 11/8/2025) y respuesta de los editores (Christine Laine, 11/8/2025) al artículo de Andersson y otros, en la web de Annals of Internal Medicine. Texto copiado por un lector de la web el 8/12/2026.', 'https://www.acpjournals.org/doi/10.7326/ANNALS-25-00997', 'Comentarios y respuestas publicados por la revista')
ref('andersson2025s', 'Andersson NW y otros, 2025. Supplementary Material de «Aluminum-adsorbed vaccines and chronic diseases in childhood» (21 páginas, sin corrección editorial de la revista). PDF descargable en la página del artículo. Leído completo: es la versión corregida, con 5.200 casos del neurodesarrollo, igual que el texto principal.', 'https://www.acpjournals.org/doi/10.7326/ANNALS-25-00997', 'Material suplementario del estudio danés')
ref('jablonowski2026', 'Jablonowski K, Hooker B, 2026. Neurodevelopmental Disorder Associated with Aluminum-Adsorbed Vaccines: Reanalysis of Data from a Danish Nationwide Cohort Study. Integr Med (Encinitas) 25(4):10-14. Texto completo en PMC.', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13567156/', 'Reanálisis de cifras publicadas')

DEB.append({
 'id': 'aluminiodk',
 'h': 'El gran estudio danés del aluminio (2025): lo que dice y todas sus críticas',
 'q': '¿Descarta el estudio de 1,2 millones de niños que el aluminio de las vacunas aumente el autismo, el asma o las enfermedades autoinmunes?',
 'compLab': 'Lo que dice el estudio (texto completo)',
 'comp': [
  DT('Quién y cómo: Niklas Worm Andersson, Ingrid Bech Svalgaard, Stine Skovbo Hoffmann y Anders Hviid (Statens Serum Institut y Universidad de Copenhague), en Annals of Internal Medicine, julio de 2025. Todos los niños nacidos en Dinamarca de 1997 a 2018 y vivos a los 2 años: 1.224.176. Suman el aluminio de las vacunas puestas hasta los 2 años según las fichas de cada vacuna (de 0,125 a 1 mg por dosis) y siguen a los niños de los 2 a los 5 años. Cuentan 50 enfermedades crónicas: 36 autoinmunes, 9 atópicas o alérgicas y 5 del neurodesarrollo, a partir de diagnósticos registrados en el hospital o, para algunas alergias y el TDAH, de recetas de farmacia.', ['andersson2025']),
  DT('Por qué así: la cantidad de aluminio cambió con los años por decisiones del programa nacional (la vacuna del neumococo desde 2007, cambios de marca por falta de existencias), no por decisión de cada familia. Comparan cuánto aluminio recibió cada niño y ajustan por año y estación de nacimiento, sexo, prematuridad, peso, visitas al médico de familia antes de los 2 años, edad, país de origen, tabaco, enfermedades y medicamentos de la madre, y renta.', ['andersson2025']),
  DT('A quién compara: la mediana fue de 3 mg (de 0 a 4,5 mg). Solo 15.237 niños (1,2 %) no recibieron ninguna vacuna con aluminio; el 81,7 % de ellos estaba en el tercio con menos visitas al médico de familia (frente a un 32 % a 34 % de los vacunados) y tenían rentas más bajas. Ningún niño nacido entre 1997 y 2001 recibió más de 3 mg.', ['andersson2025']),
  DT('Resultados por cada miligramo más de aluminio: enfermedades autoinmunes 0,98 (0,94 a 1,02); atópicas o alérgicas 0,99 (0,98 a 1,01); del neurodesarrollo 0,93 (0,90 a 0,97). Asma 0,96 (0,94 a 0,98; 28.346 casos); dermatitis atópica 1,02 (1,00 a 1,04); espectro autista 0,93 (0,89 a 0,97; 4.806 casos); TDAH 0,90 (0,84 a 0,96; 1.580 casos); Asperger 1,13 (0,89 a 1,44); autismo atípico 0,94 (0,79 a 1,12). Siguiendo hasta los 8 años: espectro autista 0,95 (12.126 casos), TDAH 0,92 (12.091 casos), Asperger 1,02 (0,93 a 1,12).', ['andersson2025']),
  DT('Limitaciones que reconocen los autores: no es un ensayo aleatorizado y puede quedar confusión por factores no medidos; los síntomas muy tempranos de una enfermedad pueden hacer que se vacune menos al niño o más; no han comprobado la validez de cada diagnóstico; algunas enfermedades se diagnostican después de los 5 años; y los resultados pueden no valer para calendarios con cantidades de aluminio fuera de las que estudiaron.', ['andersson2025']),
  DT('Financiación y conflictos: el estudio no tuvo financiación. Hviid declara becas de la Fundación Lundbeck, la Fundación Novo Nordisk, el Consejo Danés de Investigación Médica y Sundhedsdonationer, y es miembro del consejo científico asesor de VAC4EU. Los editores pidieron a Hoffmann que añadiera que había trabajado antes en el Bandim Health Project. La revista dice que no recibió dinero de la industria por publicarlo. Según el propio artículo, el protocolo del estudio no está disponible y los datos de cada niño no se pueden compartir por las normas de privacidad danesas; el código de análisis está en el suplemento.', ['andersson2025', 'annals2025']),
  DT('Qué hay en el suplemento: las definiciones de cada enfermedad (diagnósticos de hospital, también de consultas externas, y para asma, alergias, dermatitis y TDAH también dos recetas en un año), el aluminio de cada vacuna danesa por años (la de difteria, tétanos, tosferina, polio y Hib, 1 mg por dosis de 1997 a 2019 y 0,3 mg desde 2019; neumococo 0,5 mg hasta 2010 y 0,125 mg después; triple vírica sin aluminio), el código de análisis y once análisis más: por sexo, por año de nacimiento, sin los niños no vacunados, contando desde los 14 meses, siguiendo hasta los 3, 4 u 8 años, solo con datos completos y por grupos de dosis. En los análisis por miligramo, los tres grandes grupos de enfermedades dan resultados parecidos al principal: por ejemplo, el neurodesarrollo sale entre 0,90 y 0,96 por miligramo, y 0,91 comparando a los niños por encima y por debajo de la mediana. La excepción es la comparación por grupos de dosis, que se explica más abajo. Las enfermedades con menos de 20 casos (como el lupus o la esclerodermia) no se analizaron.', ['andersson2025s']),
 ],
 'libroLab': 'Las críticas publicadas',
 'libro': [
  DT('El suplemento equivocado (Christine Stabell Benn y otros, Bandim Health Project, Universidad del Sur de Dinamarca): el primer suplemento publicado tenía 2.239 casos de trastornos del neurodesarrollo y el texto principal 5.200; con los 2.239 el resultado era 0,81 (0,76 a 0,85), y con los 5.200, 0,93. Según ellos, el primer análisis usaba solo el registro de hospitales generales y el definitivo el registro psiquiátrico, sin combinar ambos. Creen que el efecto aparentemente protector se debe a que los niños con síntomas tempranos se vacunan menos, lo que haría parecer menor el riesgo, y piden analizar solo a los niños vacunados del todo y a tiempo.', ['annals2025']),
  DT('Demasiados resultados «protectores» (Yaakov Ophir, Universidad Ariel y Universidad de Cambridge; David AuBuchon): Ophir cuenta que 25 de los 34 resultados de la figura principal están por debajo de 1, 13 de ellos con significación estadística; AuBuchon, que todas las asociaciones significativas van en sentido protector. Como no es creíble que el aluminio proteja de tantas enfermedades distintas, sostienen que hay un sesgo en los datos que podría estar ocultando daños: las familias más sanas o más cumplidoras vacunan más, y los niños con señales de riesgo se vacunan menos. AuBuchon pide que se retire.', ['annals2025']),
  DT('Falta la comparación con los no vacunados (Christopher Exley; Christof Kuhbandner, Universidad de Ratisbona; Stabell Benn y otros): con las cifras publicadas calculan que los 15.237 niños sin aluminio tuvieron, sin ajustar por nada, menos enfermedades atópicas o alérgicas (0,81; p < 0,00001), menos rinoconjuntivitis alérgica (0,66) y menos dermatitis atópica (0,73). En autismo la diferencia no era clara: trastorno autista 0,87 (p = 0,46) y espectro autista 0,89 (p = 0,40). Exley añade que no se puede estimar el aluminio recibido sumando lo que dicen los prospectos. Hemos repetido sus cuentas con el suplemento y salen igual (ver «Otras fuentes»).', ['annals2025', 'andersson2025s']),
  DT('El Asperger y la comparación entre dosis (Karl Jablonowski, Children\'s Health Defense, y después Jablonowski y Hooker en un artículo de 2026): en los nacidos de 2007 a 2018, el Asperger aumentó por cada miligramo (1,67; 1,01 a 2,77); y los niños con más de 3 mg tuvieron 9,7 diagnósticos del neurodesarrollo más por cada 10.000 que los de 1,5 a 3 mg (5,4 a 14,1). Concluyen que el estudio está mal hecho y piden que se retire. Las dos cifras están en el suplemento (figuras 4 y 11).', ['annals2025', 'jablonowski2026', 'andersson2025s']),
  DT('La pregunta sigue abierta (Steven Black, Global Vaccine Data Network, y Daniel Salmon, Instituto de Seguridad de las Vacunas de Johns Hopkins): en Dinamarca la cantidad de aluminio varía poco; empezar a contar a los 2 años deja fuera casos anteriores; y ajustar por visitas al médico podría ocultar una relación con el asma, porque los niños asmáticos van más al médico. Black declara ser consultor de CEPI y Salmon una beca de Merck.', ['annals2025']),
  DT('Otras críticas: Catherine Sarkisian (Universidad de California en Los Ángeles) lo llama un fallo de la revisión por otros científicos y pregunta por qué no se discute el efecto protector. Fred Williamson y Kamal Mokeddem señalan que el calendario danés es distinto: la primera vacuna con aluminio a los 3 meses y sin hepatitis B de rutina, y Mokeddem, con datos de EE. UU. en un trabajo aún no revisado, sostiene que el efecto podría depender de la edad a la que se recibe el aluminio. Steve Kirsch afirma que el Statens Serum Institut tiene grandes intereses económicos en las vacunas, sin aportar datos (no lo hemos comprobado). Según un comentario, el secretario de Sanidad de EE. UU., Robert F. Kennedy Jr., lo calificó de «truco de propaganda engañoso».', ['annals2025']),
 ],
 'otros': [
  DT('Respuesta de los autores: con solo los niños vacunados del todo, y sin excluir a los que tenían un número de vacunas improbable, los resultados fueron autoinmunes 1,00 (0,92 a 1,08), atópicas o alérgicas 1,03 (1,00 a 1,07) y neurodesarrollo 0,96 (0,88 a 1,04). Sin ajustar por visitas al médico: autoinmunes 1,01, atópicas o alérgicas 1,05 (1,04 a 1,07; 1,01 si se cuentan solo diagnósticos y no recetas) y neurodesarrollo 0,97 (0,93 a 1,00).', ['annals2025']),
  DT('Sobre la comparación entre dosis, los autores explican que no era válida porque ningún niño nacido antes de 2002 pudo estar en el grupo de más de 3 mg. Repetida solo con los nacidos desde 2002, ninguna diferencia es clara: en trastornos del neurodesarrollo, 2,3 casos más por 10.000 en el grupo de más de 3 mg frente al de 1,5 a 3 mg (intervalo −2,6 a 7,2) y 12,4 casos más en el grupo de 0 a 1,5 mg frente al de más de 3 mg (−4,5 a 29,3).', ['annals2025']),
  DT('Comprobado en el suplemento, la comparación entre dosis completa: es cierto que el grupo de más de 3 mg tuvo 9,7 diagnósticos del neurodesarrollo más por 10.000 niños que el de 1,5 a 3 mg (figura 11). Pero los mismos dos grupos dan 0,98 (0,91 a 1,06) en la figura 10, es decir, sin diferencia clara. Y el grupo con menos aluminio (hasta 1,5 mg) tuvo más trastornos que el de más de 3 mg, no menos: neurodesarrollo 1,31 (1,13 a 1,52), espectro autista 1,29 (1,11 a 1,50), TDAH 1,45 (1,12 a 1,87), alergia alimentaria 1,80 (1,44 a 2,26), anafilaxia 1,74 (1,31 a 2,33) y asma 1,19 (1,11 a 1,28). En la figura 11, el grupo de 1,5 a 3 mg tuvo 48,7 casos de asma más por 10.000 que el de más de 3 mg. Estas comparaciones por grupos salen en las dos direcciones; los autores dicen que no valen porque los grupos nacieron en años distintos, y los críticos solo citan la que va en una dirección.', ['andersson2025s', 'annals2025']),
  DT('Comprobado en el suplemento, el Asperger por año de nacimiento (figura 4): 1,67 (1,01 a 2,77) en los nacidos de 2007 a 2018, con 51 casos, y 0,99 (0,76 a 1,29) en los nacidos de 1997 a 2006, con 124 casos. En esa misma figura hay otros resultados sueltos: más púrpura trombocitopénica en los nacidos de 1997 a 2006 (1,37; 1,07 a 1,76) y algo más de dermatitis atópica en los de 2007 a 2018 (1,03; 1,01 a 1,06), y otros por debajo de 1, como TDAH 0,82 o alergia alimentaria 0,82. Sin los niños no vacunados (figura 5), Asperger 1,22 (0,93 a 1,60). Contando desde los 14 meses (figura 6), la polimiositis o dermatomiositis da 1,91 (0,98 a 3,74), con 25 casos.', ['andersson2025s']),
  DT('Cuenta de esta web con el suplemento, niños sin ningún aluminio frente a vacunados: restando los casos y los años de seguimiento del análisis sin no vacunados (figura 5) a los del análisis completo (figura 9) salen las cifras de los 15.237 niños sin aluminio, y coinciden con las de los críticos. Por años de seguimiento, frente a los vacunados: atópicas o alérgicas 0,81 (0,75 a 0,89; 509 casos), dermatitis atópica 0,73 (0,64 a 0,83), rinoconjuntivitis 0,66 (0,57 a 0,76), asma 0,93 (0,84 a 1,04), neurodesarrollo 0,93 (0,72 a 1,20; 60 casos), espectro autista 0,89 (0,68 a 1,17; 53 casos), TDAH 0,97 (0,62 a 1,53; 19 casos) y enfermedades autoinmunes 1,09 (0,86 a 1,38; 70 casos). Es decir, menos alergias, dermatitis y rinitis claras, y en autismo, TDAH y autoinmunes, diferencias que no se distinguen del azar. Son cifras sin ajustar por nada, y estos niños iban mucho menos al médico, lo que también puede hacer que se les diagnostique menos.', ['andersson2025s', 'annals2025']),
  DT('Sobre los no vacunados, los autores responden que son pocos y distintos (menos visitas al médico, otro estilo de vida) y que por eso no sirven como grupo de comparación. Reconocen que su estudio no pone a prueba si cualquier cantidad de aluminio, por pequeña que sea, aumenta el riesgo. Sobre el autismo, explican que en Dinamarca lo diagnostican especialistas del sistema hospitalario, también en consultas externas.', ['annals2025']),
  DT('Respuesta de la revista: durante la revisión, los autores vieron que al registro le faltaban las consultas psiquiátricas de algunos años y repitieron los análisis; al publicar, la revista subió por error el suplemento antiguo y lo cambió en cuanto lo detectó. Lo califica de error administrativo, sin mala conducta. Los análisis secundarios suman más de 540 comparaciones, por lo que esperan que alguna salga significativa por azar. Mantiene el artículo: según las normas internacionales de los editores médicos, solo se retira con errores graves que invaliden los resultados o con mala conducta probada.', ['annals2025', 'andersson2025c']),
  DT('Cálculo de esta web para España: con el calendario de 2026, hasta los 2 años un niño recibe 3 dosis de hexavalente, 3 del neumococo, 3 del meningococo B y 2 del meningococo C. Con el aluminio que declaran las fichas técnicas (hexavalente de 0,32 a 0,82 mg por dosis según la marca, neumococo 0,125 mg, Bexsero 0,5 mg, NeisVac-C 0,5 mg), el total queda entre unos 3,8 y 5,3 mg según las marcas que use cada comunidad. Es la parte alta del rango estudiado en Dinamarca (0 a 4,5 mg) o algo más, y el calendario español empieza a los 2 meses e incluye la hepatitis B.', ['calendario', 'fichas']),
  DT('Otro estudio grande, en EE. UU. (326.991 niños), sí encontró algo más de asma persistente por cada miligramo de aluminio (1,19 sin eccema y 1,26 con eccema). Los autores daneses recuerdan que a ese estudio le faltaban datos como el tabaco de la madre o la renta.', ['daley2023', 'andersson2025']),
 ],
 'balance': 'Es el estudio más grande sobre el aluminio de las vacunas, se publicó con todos sus datos y su debate está abierto en la propia revista. En su análisis principal no encuentra más enfermedades con más aluminio, tampoco autismo ni asma, y los análisis que pidieron los críticos (solo niños vacunados del todo, sin ajustar por visitas) dan resultados parecidos. Las críticas tienen puntos serios: se publicó primero un suplemento equivocado; casi todos los resultados salen «protectores», lo que sugiere un sesgo que podría ocultar efectos pequeños; no compara con los niños sin aluminio, y los autores reconocen que no pone a prueba si cualquier cantidad aumenta el riesgo; y en las cifras sin ajustar, los niños sin aluminio tuvieron menos alergias y dermatitis. Hemos comprobado en el suplemento las cifras que citan los críticos y son correctas. Pero el suplemento también muestra que las comparaciones entre grupos de dosis salen en las dos direcciones (el grupo con menos aluminio tuvo más autismo, TDAH y alergias que el de más), así que el resultado del Asperger y el de 9,7 casos más pueden deberse al azar entre más de 540 comparaciones o a grupos que no son comparables. Sin ajustar, los niños sin aluminio tuvieron menos alergias, dermatitis y rinitis, y un autismo y TDAH parecidos. Para España hay que tener en cuenta que nuestro calendario da algo más de aluminio y antes.',
 'pend': ['Primera versión, equivocada, del suplemento: solo hemos leído la corregida (la que tiene 5.200 casos del neurodesarrollo).', 'Cálculos de Kuhbandner (en OSF), el trabajo de Mokeddem (aún no revisado por otros científicos), los artículos críticos de Brownstone Institute y el texto de Robert F. Kennedy Jr.: citados en los comentarios, no los hemos abierto.', 'Formularios de conflictos de interés de cada autor del estudio, que la revista enlaza aparte.'],
})

DEB.append({
 'id': 'simultaneas',
 'h': 'Varias vacunas el mismo día',
 'q': '¿Dan más efectos secundarios varias vacunas juntas que por separado?',
 'libro': [
  DT('«Tortugas hasta el final» (capítulo 7) sostiene que la combinación de vacunas del calendario no se ha estudiado bien y cita un estudio israelí con menos efectos secundarios al poner las vacunas en días distintos.', ['tortugas']),
 ],
 'comp': [
  DT('El estudio israelí (Shneyer 2009) entrevistó por teléfono a 191 madres dos semanas después de vacunar a sus hijos de 1 año. Los efectos secundarios fueron menos frecuentes cuando la triple vírica y la pentavalente se pusieron por separado (40 %) que juntas (57 %). En Israel, hacia un tercio de los niños las recibe por separado; los grupos no se asignaron al azar. Los autores proponen reconsiderar la política de poner varias a la vez.', ['shneyer2009']),
 ],
 'web': [
  DT('Las propias fichas técnicas dan datos parecidos. Infanrix hexa: fiebre de 38 °C o más en el 43,4 % de los bebés si se pone el mismo día que Prevenar, frente al 30,5 % sola; fiebre de más de 39,5 °C en el 18 % junto con la vacuna de sarampión, rubeola, paperas y varicela, frente al 3,3 % sola (y el 19,3 % con esa vacuna sola). Prevenar 13: fiebre en el 50 % junto con Infanrix hexa frente al 33,6 % con Infanrix hexa sola. Triaxis: más reacciones locales, dolor de cabeza, malestar y dolores musculares cuando se pusieron juntas tres vacunas o por parejas que por separado.', ['fichas']),
  DT('En el calendario español, a los 12 meses se ponen en la misma visita la triple vírica y los refuerzos de meningococo B y C.', ['calendario']),
 ],
 'otros': [],
 'balance': 'Hay acuerdo en que poner varias vacunas el mismo día aumenta la fiebre y las reacciones leves: lo dicen las fichas oficiales. Separarlas supone más visitas y más días hasta completar la protección. Si te preocupa, coméntalo con tu pediatra o enfermera.',
 'pend': [],
})

DEB.append({
 'id': 'epidemiologia',
 'h': 'Críticas a cinco estudios de seguridad',
 'q': '¿Están sesgados los grandes estudios que no encuentran riesgos?',
 'libro': [
  DT('«Tortugas hasta el final» (capítulo 5) acusa a cinco estudios de haber sido manipulados: Madsen 2002 (triple vírica y autismo, Dinamarca), por usar datos sin fundamento y ajustes estadísticos que invierten la tendencia; DeStefano 2013 (antígenos y autismo), por cálculos sin base científica y por presentar mal el tema del estudio; Grimaldi 2014 (vacuna del papiloma y enfermedades autoinmunes), por omitir datos esenciales; McKeever 2004 (vacunas y alergias), por descartar un hallazgo incómodo con un pretexto, y Fombonne 2006 (autismo en Montreal), por usar datos irrelevantes y un método inadecuado. Atribuye estos problemas a la financiación de la investigación.', ['tortugas']),
 ],
 'comp': [
  DT('Madsen 2002: 537.303 niños, el 82 % vacunados con la triple vírica; riesgo relativo de autismo de 0,92 (intervalo 0,68 a 1,24) tras ajustar por otros factores.', ['madsen2002']),
  DT('DeStefano 2013: 256 niños con autismo y 752 controles; ninguna relación entre la cantidad de antígenos recibida y el autismo.', ['destefano2013']),
  DT('Grimaldi 2014: 211 casos y 875 controles; no vio más enfermedades autoinmunes tras la vacuna del papiloma (OR 0,9). Los propios autores dicen que no tenían potencia estadística para sacar conclusiones de cada enfermedad por separado.', ['grimaldi2014']),
  DT('McKeever 2004: sí encontró una asociación entre vacunas y asma o eccema, pero solo en los niños con menos visitas al médico, y la atribuye a ese factor (los niños que apenas van al médico tienen menos diagnósticos y menos vacunas). Es el hallazgo que el libro dice que se descartó con un pretexto.', ['mckeever2004']),
  DT('Fombonne 2006: 27.749 niños de Montreal. Los trastornos del espectro autista aumentaron en las cohortes nacidas sin tiomersal y cuando bajó la cobertura de la triple vírica; no encontró relación con ninguno de los dos. Los autores reconocen que los datos son ecológicos (por grupos de nacimiento, no por niño) y atribuyen el aumento a cambios en el diagnóstico.', ['fombonne2006']),
 ],
 'otros': [
  DT('Ninguno de estos cinco estudios se usa en las fichas de ingredientes de esta web. Sobre el autismo, la revisión sistemática de 2021 (338 estudios) califica de alta la evidencia de que la triple vírica no lo aumenta.', ['gidengil2021']),
 ],
 'balance': 'Hemos leído el resumen de cada estudio, no su análisis completo, así que no podemos juzgar si las críticas detalladas del libro son correctas. Sí hemos comprobado que el hallazgo de McKeever que menciona el libro existe y que los autores lo explican por el número de visitas al médico, y que Grimaldi reconoce falta de potencia para cada enfermedad.',
 'pend': [],
})

DEB.append({
 'id': 'historia',
 'h': 'Por qué bajaron las enfermedades infecciosas',
 'q': '¿Bajaron por las vacunas o por la mejora de las condiciones de vida?',
 'libro': [
  DT('«Desvaneciendo ilusiones» (capítulo 11, «El asombroso descenso») y «Tortugas hasta el final» (capítulo 8) sostienen que la mayor parte de la caída de la mortalidad por infecciones ocurrió antes de las vacunas, gracias a la higiene, el agua potable, la alimentación y la vivienda. «Tortugas» cita un análisis de 1977 (McKinlay) que concluye que las medidas médicas, incluidas las vacunas, «parecen haber contribuido poco» a esa caída en EE. UU. desde 1900.', ['desv', 'tortugas', 'mckinlay1977']),
  DT('El propio «Tortugas» reconoce, en su capítulo 8, que «la incidencia de varias enfermedades importantes (en concreto, la difteria, la tos ferina y el sarampión) disminuyó considerablemente gracias a las vacunas que se introdujeron a mediados del siglo XX».', ['tortugas']),
 ],
 'comp': [
  DT('En EE. UU., la mortalidad por enfermedades infecciosas bajó de 797 a 36 muertes por 100.000 habitantes entre 1900 y 1980; el descenso fue especialmente rápido entre 1938 y 1952 (un 8,2 % al año). Los CDC también describen una caída muy marcada a lo largo del siglo XX.', ['armstrong1999', 'mmwr1999']),
  DT('El artículo de McKinlay de 1977 no tiene resumen en PubMed y no hemos podido leerlo; sus cifras proceden de las citas del libro.', ['mckinlay1977']),
 ],
 'otros': [
  DT('Comparando con los años anteriores a cada vacuna, los casos de difteria, paperas, tosferina y tétanos en EE. UU. bajaron más del 92 % y las muertes un 99 % o más. Los autores advierten que no ajustaron por otros factores.', ['roush2007']),
  DT('Un análisis de datos desde 1888 calculó que las vacunas habían evitado 103,1 millones de casos en EE. UU. desde 1924, suponiendo que toda la diferencia se debe a la vacunación. El mismo estudio atribuye la caída de la hepatitis A a finales de los años 70, antes de su vacuna, «probablemente» a la mejora del agua y del saneamiento.', ['vanpanhuis2013']),
 ],
 'balance': 'Las fuentes de ambos lados coinciden en buena parte: las muertes por infecciones bajaron mucho antes de las vacunas, por la mejora de las condiciones de vida y de los tratamientos, y los casos de varias enfermedades bajaron mucho después de introducir sus vacunas. Unos estudios miden muertes y otros casos, por eso parecen contradecirse.',
 'pend': ['McKinlay y McKinlay, 1977: sin resumen ni texto accesible; se cita a través del libro.'],
})

DEB.append({
 'id': 'contaminacion',
 'h': 'Vacunas contaminadas: SV40 y circovirus',
 'q': '¿Han llevado algunas vacunas virus que no debían?',
 'libro': [
  DT('«Desvaneciendo ilusiones» (capítulos 5 y 12) recuerda que el virus de mono SV40 contaminó vacunas de la polio fabricadas en células de riñón de mono, y que en 2009 se encontró un circovirus porcino en las dos vacunas del rotavirus. El propio libro reconoce que «no se ha determinado que el SV40 cause» los cánceres con los que se ha relacionado.', ['desv']),
 ],
 'comp': [
  DT('Una revisión de 2007 confirma que una parte desconocida de los lotes de vacuna inactivada de la polio puestos en EE. UU. entre 1955 y 1963 llevaba SV40. Concluye que los hallazgos anteriores de SV40 en tumores humanos no se han podido reproducir (en algunos casos por contaminación de laboratorio), que los estudios epidemiológicos no relacionan esos tumores con haber recibido las vacunas contaminadas y que la evidencia no apoya que el SV40 cause cáncer en personas.', ['shah2007']),
  DT('Circovirus: según la AEP, en 2010 se detectó material genético de circovirus porcino tipo 1 en Rotarix y de los tipos 1 y 2 en RotaTeq. Estos virus no infectan a las personas. La FDA y la EMA concluyeron que no afectaba a la seguridad ni a la eficacia, y los fabricantes cambiaron su producción: hoy ninguna de las dos vacunas lleva circovirus. El libro data el hallazgo en 2009 y habla solo del tipo 2.', ['aep3', 'desv']),
 ],
 'otros': [],
 'balance': 'Las contaminaciones existieron y están reconocidas. Con lo publicado hasta ahora, no se ha demostrado que causaran enfermedad en personas, y ambos fabricantes del rotavirus las eliminaron.',
 'pend': [],
})

DEB.append({
 'id': 'sarampion',
 'h': 'Sarampión: la protección de los bebés de madres vacunadas',
 'q': '¿Pasan las madres vacunadas menos defensas a sus bebés?',
 'libro': [
  DT('«Desvaneciendo ilusiones» (capítulo 14, «El sarampión») sostiene que las madres vacunadas tienen menos anticuerpos contra el sarampión que las que pasaron la enfermedad, que sus bebés quedan desprotegidos antes y que la lactancia materna protege. Cita un estudio de EE. UU. con más sarampión en bebés de madres nacidas después de 1963 (33 % frente a 12 %).', ['desv']),
 ],
 'comp': [
  DT('El estudio de EE. UU. existe y da esas cifras: entre 128 bebés expuestos al sarampión, enfermó el 33 % de los hijos de madres nacidas después de 1963, año de la vacuna, y el 12 % de los de madres mayores. Los autores concluyen que conviene vacunar a los bebés de alto riesgo a los 12 meses y que reducir la circulación del virus reduce la exposición de los bebés.', ['papania1999']),
  DT('Un estudio belga confirma que las madres vacunadas tienen menos anticuerpos y que sus bebés los pierden antes: hacia el mes de vida, frente a unos 3,8 meses en hijos de madres que pasaron la enfermedad. Pero a los 6 meses los habían perdido más del 99 % y el 95 % de los bebés, respectivamente: casi todos quedan sin protección materna muy pronto. Los autores lo usan como argumento para no retrasar la primera dosis.', ['leuridan2010']),
  DT('El estudio británico sobre lactancia que cita el libro encontró menos sarampión en los niños que tomaron el pecho más de 3 meses (OR 0,69). En ese mismo estudio, la vacuna protegía mucho más (OR 0,14), y los dos efectos eran independientes.', ['silfverdal2009']),
 ],
 'otros': [
  DT('En España la primera dosis de triple vírica se pone a los 12 meses.', ['calendario']),
 ],
 'balance': 'El dato de fondo del libro está confirmado: los bebés de madres vacunadas reciben menos anticuerpos y los pierden antes. Los estudios que lo muestran concluyen que hay que proteger a los bebés vacunando a tiempo y reduciendo la circulación del virus. La lactancia protege algo; la vacuna, bastante más.',
 'pend': [],
})

DEB.append({
 'id': 'tosferina',
 'h': 'Tosferina: la protección de la vacuna dura poco',
 'q': '¿Cuánto dura la protección de la vacuna de la tosferina?',
 'libro': [
  DT('«Desvaneciendo ilusiones» (capítulo 13, «La tos ferina») sostiene que la inmunidad de la vacuna no es permanente, que hay brotes en niños bien vacunados (como el de Cincinnati en 1993) y que los anticuerpos de la vacuna acelular bajan muy rápido.', ['desv']),
 ],
 'comp': [
  DT('En el brote de Cincinnati de 1993, el 74 % de los niños de 19 meses a 12 años con tosferina había recibido 4 o 5 dosis de la vacuna de entonces (de células enteras).', ['christie1994']),
  DT('En California, tras la quinta dosis de la vacuna acelular, la probabilidad de tosferina aumentó un 42 % de media por cada año transcurrido. Un metaanálisis calculó un aumento del 33 % por año y estimó que, 8,5 años después de la última dosis, solo un 10 % de los niños seguiría protegido (suponiendo una eficacia inicial del 85 %).', ['klein2012', 'mcgirr2015']),
 ],
 'otros': [
  DT('La respuesta oficial a ese problema es dar dosis de recuerdo y vacunar en el embarazo para proteger al bebé en sus primeros meses, cuando la tosferina es más grave. Una revisión sistemática encontró que la vacuna en el embarazo evita del 69 al 91 % de los casos en los bebés, del 91 al 94 % de los ingresos y el 95 % de las muertes por tosferina. Vio más fiebre y más diagnósticos de corioamnionitis (infección de las membranas) en las vacunadas, pero no más partos prematuros ni ingresos en cuidados intensivos neonatales. La calidad de la evidencia iba de moderada a muy baja.', ['vygen2020']),
  DT('En España se recomienda 1 dosis de dTpa en cada embarazo, preferentemente en las semanas 27 o 28.', ['calendario']),
 ],
 'balance': 'Que la protección de la vacuna acelular de la tosferina se pierde en pocos años lo reconocen también los estudios médicos. La discrepancia está en qué hacer: el libro lo ve como prueba de que la vacuna es inútil; las autoridades responden con recuerdos y con la vacunación en el embarazo.',
 'pend': [],
})

LIBROS_NOTA = ('Esta pestaña parte de las críticas y las comprueba una a una en sus fuentes originales: «Tortugas hasta el final» (autores anónimos, 2022), «Desvaneciendo ilusiones» (Suzanne Humphries y Roman Bystrianyk, 2015), «Profiles of the Vaccine-Injured» (Children\'s Health Defense, 2022), el vídeo «Desmitificando la eficacia de las vacunas» sobre la España del siglo XX, el estudio sin publicar de Henry Ford Health que el abogado Aaron Siri presentó en el Senado de EE. UU. en 2025, el estudio de 2026 con datos de Medicaid de Florida (Mitteldorf y Hooker) y el gran estudio danés de 2025 sobre el aluminio. '
 'Para cada tema se indica qué dice la fuente crítica, qué hemos encontrado al buscar sus datos originales y qué dicen otras fuentes. No partimos de la valoración oficial: contrastamos con datos primarios (ensayos, registros, estadísticas de mortalidad, sentencias), y decimos con la misma claridad cuándo la crítica se confirma y cuándo los datos no la respaldan. '
 'Lo que no se ha podido abrir figura como pendiente.')

NO_INCLUIDO = ('No se han incluido otros capítulos de los libros: la inmunidad de grupo y la polio («Tortugas», capítulos 9 y 10), ni los capítulos históricos de «Desvaneciendo ilusiones» sobre la viruela, la legislación, las vitaminas y la nutrición. '
 'Tratan de historia o de vacunas que no están en esta web, o necesitarían comprobar muchas fuentes que no hemos podido revisar todavía.')
