# Portada sencilla: 10 preguntas con respuesta corta y su fuente.
# Todo el texto resume datos que ya están en otras pestañas, con las mismas referencias.
def E(q, texto, refs, href, label):
    for x in refs:
        assert x in R, x
    return {'q': q, 't': texto, 'r': refs, 'h': href, 'l': label}

ESEN_INTRO = ('Las vacunas son medicamentos. Como todos, tienen beneficios y riesgos, y no todo sobre ellas está estudiado. '
 'Aquí tienes en 10 preguntas lo que dicen los datos, con la fuente de cada cosa para que la compruebes. '
 'No se trata de creer a esta web ni a nadie: se trata de mirar los datos y decidir con información.')

ESEN = [
 E('¿Tienen efectos secundarios?',
   'Sí, todas. Las fichas técnicas oficiales los enumeran con su frecuencia. Ejemplos: con Bexsero (meningococo B), convulsiones en entre 1 de cada 100 y 1 de cada 1.000 vacunados; con la triple vírica, una convulsión por fiebre de cada 1.150 a 1.700 dosis y una bajada de plaquetas de cada 40.000; con Rotarix, invaginación intestinal en hasta 6 de cada 100.000 bebés.',
   ['ft_bexsero', 'dipietrantonj2021', 'ft_rotarix'], '#vacunas', 'Efectos de cada vacuna, según su ficha técnica'),
 E('¿Se conocen todos los efectos adversos?',
   'No. En 2011, el Instituto de Medicina de EE. UU. revisó 158 parejas de vacuna y posible efecto adverso: en la gran mayoría las pruebas no bastaban para decir si la vacuna lo causa o no. Además, la notificación voluntaria recoge una parte pequeña de las reacciones: en medicamentos en general, de mediana no se notifica el 94 %.',
   ['iom2011', 'tortugasrefs', 'hazell2006'], '#debate-causalidad', 'Lo que aún no se sabe'),
 E('¿Con qué se comparan en los ensayos?',
   'No siempre con un placebo de verdad. Varias vacunas se probaron frente a otra vacuna, y muchas fichas no dicen qué llevaba el placebo. Eso mide la diferencia entre dos productos, no frente a no vacunarse. Un panel de la OMS explica que dejar a niños sin una vacuna que ya existe plantea problemas éticos.',
   ['fichas', 'rid2014'], '#debate-placebo', 'Cómo se hacen los ensayos'),
 E('¿Se ha estudiado el calendario completo?',
   'No como un todo. El Instituto de Medicina de EE. UU. dijo en 2013 que el calendario completo no se había examinado de forma sistemática y que ningún estudio comparaba a niños sin vacunar con niños con todas las vacunas. Desde entonces, un borrador sin publicar (Henry Ford) y un estudio de Florida de 2026 encuentran más diagnósticos en los vacunados, pero tienen limitaciones importantes: entre otras, los niños vacunados van más al médico.',
   ['iom2013', 'tortugasrefs', 'lamerato2020', 'mitteldorf2026'], '#debate-calendario', 'Calendario y niños no vacunados'),
 E('¿Son seguros todos los ingredientes?',
   'Hay preguntas abiertas. Un niño en España recibe con el calendario de 2026 entre unos 3,8 y 5,3 mg de aluminio hasta los 2 años. En animales, el aluminio de los adyuvantes se queda en el cuerpo y se desplaza a otros órganos. Un estudio de EE. UU. vio algo más de asma por cada miligramo; el estudio más grande, en Dinamarca, no vio más enfermedades, pero tiene críticas serias.',
   ['calendario', 'fichas', 'masson2022', 'daley2023', 'andersson2025'], '#debate-aluminiodk', 'El aluminio y el gran estudio danés'),
 E('¿Protegen para siempre?',
   'No todas. La protección de la vacuna actual de la tosferina baja con los años: un metaanálisis calcula que, 8 años y medio después de la última dosis, solo un 10 % de los niños seguiría protegido (si al principio protegía al 85 %). Otras duran más: la triple vírica protege del sarampión en un 95 % con una dosis y en un 96 % con dos.',
   ['mcgirr2015', 'dipietrantonj2021'], '#debate-tosferina', 'La tosferina'),
 E('¿Quién paga los estudios?',
   'Depende del estudio: algunos los pagan los fabricantes, otros agencias públicas y otros organizaciones que cuestionan las vacunas. De muchos ni siquiera consta quién los paga. Todos pueden tener intereses; por eso, en esta web, cada fuente lleva una etiqueta que dice quién la firma y quién la paga.',
   [], '#financiacion', 'Quién paga cada estudio'),
 E('¿Y qué pasa si no te vacunas y te contagias?',
   'Las enfermedades también tienen riesgos, y hay que ponerlos al lado. Del sarampión muere 1 de cada 3.000 personas que lo pasan y 1 de cada 1.000 sufre una encefalitis. La meningitis por Hib mata a entre el 5 y el 10 %. En 2025 la OMS dejó de considerar a España libre de sarampión.',
   ['aep37', 'aep27'], '#riesgo-beneficio', 'Riesgo de la enfermedad y de la vacuna, una por una'),
 E('¿Tienen razón las voces críticas?',
   'A veces sí, en parte. Hemos comprobado cada afirmación en su fuente original. Algunas se confirman: la protección de la tosferina dura poco, y las madres vacunadas pasan menos anticuerpos del sarampión a sus bebés. Otras no las respaldan los estudios: por ejemplo, la triple vírica no aumentó el autismo en un estudio con 657.461 niños.',
   ['klein2012', 'desv', 'leuridan2010', 'hviid2019'], '#debates', 'Debates: crítica por crítica'),
 E('¿Qué puedo hacer yo?',
   'Pide el prospecto de cada vacuna y léelo antes de ponerla. Pregunta qué efectos son esperables y cuáles son motivo para volver al médico. Cuenta si tu hijo tuvo reacciones o tiene alergias. Y si hay una reacción, pide que se notifique. Decidir informado es un derecho.',
   [], '#vacunas', 'Fichas y prospectos de cada vacuna'),
]

ESEN_LEER = [
 '¿Quién lo firma y quién lo paga? Fabricantes, agencias públicas y grupos críticos: todos pueden tener intereses.',
 '¿Con qué se compara? Con un placebo, con otra vacuna o con niños sin vacunar: cada cosa mide algo distinto.',
 'Que dos cosas vayan juntas no prueba que una cause la otra. Por ejemplo, los niños que van más al médico reciben más diagnósticos.',
 '¿Cuántos casos hay? Un porcentaje llamativo con pocos casos puede ser casualidad. Mira el intervalo: si incluye el 1, la diferencia no es clara.',
 '¿Está publicado y revisado por otros científicos? ¿Lo han repetido otros, con otros datos?',
 'Desconfía de quien no te enseña sus fuentes, también de esta web.',
]
