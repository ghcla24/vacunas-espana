# Vacunas del calendario en España

Web informativa (en español, pensada para móvil) sobre el calendario común de vacunación de España y las vacunas comercializadas que se usan en él: enfermedades que previenen, ingredientes, efectos secundarios con su frecuencia y contraindicaciones.

**Esta web no sustituye la consulta con un médico, enfermera o farmacéutico.**

## Fuentes
- Calendario: Ministerio de Sanidad, «Calendario común de vacunación e inmunización a lo largo de toda la vida. Calendario recomendado año 2026».
- Fichas técnicas y prospectos: CIMA (AEMPS), cima.aemps.es. Consulta: 8 de diciembre de 2026.
- Explicaciones de enfermedades y de componentes: páginas para la ciudadanía del Ministerio de Sanidad.

## Archivos
- `index.html`: la web.
- `data.json`: datos extraídos de CIMA y del Ministerio.
- `tools/`: programas para volver a descargar y procesar los datos (`dl.py` descarga de CIMA, `h2t.py` convierte a texto, `build_data.py` genera los datos; la lista de vacunas está en `products.py`).

Nota: para Comirnaty, CIMA enlaza a la información de producto de la Agencia Europea de Medicamentos (EMA), un documento común a todas sus presentaciones; las secciones de Comirnaty XFG se separaron a mano y los programas de `tools/` no repiten ese paso.
