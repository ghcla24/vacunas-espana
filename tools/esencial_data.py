# Portada: preguntas con respuesta corta y su fuente.
# Todo el texto resume datos que ya están en otras pestañas, con las mismas referencias.
def E(q, texto, refs, href, label):
    for x in refs:
        assert x in R, x
    return {'q': q, 't': texto, 'r': refs, 'h': href, 'l': label}

ESEN_INTRO = ('Las vacunas son medicamentos y se juzgan como cualquier otro: por los datos, no por la confianza en quien las fabrica o las recomienda. '
 'De las fuentes oficiales españolas tomamos solo el calendario, los ingredientes y los efectos secundarios de las fichas técnicas. '
 'El resto es análisis crítico: lo que no se ha estudiado, los riesgos que se descubrieron tarde, quién paga los estudios y quién responde de los daños. '
 'Cada afirmación lleva su fuente para que la compruebes, y también decimos cuándo los datos no dan la razón a los críticos.')

ESEN = [
 E('¿Quién responde si una vacuna causa un daño?',
   'En España, casi nadie. No hay un fondo para compensar daños por vacunas, y en enero de 2026 el Tribunal Supremo anuló una indemnización de 40.000 euros a una mujer que sufrió una trombosis tras la vacuna de Janssen: si no hubo mala praxis, la Administración no responde. En EE. UU., una ley de 1986 protege de las demandas a los fabricantes de vacunas infantiles, y el programa de la COVID-19 ha indemnizado 44 de 14.129 reclamaciones.',
   ['sts61_2026', 'aranzadi_danos', 'ncvia1986', 'cicp2026'], '#debate-responsabilidad', 'Si una vacuna te daña, ¿quién responde?'),
 E('¿Se conocen todos los efectos adversos?',
   'No. La notificación es voluntaria y recoge una parte pequeña de las reacciones: en medicamentos en general, de mediana no se notifica el 94 %. Y en 2011 el Instituto de Medicina de EE. UU. revisó 158 parejas de vacuna y posible efecto adverso: en la gran mayoría no había pruebas suficientes para decir si la vacuna lo causa o no.',
   ['hazell2006', 'iom2011', 'tortugasrefs'], '#debate-notificacion', 'Efectos adversos que no se notifican'),
 E('¿Se han descubierto riesgos graves después de autorizar una vacuna?',
   'Sí, varias veces. RotaShield (rotavirus) se retiró en 1999 por causar invaginación intestinal. Pandemrix (gripe de 2009) causó narcolepsia en 1 de cada 16.000 vacunados de 4 a 19 años en Finlandia. Dengvaxia aumentó las hospitalizaciones por dengue en los niños que no lo habían pasado. Las vacunas de ARNm de la COVID-19 causan miocarditis, sobre todo en varones jóvenes. Un efecto de 1 entre 16.000 no se puede ver en un ensayo de unos miles de personas.',
   ['murphy2001', 'nohynek2012', 'sridhar2018', 'karlstad2022'], '#debate-retiradas', 'Riesgos descubiertos después'),
 E('¿Con qué se comparan en los ensayos?',
   'No siempre con un placebo de verdad. Varias vacunas se probaron frente a otra vacuna, y muchas fichas no dicen qué llevaba el placebo. Eso mide la diferencia entre dos productos, no el riesgo frente a no vacunarse. Un panel de la OMS lo justifica porque dejar a niños sin una vacuna que ya existe plantea problemas éticos.',
   ['fichas', 'rid2014'], '#debate-placebo', 'Cómo se hacen los ensayos'),
 E('¿Se ha estudiado el calendario completo?',
   'No como un todo. El Instituto de Medicina de EE. UU. dijo en 2013 que el calendario completo no se había examinado de forma sistemática y que ningún estudio comparaba a niños sin vacunar con niños con todas las vacunas. Desde entonces, un borrador sin publicar (Henry Ford) y un estudio de Florida de 2026 encuentran más diagnósticos en los vacunados, pero tienen limitaciones importantes: entre otras, los niños vacunados van más al médico.',
   ['iom2013', 'tortugasrefs', 'lamerato2020', 'mitteldorf2026'], '#debate-calendario', 'Calendario y niños no vacunados'),
 E('¿Acabaron las vacunas con las muertes por infecciones?',
   'No fueron la causa principal de que bajaran las muertes. En España, el sarampión, la difteria y la tosferina mataron a 25.249 personas en 1900 y a 1.940 en 1950, un 92 % menos, antes de vacunar de forma masiva: por la mejora de la alimentación, el agua, la vivienda, los sueros y los antibióticos. Pero el mismo estudio muestra que los contagios no bajaron hasta que llegaron las vacunas: se declararon más de 100.000 casos de sarampión casi todos los años hasta 1986, y 244 en 1999; los de polio cayeron un 90 % en un año tras la campaña de 1963. El tétanos es una excepción a la primera regla: sus muertes llevaban 50 años estancadas y bajaron con la vacuna. Muertes y contagios son dos cosas distintas, y conviene no mezclarlas.',
   ['navarro2002', 'mckinlay1977'], '#debate-video', 'Los datos de España en el siglo XX'),
 E('¿Funcionan tan bien como se dice?',
   'No todas. La protección de la vacuna actual de la tosferina baja deprisa: un metaanálisis calcula que, 8 años y medio después de la última dosis, solo un 10 % de los niños seguiría protegido. Los estudios que atribuían a la vacuna de la gripe una gran reducción de las muertes de los mayores están inflados por el «sesgo del vacunado sano», y los que lo corrigen no encuentran menos muertes. Otras sí funcionan bien: la triple vírica protege del sarampión en un 96 % con dos dosis.',
   ['mcgirr2015', 'jackson2006', 'anderson2020', 'dipietrantonj2021'], '#debate-gripemayores', 'La vacuna de la gripe en los mayores'),
 E('¿Son seguros todos los ingredientes?',
   'Hay preguntas abiertas. Un niño en España recibe con el calendario de 2026 entre unos 3,8 y 5,3 mg de aluminio hasta los 2 años. En animales, el aluminio de los adyuvantes se queda en el cuerpo y se desplaza a otros órganos. Un estudio de EE. UU. vio algo más de asma por cada miligramo; el estudio más grande, en Dinamarca, no vio más enfermedades, pero tiene críticas serias.',
   ['calendario', 'fichas', 'masson2022', 'daley2023', 'andersson2025'], '#debate-aluminiodk', 'El aluminio y el gran estudio danés'),
 E('¿Quién paga los estudios?',
   'Los ensayos con los que se autoriza una vacuna los paga y los diseña su fabricante: el de la vacuna de Pfizer de la COVID-19 en adolescentes o el reanálisis de Dengvaxia los firman, en parte, empleados de la empresa. Otros estudios los pagan agencias públicas que a la vez recomiendan las vacunas, y otros, grupos que las cuestionan. De muchos ni siquiera consta. Por eso cada fuente de esta web lleva una etiqueta con quién la firma y quién la paga.',
   ['frenck2021', 'sridhar2018'], '#financiacion', 'Quién paga cada estudio'),
 E('¿Y si decido no vacunar?',
   'En España ninguna vacuna es obligatoria. Para decidir, pon tres cosas lado a lado: lo probable que es contagiarte hoy, lo que pasa si te contagias y lo que puede causar la vacuna. Con el sarampión: en 2025 hubo 401 casos en toda España, 1 de cada 120.000 habitantes, aunque quien no es inmune y está cerca de un caso se contagia con mucha facilidad. En 1977, antes de vacunar, murió 1 de cada 2.600 casos declarados. La vacuna, según su ficha oficial, da una erupción (a veces parecida al sarampión) a hasta 1 de cada 10 vacunados, y su virus puede causar una infección grave en personas con las defensas muy bajas; por eso no se les pone. Si no vacunas, aprende las señales de alarma y qué tratamientos funcionan: algunos remedios de libros son peligrosos.',
   ['ley3_1986', 'sanidad_sar2026', 'ine_censo2025', 'navarro2002', 'ft_mmrvaxpro', 'unvax'], '#sin-vacunar', 'Si no vacunas: señales de alarma y tratamientos'),
 E('¿Tienen razón las voces críticas?',
   'En bastantes cosas, sí: la falta de responsabilidad por los daños, los efectos que no se notifican, los riesgos descubiertos tarde, la poca duración de la vacuna de la tosferina o el efecto inflado de la vacuna de la gripe en los mayores. En otras, no: la triple vírica no aumentó el autismo en un estudio con 657.461 niños, y el vídeo sobre España que analizamos lee mal varios gráficos. Lo comprobamos crítica por crítica, en la fuente original.',
   ['klein2012', 'jackson2006', 'hviid2019', 'video'], '#debates', 'Análisis crítico, tema por tema'),
 E('¿Qué puedo hacer yo?',
   'Lee el prospecto antes de vacunar y pide que anoten la marca y el lote. Pregunta qué efectos son esperables y cuáles son motivo para volver. Si hay una reacción, puedes notificarla tú mismo a la AEMPS en notificaram.es, sin depender del médico, y guarda copia de todo. Decidir informado, y eso incluye esperar o decir que no, es un derecho.',
   [], '#vacunas', 'Ingredientes y efectos de cada vacuna'),
]

ESEN_LEER = [
 '¿Quién lo firma y quién lo paga? Fabricantes, agencias públicas que recomiendan las vacunas y grupos críticos: todos pueden tener intereses.',
 '¿Con qué se compara? Con un placebo, con otra vacuna o con niños sin vacunar: cada cosa mide algo distinto.',
 '¿Mide muertes o contagios? Que bajen las muertes no dice nada de los contagios, y al revés.',
 'Una cifra media puede esconder un riesgo mucho mayor en un grupo, como la miocarditis en varones jóvenes.',
 'Que dos cosas vayan juntas no prueba que una cause la otra. Por ejemplo, los niños que van más al médico reciben más diagnósticos, y quienes se vacunan de la gripe suelen estar más sanos.',
 '¿Cuántos casos hay? Un porcentaje llamativo con pocos casos puede ser casualidad. Mira el intervalo: si incluye el 1, la diferencia no es clara.',
 'Desconfía de quien no te enseña sus fuentes, también de esta web.',
]
