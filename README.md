# Vacunas del calendario en España

Web informativa (en español, pensada para móvil) sobre el calendario común de vacunación de España y las vacunas comercializadas que se usan en él: enfermedades que previenen, ingredientes, efectos secundarios con su frecuencia y contraindicaciones.

**Esta web no sustituye la consulta con un médico, enfermera o farmacéutico.**

## Fuentes
- Calendario: Ministerio de Sanidad, «Calendario común de vacunación e inmunización a lo largo de toda la vida. Calendario recomendado año 2026».
- Fichas técnicas y prospectos: CIMA (AEMPS), cima.aemps.es. Consulta: 8 de diciembre de 2026.
- Explicaciones de enfermedades y de componentes: páginas para la ciudadanía del Ministerio de Sanidad.
- Riesgos de los ingredientes (pestaña Ingredientes, recuadro morado): investigación científica fuera de las fichas oficiales. Incluye revisiones sistemáticas, metaanálisis y estudios de PubMed, también los que señalan posibles riesgos, además de documentos de la FDA, del manual de inmunizaciones de la AEP y del Ministerio de Sanidad. Se leyó el resumen de cada artículo en PubMed y, cuando era gratuito, el texto completo. Consulta: 8 de diciembre de 2026. Quedaron pendientes las páginas de la OMS (GACVS y TRS 978), que devolvieron error 404.
- Riesgo y beneficio (pestaña Riesgo/beneficio): una ficha por enfermedad infantil (difteria, tétanos, tosferina, polio, Hib, hepatitis B, neumococo, meningococo, rotavirus, sarampión, rubeola, paperas, varicela, VPH y VRS en bebés) con lo que pasa si te contagias, la situación en España, lo que consigue la vacuna, sus riesgos graves con frecuencia, las voces críticas (enlazadas a Debates) y la valoración oficial. Fuentes: Manual de inmunizaciones del CAV-AEP (capítulos actualizados entre mayo y noviembre de 2026), sección 4.8 de las fichas técnicas de CIMA, notas descriptivas de la OMS, revisiones Cochrane (Di Pietrantonj 2021, Arbyn 2018) y estudios sobre nirsevimab (NIRSE-GAL 2026, Sumsuzzman 2025), consultados el 8/12/2026. No da un veredicto; lo que no se encontró se marca como pendiente. Los adultos (gripe, COVID-19, herpes zóster, VRS) quedan para una segunda tanda.
- Debates (pestaña Debates): lo que plantean dos libros críticos con las vacunas, «Tortugas hasta el final: ciencia y mitos sobre las vacunas» (autores anónimos, 2022, con su documento de referencias) y «Desvaneciendo ilusiones» (S. Humphries y R. Bystrianyk, Octaedro, 2015). Se tratan como fuentes secundarias con posición propia: cada afirmación se atribuye al libro, se buscaron sus fuentes originales en PubMed, AHRQ y las fichas técnicas de CIMA, y se contrastaron con otras fuentes. Los informes del IOM de 2011 y 2013 no se pudieron abrir (la web de las National Academies bloquea el acceso automático) y se citan a través del documento de referencias del libro; tampoco se abrieron los documentos que el libro aloja en Google Drive.

## Archivos
- `index.html`: la web.
- `data.json`: datos extraídos de CIMA y del Ministerio.
- `riesgos.json`: resumen de la investigación por ingrediente, con sus referencias y los temas de la pestaña Debates (lo genera `tools/riesgos.py`, con el contenido de debates en `tools/debates_data.py` y el de riesgo y beneficio en `tools/rb_data.py`).
- `tools/`: programas para volver a descargar y procesar los datos (`dl.py` descarga de CIMA, `h2t.py` convierte a texto, `build_data.py` genera los datos; la lista de vacunas está en `products.py`).

Nota: para Comirnaty, CIMA enlaza a la información de producto de la Agencia Europea de Medicamentos (EMA), un documento común a todas sus presentaciones; las secciones de Comirnaty XFG se separaron a mano y los programas de `tools/` no repiten ese paso.
