# Vacunas en España: datos y análisis crítico

Web informativa en español, pensada para móvil, sobre las vacunas del calendario común de España.

**Enfoque.** De las fuentes oficiales del Estado español se toman solo tres cosas:
- el calendario (Ministerio de Sanidad);
- los ingredientes;
- los efectos secundarios, contraindicaciones y advertencias, con el texto literal de la ficha técnica y el prospecto de CIMA (AEMPS).

No se reproducen las valoraciones oficiales ni las de los fabricantes. Todo lo demás es análisis crítico:
- se parte de las críticas;
- se buscan los datos originales: ensayos, registros de casos, estadísticas de mortalidad, sentencias y documentos de las agencias;
- se dice con la misma claridad qué se confirma y qué no.

**Esta web no sustituye la consulta con un médico, enfermera o farmacéutico.**

## Pestañas
- **Inicio («Lo esencial»)**: 12 preguntas con respuesta corta y su fuente. Termina con una lista para leer un estudio por tu cuenta. Textos en `tools/esencial_data.py`. Las preguntas:
  - quién responde de los daños;
  - efectos que no se notifican;
  - riesgos descubiertos después de autorizar;
  - placebos;
  - el calendario no estudiado en conjunto;
  - la mortalidad que bajó antes de las vacunas;
  - lo bien que funcionan (tosferina, gripe en mayores);
  - el aluminio;
  - quién paga los estudios;
  - qué pasa si no vacunas;
  - dónde tienen o no razón los críticos;
  - qué puedes hacer tú.
- **Calendario** (oficial): calendario común 2026. Recuerda que en España ninguna vacuna es obligatoria.
- **Vacunas** (oficial): 49 fichas con ingredientes, efectos secundarios con su frecuencia, contraindicaciones y cuándo ir al médico. Cada ficha incluye:
  - un aviso de cómo se obtienen esas frecuencias;
  - cómo notificar una reacción en notificaram.es;
  - enlaces a la enfermedad y a «Si no vacunas».
- **Ingredientes**: lo que dicen las fichas técnicas y, en el recuadro morado, la investigación sobre sus riesgos.
- **Análisis crítico**: 21 temas. Cada tema comprueba las afirmaciones en su fuente original. Los temas:
  - el vídeo «Desmitificando la eficacia de las vacunas», revisado gráfico a gráfico y comprobado con las tablas del informe del Instituto de Salud Carlos III en que se basa. Incluye un gráfico interactivo de muertes frente a casos declarados (sarampión, difteria, polio, tétanos y tosferina) con sus datos en tabla;
  - quién responde de los daños en España y EE. UU.;
  - efectos no notificados;
  - riesgos descubiertos tarde (RotaShield, Pandemrix, Dengvaxia, lotes de Moderna, VRS);
  - placebos y causalidad;
  - el calendario completo;
  - el libro «Profiles of the Vaccine-Injured»;
  - las vacunas de la COVID-19;
  - los estudios de Henry Ford y de Florida;
  - el aluminio y el estudio danés;
  - varias vacunas el mismo día;
  - la gripe en mayores;
  - el VPH;
  - la tosferina;
  - el sarampión;
  - la infografía «7 evidencias sobre el sarampión que no quieren que sepas», comprobada punto por punto;
  - críticas a estudios de seguridad;
  - la historia del descenso de las infecciones;
  - la contaminación de vacunas.
- **Enfermedades**: una ficha por enfermedad infantil. Cada ficha recoge:
  - lo que pasa si te contagias;
  - la situación en España;
  - lo que consigue la vacuna y sus riesgos graves con su frecuencia;
  - las críticas y lo que dicen los datos;
  - a qué edades la pone el calendario.

  Ya no incluye la «valoración oficial».
- **Si no vacunas**: para cada enfermedad, las señales de alarma y qué tratamiento funciona, según la OMS y el manual de la AEP. Incluye también el análisis del libro «The Unvaccinated Child» (Thompson y Camp, 2017): qué remedios tienen apoyo y cuáles son peligrosos (plata coloidal, plantas con berberina en bebés, la pauta de vitamina A, la homeopatía). Datos en `tools/critica_data.py`.
- **Quién paga**: para cada una de las 201 fuentes citadas, quién la firma, quién la paga y qué conflictos de interés declara. Las fuentes se agrupan en nueve categorías. Entre ellas, «sociedad médica», para la AEP, que recomienda las vacunas y no es una fuente neutral. El mismo criterio vale para fabricantes, agencias públicas y autores críticos.
- **Fuentes**: método y lista de fichas.

## Fuentes críticas analizadas
Cada afirmación se atribuye a su fuente y se contrasta con los datos originales.
- «Tortugas hasta el final» (autores anónimos, 2022).
- «Desvaneciendo ilusiones» (Humphries y Bystrianyk, 2015).
- «Profiles of the Vaccine-Injured» (Children's Health Defense, 2022), leído completo.
- «The Unvaccinated Child» (2017), leído completo.
- El vídeo «Análisis de la Sanidad en España a lo largo del Siglo XX. Desmitificando la eficacia de las Vacunas». Se transcribió y sus gráficos se revisaron fotograma a fotograma. El informe del Instituto de Salud Carlos III en el que se basa (Navarro García, 2002) se leyó completo: sus 33 tablas de mortalidad (1900-1997), sus 34 de morbilidad (casos declarados, 1940-1999) y su tabla de vacunas puestas cada año (1945-1990). Su repositorio bloquea el acceso automático, así que el texto lo aportó quien mantiene la web.

## Archivos
- `index.html`: la web.
- `data.json`: datos extraídos de CIMA y del Ministerio.
- `riesgos.json`: todo el contenido que no viene de las fichas. Lo genera `python3 tools/riesgos.py riesgos.json` a partir de estos archivos:
  - `tools/debates_data.py` y `tools/critica_data.py`: análisis crítico y «Si no vacunas»;
  - `tools/navarro_data.py`: series de muertes y casos copiadas del informe del Instituto de Salud Carlos III (gráfico del análisis del vídeo);
  - `tools/rb_data.py`: enfermedades;
  - `tools/fund_data.py`: quién paga;
  - `tools/esencial_data.py`: portada.

  El programa comprueba que cada referencia citada existe, que todas se usan y que todas tienen su ficha de financiación.
- `tools/`: programas para volver a descargar y procesar los datos de CIMA:
  - `dl.py` descarga de CIMA;
  - `h2t.py` convierte a texto;
  - `build_data.py` genera los datos;
  - la lista de vacunas está en `products.py`.

Nota: para Comirnaty, CIMA enlaza a la información de producto de la Agencia Europea de Medicamentos (EMA), un documento común a todas sus presentaciones. Las secciones de Comirnaty XFG se separaron a mano, y los programas de `tools/` no repiten ese paso.
