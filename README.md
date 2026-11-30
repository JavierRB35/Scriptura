# Scriptura · Biblia católica personal

## Diccionario automático · Scriptura 0.9.7

- Una pulsación prolongada sobre una palabra del lector bíblico o de Biblioteca abre un panel inferior no modal con las acepciones de Wikcionario, sin configurar claves de IA. Solo se consulta la palabra seleccionada; se requiere conexión para nuevas entradas y se conserva una caché acotada en memoria.
- El panel se retira al cancelar o ampliar la selección, pulsar Atrás, navegar o salir. El menú Definir sigue aceptando palabras y expresiones; no cambian las notas, subrayados, glosario bíblico, interpretación ni EPUB privado.
- Port de BibliotecaAI [PR #176](https://github.com/JavierRB35/Android_EReader/pull/176); adaptación a Activity nativa de Scriptura. Fuente: Wikcionario, CC BY-SA 4.0, con enlace a la revisión consultada.
- Regresiones permanentes: DictionaryLookupTest (JVM), DictionaryLiveServiceTest (consulta opt-in), qa/test_definitions.py (gesto real, Atrás, copiar, fuentes manuales, renderizado y cancelación de respuesta tardía). La aceptación del EPUB real en dispositivo físico se registra por separado.


## Definir una o varias palabras · Scriptura 0.9.6

- En el lector bíblico y la Biblioteca, **Definir** acepta una palabra o una expresión de varias palabras seleccionadas (por ejemplo, «Reino de Dios»). La consulta manual permite lo mismo.
- El glosario local y los enlaces directos comprobados de la Enciclopedia Católica siguen disponibles para palabras individuales; las expresiones se buscan completas en Wikipedia o Wikcionario y, si se ha configurado Gemini, pueden explicarse en el contexto del pasaje con consentimiento.
- Se limita el texto de consulta y se codifican los caracteres de los enlaces. No cambian las anotaciones, el EPUB, los permisos ni la configuración de IA.


## Interpretaciones IA con contexto histórico · Scriptura 0.9.5

- **Respuesta más esquemática:** las nuevas interpretaciones de capítulos, fragmentos, palabras y obras de Biblioteca presentan los apartados «Explicación del texto», «Contexto histórico», «Interpretación espiritual» y «Aplicación y reflexión», con títulos destacados.
- **Contextualización pertinente:** al explicar un pasaje o una costumbre, se pide situarla en su época, su entorno religioso/social y sus posibles raíces, diferenciando hechos, indicios e hipótesis. Se distingue el momento narrado de la fecha de composición y se reconoce expresamente la falta de datos fiables; no se inventan citas ni certezas.
- **Continuidad funcional:** se conservan las consultas de Gemini con respaldo Groq autorizado, la selección de versículos, el guardado de interpretaciones y las restricciones de la Biblioteca extracanonica. Las respuestas previas siguen guardadas; se utiliza una nueva clave de caché para generar interpretaciones renovadas sin sobreescribirlas.
- **Alcance:** «Pregunta a IA · Toda la Biblia» mantiene por separado su política estricta de respuestas solo a partir de los versículos del EPUB local; esta mejora no introduce historia externa en ese flujo ni cambia los datos privados.
- La contextualización procede del modelo de IA y puede requerir comprobación historiográfica; no equivale automáticamente a evidencia verificada por Scriptura.


## Lectura de voz continua · Scriptura 0.9.4

- **Narración bíblica:** el motor local Android anuncia el nombre del libro y el número de capítulo al comenzar cada capítulo, pero omite los números que etiquetan los versículos. Los números que forman parte de las frases bíblicas se mantienen. La pantalla, los anclajes y las anotaciones no se alteran.
- **Continuidad automática:** al terminar la última locución del capítulo, avanza al siguiente y comienza a narrarlo sin pulsar de nuevo «Escuchar». También cruza el final de un libro usando el orden canónico ya incorporado. Se detiene al acabar el último libro disponible, al pulsar «Detener», al salir del lector o al cambiar de capítulo manualmente.
- **Fiabilidad:** se espera a que Android confirme la finalización de la última parte de voz (no se usan tiempos estimados); las locuciones canceladas no continúan por su cuenta. Los controles de voz de Biblioteca no se transforman en una lectura de capítulos bíblicos.
- La función usa Android TTS instalado en el dispositivo; una prueba real de continuidad con pantalla apagada depende del fabricante, del motor de voz y de su gestión de actividad en segundo plano. No se añaden servicios ni permisos.


## Lugares del capítulo · catálogo ampliable

El lector consulta un catálogo inicial de 1.342 fichas geográficas y los análisis
guardados antes de recurrir a la IA. Muestra el capítulo completo en un mapa con
lista y contexto por lugar; Hechos 16 incluye 15 lugares contextualizados. La IA
puede completar y guardar información bajo autorización, conservando las
coordenadas documentadas y dejando sin marcador las ubicaciones no verificadas.
La nueva base local se incluye en las copias de seguridad.

Datos: OpenBible.info, CC BY 4.0; etiquetas españolas: Wikidata, CC0 y catálogo
editorial. El índice de origen abarca 66 libros; no se declara cobertura completa
de los 73 libros ni revisión histórica individual de todas las fichas.
[Alcance, fuentes y comprobaciones](docs/GEOGRAFIA_CAPITULOS.md).

App Android nativa para búsqueda local de la Biblia de la Universidad de Navarra, lectura por libros/capítulos/versículos, favoritos, historial, recomendaciones por estado de ánimo y comentarios bajo demanda mediante Gemini.

## Biblia y lectura continua · mejora de experiencia
- **Biblia sin mezclas:** la pestaña Biblia muestra únicamente el canon de 73 libros, búsqueda de pasajes, acceso al índice, preguntas generales a la IA, historial personal, notas y recursos bíblicos. El acceso a los apócrifos se ha retirado de ese menú. No se duplican «Elegir capítulo» e «Índice de libros».
- **Biblioteca independiente:** se abre desde el acceso superior de **Inicio** y desde la tarjeta de Inicio, incluso sin EPUB. Está identificada explícitamente como material extrabíblico; mantiene su lector, anotaciones, favoritos, navegación y consultas.
- **Continuar entre libros:** las flechas de los capítulos avanzan también entre libros según el orden del canon católico (por ejemplo, Mateo 28 → Marcos 1). Al terminar un libro aparece además «Continuar en [siguiente libro]». El extremo final de Apocalipsis permanece cerrado.
- **Dos acciones fijas en una barra (0.9.3):** al leer la Biblia se muestran **Lugares citados** e **Interpretar con IA**, una al lado de otra. Lugares recupera el análisis del capítulo; interpretar mantiene la selección de texto y, si no la hay, analiza el capítulo. Se evitan controles duplicados dentro del contenido.
- No cambian el EPUB, sus versículos, las claves/API, la importación, los datos guardados ni el número de pestañas inferiores. En Biblioteca se sigue indicando que los textos no pertenecen al canon.


**Serie 0.x: desarrollo preliminar. No declarar v1.0 sin autorización del propietario.**

## Experiencia de lectura renovada — 0.8.0

Revisión de experiencia de usuario aplicada sobre el código de 0.7.9 (informe completo en `docs/MEJORAS_UX_0_8_0.md`). Sin cambios en proveedores, claves, EPUB ni bases de datos.

- **Lector con jerarquía real:** tras el texto quedan una fila compacta de acciones (favorito, copiar, compartir, escuchar, más), la interpretación con IA destacada y el resto de herramientas de estudio agrupadas en «Más herramientas» desplegable. El avance de capítulo deja de estar enterrado bajo doce botones.
- **Continuar lectura en Inicio:** la posición guardada aparece como primera tarjeta con acceso directo; antes sólo era visible en la pestaña Biblia.
- **Tipografía junto al texto:** el botón «Aa» junto al título del capítulo abre una hoja inferior con vista previa, tamaño en pasos de 2 sp aplicado en el propio texto abierto y los cuatro aspectos (Normal, Lectura cómoda, Ahorro de batería y el nuevo **Automático · seguir el sistema**, que respeta el modo oscuro de Android). La etiqueta de tamaño en Ajustes ya no queda desfasada.
- **Atrás predecible:** navegación con pila; desde los resultados de búsqueda se vuelve al formulario, y cada destino interno regresa a su origen. El scroll se conserva al actualizar la misma pantalla (estado de ánimo, fecha de Misa, favoritos) y hay una transición suave al cambiar de página.
- **Capítulos en rejilla:** los libros largos (Salmos, Isaías…) eligen capítulo en una rejilla de cinco columnas; la lista plana de 150 filas desaparece. «Elegir capítulo» lleva al índice con filtro.
- **Escuchar el pasaje:** síntesis de voz local de Android (sin red ni claves) desde la fila de acciones del lector.
- **Consentimiento IA por sesión:** la casilla «No volver a preguntar durante esta sesión» evita repetir el diálogo completo en cada consulta; el detalle permanente sigue en Ajustes.
- **Misa sin pasos extra:** al abrir la pestaña con el día de hoy, las referencias se consultan automáticamente (caché primero); sin reintentos automáticos tras un fallo.
- **Iconografía vectorial Material** en pestañas, ajustes y acciones, sustituyendo glifos Unicode cuyo aspecto cambia según el fabricante; alturas flexibles en la barra inferior para fuentes grandes.
- **Hojas inferiores** para acciones contextuales: anotar, preguntar, definir palabra y leer reflexiones.
- **Exportación legible de anotaciones** (Ajustes → Tu Biblia) a texto plano con la acción nativa de guardar archivo; el historial de consultas se unifica en Guardados y «Para mí» rota pasajes por día para cada estado de ánimo. El recordatorio configurado confirma con Toast, no con diálogo de error.

## Reorganización exclusiva de Inicio

- **Sólo Inicio:** se sustituyen las tarjetas apiladas por los cinco accesos directos **Hoy**, **Biblioteca**, **Libros**, **Arte** y **Mapas**, colocados bajo la cabecera. Los accesos abren los destinos originales (misa, índice de los 73 libros, galería y atlas) sin modificar sus pantallas.
- **Las cinco pestañas inferiores** (**Inicio, Biblia, Misa, Para mí, Guardados**) conservan exactamente su código, estilo y comportamiento. También se conserva la cabecera original con su botón de Ajustes.
- En Inicio sólo se presentan los dos pasajes recomendados, tarjetas compactas pulsables y renovación de propuestas; se eliminan la ilustración gigante y las tarjetas de Misa/Libros/Arte/Lugares que obligaban a hacer scroll.
- Dentro del lector bíblico, una sola barra fija comparte espacio entre Lugares citados e Interpretar con IA; fuera del lector no aparece. Los demás mapas se abren desde Inicio o Biblia.
- Se conserva importación local del EPUB privado, avisos de actualización, anotaciones, ajustes, versión y firma. No se cambian los módulos de Misa, Biblioteca, Arte ni Mapas.
- La QA automatizada comprueba los enlaces superiores desde Inicio, su ausencia en las otras pantallas y la navegación inferior existente; falta prueba visual en teléfono real. El EPUB personal, los ajustes y los datos locales no se modifican.

## Importación EPUB con progreso visible

- Al seleccionar el EPUB personal aparece inmediatamente un diálogo modal persistente **Preparando tu Biblia** con indicador indeterminado, sin bloquear el hilo principal de Android.
- El usuario ve tres etapas reales: **texto bíblico**, **comentarios** e **introducciones**. Durante el procesamiento del texto, se informa de documentos procesados respecto al total detectado; en las otras etapas se informa periódicamente del número de documentos revisados. **No se muestra un porcentaje global inventado**.
- Se impide abrir una segunda importación mientras otra está en curso, se conserva temporalmente la orientación y el resultado final permanece visible hasta que el usuario lo confirma.
- Al acabar se informa de los versículos, comentarios e introducciones extraídos, diferenciando éxito, importación parcial de complementos y error. Se mantiene la transacción protectora de la biblioteca y del EPUB privado y no se registran sus textos ni datos sensibles.
- Se conservan las cinco pestañas inferiores, el esquema del lector, la firma de APK y las demás pantallas.
- Validación automática: compilación y pruebas unitarias de Android; **pendiente prueba manual con el EPUB privado en el teléfono**.

## Respaldo automático Groq (rama experimental)

- Gemini sigue siendo el proveedor principal. Ante cuota agotada (HTTP 429), error temporal de servidor (5xx) o timeout, Scriptura realiza **como máximo una** consulta de respaldo a Groq; los demás errores, incluidos los bloqueos de contenido, no provocan un cambio automático.
- El respaldo empieza **desactivado**. Para activarlo: Ajustes → Inteligencia artificial → Introducir clave Groq → Autorizar y activar respaldo automático. Guardar otra clave o eliminarla desactiva el respaldo y exige nuevo consentimiento.
- El consentimiento detalla que, **solo tras una consulta iniciada por el usuario**, podrían enviarse a Groq el pasaje, su referencia, un contexto que puede contener comentarios de Navarra y la pregunta. No se envían el EPUB completo, el historial, las notas privadas ni las credenciales.
- La clave de Groq se cifra con AES-GCM mediante Android Keystore con un alias propio. No se incluye en repositorio, APK ni copia de seguridad de Scriptura. La autorización se puede revocar en Ajustes.
- Ambas IA usan el mismo texto de instrucciones. Cada respuesta nueva identifica proveedor y modelo; las respuestas anteriores guardadas permanecen intactas y se respeta la clave histórica de caché para no perderlas.
- El modelo de respaldo inicial es `openai/gpt-oss-120b`. Su disponibilidad y cuota gratuita dependen de la cuenta Groq; consulta https://console.groq.com/docs/rate-limits. Groq permite habilitar Zero Data Retention en su consola (https://console.groq.com/docs/your-data), opción recomendada.
- No hay reintentos encadenados, biblioteca remota ni servidor intermediario. La compilación automatizada no prueba claves ni cuotas personales: hay que validar Gemini 429/503, Groq y revocación con una clave real en el móvil antes de publicar la versión.

## Biblioteca · Obras extracanonicas (0.9.0)

- La **Biblioteca**, accesible desde Inicio e independiente del menú Biblia, incluye seis evangelios apócrifos en español del archivo `JavierRB35/Scriptura-web/data/apocrypha/es`: Tomás, María, Pedro, Judas, Protoevangelio de Santiago y Evangelio de la infancia de Tomás. Funcionan sin Internet y sin importar la Biblia EPUB privada.
- **Advertencia editorial obligatoria:** son traducciones españolas de trabajo elaboradas a partir de las versiones inglesas de Mark M. Mattison publicadas en dominio público ([Gospels.net](https://www.gospels.net/)); no son traducciones directas de las lenguas antiguas ni cuentan aún con revisión filológica independiente. No forman parte de los 73 libros canónicos de la Biblia católica.
- Cada obra conserva las divisiones de su archivo (dichos, capítulos, unidades numeradas, secciones y marcas de página), sus lagunas, variantes y notas. **No se inventan números de versículos.** Las secciones de notas y apéndices están etiquetadas como material editorial.
- **Lectura continua (0.9.2):** los dichos de Tomás y las unidades de las otras cinco obras ya no obligan a pasar pantalla por cada breve fragmento. Cada obra se presenta en una única vista desplazable, con sus encabezados y numeraciones originales. El índice detallado está plegado por defecto y permite saltar a cualquier unidad; el lector guarda la última sección visible para continuar. Los controles ⋯ se aplican solo a su unidad correspondiente (favorito, interpretación, nota, copiar, compartir, escucha y fuente); la selección nativa conserva subrayados y anotaciones previas porque no cambian los índices ni offsets originales. Las notas y apéndices editoriales están diferenciados; no hay migraciones de datos.
- Se comparten los mecanismos de la app para selección contextual **Anotar, Subrayar, Definir, Interpretar con IA**, consulta libre, guardar interpretación sobre el texto, favoritos, historial, copiar, compartir, voz y tamaño/tema de lectura. El comentario automatizado distingue textos extracanonicos de la Biblia y requiere consentimiento específico antes de enviar fragmentos a Gemini/Groq.
- Las anotaciones se guardan en la base local existente de `study_annotations` usando un identificador independiente `LIB/<id>`; por tanto no se altera el EPUB, la base de versículos canónicos ni las claves API, y se reutilizan las copias de seguridad. Las referencias internas `LIB:<id>:<sección>` no se muestran como versículos. En exportaciones de notas se usa «sección», no «versículo».
- **Catálogo extensible:** se podrán añadir obras en una futura actualización incorporando `app/src/main/assets/library/<id>.md` y su entrada en `app/src/main/assets/library/catalog.json`. Mantener el orden y encabezados de una obra publicada preserva los anclajes de notas. La app no descarga ni modifica automáticamente textos de terceros.
- Las notas de edición de Navarra y el atlas bíblico no se atribuyen a estas obras; no se inventan dichos recursos. Las pruebas JVM comprueban estructura, anclajes, distinción canónica/extracanónica y el prompt. Pendiente de comprobación funcional de lectura y red real en teléfono.

## Pregunta a IA · Toda la Biblia

- En la pestaña **Biblia**, la nueva opción permite hacer preguntas sin seleccionar un libro.
- La IA propone posibles pasajes, pero Scriptura recupera su texto exclusivamente del EPUB personal importado. Solo responde cuando puede acompañar su explicación de citas que existen dentro de los versículos utilizados, enlazadas al lector y al versículo inicial.
- La aplicación no considera los conocimientos generales del modelo como fuente. Las interpretaciones deben comprobarse leyendo los textos y no sustituyen la doctrina oficial.
- La consulta necesita consentimiento específico. Se envía primero la pregunta y después un máximo de seis extractos locales (hasta 7.800 caracteres), sin enviar el EPUB completo ni anotaciones. Conserva el respaldo opcional Groq existente.
- **Historial de preguntas generales:** cada consulta que obtiene una respuesta y citas verificadas se conserva automáticamente en la base privada del dispositivo. En **Guardados → Mis preguntas a la IA** se puede revisar el historial por fecha, reabrir respuestas y navegar a los versículos originales. La sección también se abre desde **Biblia → Mis preguntas y respuestas**. Se reutiliza la tabla `reflections` ya incluida en las copias de seguridad, sin migración ni nuevas dependencias. Consultas fallidas o sin citas comprobables no se archivan.

## Privacidad y licencias

- **No se sube ni distribuye el EPUB protegido**. Cada usuario importa su propio ejemplar adquirido. Se copia y procesa exclusivamente en almacenamiento privado de Android.
- Las notas/explicaciones de Gemini son generadas por IA, pueden equivocarse y no constituyen doctrina oficial.
- Gemini recibe únicamente el pasaje y los datos de contexto que el usuario confirma enviar. Con consentimiento específico de respaldo, Groq puede recibir esos mismos datos cuando Gemini no esté disponible. La cuota gratuita de cada proveedor depende de su cuenta; la aplicación no activa facturación.
- La clave Gemini queda cifrada con Android Keystore, sin incorporarla al código ni guardarla en GitHub.
- El calendario litúrgico de la Misa consulta **lecturasdeldia.org**, un proyecto **independiente** que usa datos del leccionario de España. El texto oficial del leccionario es propiedad de la CEE. Los textos se leen en el sitio externo o en la traducción personal importada. Se deben contrastar variaciones locales.
- Las preferencias, favoritos, historial y consultas almacenadas son locales. No hay cuenta ni servidor propio.

## Firma estable de las actualizaciones

Requiere GitHub Repository Secrets (nunca publicar valores): `SCRIPTURA_KEYSTORE_BASE64`, `SCRIPTURA_KEYSTORE_PASSWORD`, `SCRIPTURA_KEY_PASSWORD`. El alias es `scriptura`. Todos los APK Release usan la misma firma y `applicationId=com.scriptura.app`.

La Action `.github/workflows/android-apk.yml` compila, verifica `apksigner`, crea un artefacto y publica una Release preliminar `v0.x.x-build.N` con APK directamente instalable. El `versionCode` crece con `GITHUB_RUN_NUMBER` para permitir actualizaciones sin desinstalar.

## Compilación en el móvil (solo diagnóstico)

AndroidIDE-Rv2, Java 17, SDK 34, AGP 8.7.3, Gradle 8.9. Ejecuta `sh build-on-phone.sh` dentro de `/storage/emulated/0/Download/Scriptura/`. La APK DEBUG local **no tiene la misma firma** que Release y no se instala sobre ella. Instala siempre la APK firmada publicada en GitHub.

## Desarrollo

Versión 0.3.0: biblioteca con lector y notas de Navarra, búsqueda literal y por palabra, interpretación opcional con Gemini, descubrimiento diario, estados de ánimo, misa por fecha (enlace y referencias desde un proveedor independiente), guardados y recordatorio diario. Se requiere verificar funcionamiento del importador con el EPUB real **en el móvil**, permisos y conectividad con la API Google configurada por el propietario.

## Limitaciones de validación

- La compilación automatizada **no sustituye** comprobar instalación, importación de un EPUB y funcionamiento del teléfono real. Debe verificarse tras instalar.
- Se comprueba la estructura del EPUB de Navarra aportado, pero **no se adjunta** al repositorio ni a Releases.
- Los comentarios extraídos son fragmentos del ejemplar privado y pueden faltar para algunos versículos.
- Lecturas del calendario: el proyecto externo cubre una ventana de fechas limitada, sus textos son propiedad de CEE. Scriptura abre la web en su propio visor y recupera referencias cuando consigue analizarlas. **No es una API oficial** y sus cambios pueden afectar la extracción.
- La consulta Gemini solo se valida en el dispositivo con una clave propia y una cuota disponible. Las respuestas no son magisterio de la Iglesia.

## Atlas geográfico preliminar (0.5.0)

- Sección **Lugares bíblicos** desde Inicio, sin añadir una sexta pestaña.
- Fichas con denominaciones actuales, coordenadas orientativas, referencias bíblicas y nivel de certeza.
- Itinerarios ilustrativos de Abraham, Jacob, Moisés, Jesús y Pablo con etapas seleccionadas.
- Atlas por libro para el canon de 73 libros: cuando aún no hay geografía catalogada, se avisa; no se inventan mapas.
- El botón «Lugares de este pasaje» busca topónimos citados en la selección, pero no es una identificación automática exhaustiva.
- Los esquemas de coordenadas **no son mapas topográficos ni rutas reales**: conectar puntos no implica conocer el camino histórico.
- Consulta opcional en OpenStreetMap externo, mediante acción explícita; requiere conexión a internet.
- Ampliaciones históricas y cartográficas pendientes en [#4](https://github.com/JavierRB35/Scriptura/issues/4).

El APK sigue firmado con el keystore privado de GitHub Actions; las credenciales, el EPUB personal y su contenido no están incluidos en el repositorio.

## Lectura contextual con Gemini y modos de pantalla — 0.7.9

- Seleccionar palabras o frases en el lector EPUB y elegir **Interpretar con Gemini** en el menú contextual de Android, junto a **Anotar**, **Subrayar** y **Definir**.
- En cada capítulo, **Lugares citados** y **✦ Interpretar con IA** comparten una barra fija: el primero muestra lugares mencionados en el capítulo; el segundo interpreta el fragmento seleccionado o el capítulo cuando no existe selección.
- El aviso de autorización explica exactamente qué sale del dispositivo: el fragmento elegido, su referencia y unos cientos de caracteres de contexto adyacente. **No se envían el EPUB completo, las notas privadas ni el historial de lectura**. Es necesaria la clave Gemini guardada en Android Keystore.
- El resultado aparece en un **cuadro de diálogo dentro de Scriptura** con scroll y botón **Cerrar**. No cambia de página ni invoca render(); al cerrar restaura la coordenada vertical original del lector. Los errores se muestran dentro del mismo cuadro.
- Para mantener referencias precisas, la selección debe empezar dentro del texto y tener como máximo 1.200 caracteres; puede abarcar varios versículos contiguos.
- Ajustes → Lectura → **Aspecto** permite cambiar entre **Normal** (estilo actual), **Lectura cómoda** (papel sepia y contraste suave) y **Ahorro de batería** (fondo negro y sin imagen decorativa en Inicio). Se guarda el modo elegido y se intenta preservar el desplazamiento al recrear el lector. Los colores y el tema de los diálogos se adaptan al modo OLED.
- El modo OLED puede reducir el consumo de pantalla en dispositivos OLED; no modifica el brillo automático del sistema ni promete evitar toda fatiga visual.
- Se mantienen la firma de actualizaciones, la biblioteca EPUB privada y todas las anotaciones locales.

## Lector bíblico · subrayados y regreso al versículo — 0.7.8

- La pestaña inferior «Buscar» pasa a llamarse **Biblia**. La búsqueda sigue disponible y la cabecera de la sección se titula «Leer y buscar en la Biblia».
- En el lector del EPUB de Navarra, seleccionar texto de un solo versículo y elegir **Subrayar** en el menú de selección nativo. No hace falta crear una nota. El subrayado se guarda como tipo `UNDERLINE` en la base local existente de anotaciones y se dibuja como línea bajo el texto, sin fondo.
- Pulsar el texto subrayado, o su entrada en «Mis subrayados y notas», permite **Quitar subrayado**, con confirmación; las notas previas permanecen intactas.
- Después de guardar o eliminar una anotación, el lector vuelve al **versículo correspondiente**, sin saltar al inicio del capítulo. El desplazamiento se calcula sobre el texto ya maquetado de la lectura actual.
- Mantener la misma firma Release y `applicationId` para actualizar 0.7.7 sin reinstalar ni perder EPUB, favoritos o anotaciones.
- La validación automatizada comprueba los anclajes y compilación, pero debe probarse la selección y el foco con el EPUB real y la interfaz Android.

## Actualización integrada — 0.7.7

- Al encontrar una nueva Release APK firmada, Scriptura muestra un aviso opcional con los botones **Actualizar** y **Más tarde**, además de una notificación Android de alta prioridad con acción **Actualizar** (si se ha concedido el permiso).
- Al tocar Actualizar, descarga directamente la APK desde **GitHub Releases público, sin token**, y valida el SHA-256 y la firma antes de instalarla. Si el repositorio vuelve a ser privado, admite el acceso autenticado con token de solo lectura. No abre navegador ni pantalla de GitHub.
- Solo acepta metadatos de la Release oficial con SHA-256 publicado, tamaño válido, nombre exacto y versión superior. Valida los bytes descargados, packageName, versionCode y firma respecto de la APK ya instalada antes de entregar el archivo en caché privada al instalador Android.
- Las descargas públicas jamás llevan token. Si se usa el respaldo privado, la credencial solo se envía a `api.github.com`, nunca a los servidores de redirección.
- Android pide **una única autorización inicial** para permitir a Scriptura lanzar su instalador cuando sea necesaria y **confirma cada instalación**. No hay instalación silenciosa ni desinstalación, y se conservan el EPUB privado y las bases de datos locales.
- El repositorio es **público**: no hace falta token para detectar ni descargar nuevas Releases. El token se conserva como alternativa opcional para repositorios privados.
- La comprobación de fondo solo avisa y nunca descarga sin que el usuario pulse Actualizar. La notificación emergente depende de ajustes/permisos de Android; el banner dentro de la app no requiere notificaciones.
- **Primera transición**: la versión 0.7.6 todavía abre GitHub y no puede incorporar por sí misma el nuevo flujo. Instalar la Release 0.7.7 firmada con el procedimiento anterior una sola vez; a partir de ahí funcionan las actualizaciones directas.

## Avisos automáticos de actualización — 0.5.1

- Scriptura consulta las versiones `0.x.y-build.N` **publicadas con APK** en las GitHub Releases de `JavierRB35/Scriptura`.
- **Acceso actual público:** GitHub permite consultar Releases sin autenticar. Si en el futuro Scriptura vuelve a ser privado, se puede configurar en Ajustes un Fine-grained personal access token limitado a Scriptura con permiso **Contents: Read**.
- El token se cifra con AES-GCM mediante Android Keystore y se guarda **solo en el almacenamiento privado del dispositivo**. No incluirlo en el ZIP, repositorio, APK ni secretos compartidos. Puede revocarse desde GitHub o borrarse en Ajustes.
- La aplicación realiza comprobaciones al abrir (con control de frecuencia) y mediante `JobScheduler` cada 12 horas, con conexión de red. Android puede retrasar las tareas periódicas; no existe garantía de notificación instantánea.
- Una actualización disponible se muestra en Inicio y, si está permitido, se envía una notificación Android en un canal independiente al recordatorio de lectura. Se notifica cada etiqueta una sola vez para evitar repeticiones.
- Al pulsar **Actualizar**, Scriptura descarga y verifica internamente la APK y abre el instalador de Android para pedir confirmación. **Jamás se instala automáticamente.**
- En Android 13+ hay que permitir `POST_NOTIFICATIONS` para los avisos del sistema, pero el banner dentro de la app no lo necesita.
- El modelo de versiones se comprueba con tests unitarios y no se notifica sobre borradores, tags sueltos ni Releases que carezcan de APK.
- Limitación de seguridad: si se configura un token para acceso privado, sigue siendo una credencial sensible cifrada en el Keystore. Usar permisos mínimos y caducidad; no hace falta para las actualizaciones públicas.
- Para comprobar un APK publicado nuevo, no basta un commit o una compilación de PR: debe existir una **Release** firmada descargable.

## Atlas interactivo sobre cartografía real (candidata 0.6.0)

- Los mapas de libro, recorrido y lugar usan ahora **cartografía OpenStreetMap real**, con desplazamiento, zoom, marcadores pulsables, numeración de etapas y las líneas de recorrido superpuestas. Ya no se dibujan únicamente sobre un fondo vacío.
- Fuente: © OpenStreetMap contributors, con atribución visible en la propia vista. Se consultan exclusivamente las teselas que muestra el usuario (https://tile.openstreetmap.org/...). La app se identifica mediante un User-Agent propio, emplea HTTPS, almacenamiento temporal >= 7 días y **no** descarga regiones completas ni realiza precargas masivas.
- La app no necesita una API key, servicio de Google Play, SDK de mapas ni facturación de Google Cloud.
- Botón **«Ver esta zona por satélite en Google Maps»**: abre Google Maps mediante su URL oficial `map_action=map&basemap=satellite`, sin incrustar el satélite ni trasladar las líneas de itinerario. El satélite externo no precisa clave del Maps SDK.
- **Sin conexión:** se conservan descripciones, lugares, rutas y teselas previamente visualizadas si continúan en la caché; puede verse un aviso cuando el fondo cartográfico no esté disponible. No constituye un sistema completo de mapas offline.
- Las líneas discontinuas representan **orden narrativo** de paradas, no carreteras modernas ni caminos bíblicos arqueológicamente demostrados.
- Cualquier ubicación catalogada como `DEBATED`, `APPROX` o `REGION` conserva su advertencia.
- El módulo continúa como atlas divulgativo **preliminar**; quedan por ampliar topónimos y geografía de todos los libros, además de probar carga real de teselas y funcionamiento con restricciones de red en dispositivos.

### Referencias de plataforma
- Política de teselas: https://operations.osmfoundation.org/policies/tiles/
- URLs oficiales de mapas satélite: https://developers.google.com/maps/documentation/urls/get-started
- Google Maps SDK Android (requiere clave y facturación; no utilizado): https://developers.google.com/maps/documentation/android-sdk/usage-and-billing

## Novedades preliminares 0.7.0: índice, mapas y arte

- **Inicio**: se retiran las tarjetas redundantes de estado de ánimo y búsqueda (ya existen sus pestañas). Permanecen lecturas del día, acceso al índice, galería y actualizaciones.
- **Mapas fijo**: banda persistente «MAPAS BÍBLICOS» justo encima de las cinco pestañas originales, sin sustituirlas.
- **Índice de 73 libros**: acceso desde Inicio y Buscar. Cada ficha muestra capítulos, mapa y un extracto abreviado de la introducción editorial extraída localmente del EPUB personal de Navarra. El EPUB privado **no se sube ni se incluye** en APK o GitHub. Algunos libros comparten introducciones editoriales, indicadas en la ficha.
- **Arte y Biblia**: galería editorial de 62 obras clásicas vinculadas a pasajes, con título, artista y fechas aproximadas; seis fichas por página. Las reproducciones se solicitan en Wikimedia Commons y solo se muestran si el resultado coincide razonablemente con la obra y posee licencia identificada como dominio público o Creative Commons.
- **Sin clave API de imágenes**: el usuario puede abrir la búsqueda en Wikimedia Commons o la ficha concreta verificada para comprobar derechos y autoría. Una búsqueda que no dé coincidencia fiable no muestra una obra distinta.
- Son representaciones artísticas históricas de relatos bíblicos, nunca fotografías de acontecimientos bíblicos ni sustituto de exégesis.
- **Compatibilidad**: cinco pestañas, Java17, SDK34, Gradle8.9, AGP8.7.3, aplicación/firma y datos locales intactos. No pasar a 1.0 hasta validar con EPUB y teléfono real.

## Lectura contextual y splash (0.7.1)

- La selección prolongada utiliza la barra estándar de Android, manteniendo `Copiar`, `Compartir` y `Seleccionar todo`. La acción añadida `Definir` abre un globo con el significado de palabras del glosario bíblico inicial.
- Para palabras no catalogadas, se ofrece Wikcionario externo. Con clave Gemini configurada, existe explicación contextual opcional con aviso y consentimiento antes de enviar datos.
- Splash de identidad v2.0 con símbolo vectorial libro y luz, paleta azul noche y oro y lema. Comienza una búsqueda no bloqueante de nuevas releases; si no responde GitHub, la app abre con normalidad.
- Inicio añade el símbolo del libro como ilustración propia. Se mantienen índice de libros, las obras pictóricas existentes, mapas con base geográfica real, cinco pestañas, EPUB local, seguridad y firma anterior.
- La lámina gráfica aportada en ZIP v2.0 es conceptual y no una captura ni licencia para distribuir arte de terceros; las imágenes históricas tienen su propio catálogo y crédito.

## Scriptura 0.7.2 · experiencia de primer uso

- **Primera apertura:** guía opcional visible en Inicio, que se puede ocultar y recuperar desde Ajustes → Cómo utilizar Scriptura. Importar EPUB no es obligatorio para consultar índice, mapas y arte.
- **Inicio más sencillo:** se reduce el tamaño del elemento gráfico y el acceso al token privado de actualizaciones deja de distraer a nuevos usuarios; las nuevas versiones disponibles sí se anuncian.
- **Índice de 73 libros:** búsqueda por nombre sin distinguir acentos ni mayúsculas, selección Antiguo/Nuevo Testamento y filas pulsables compactas. 46 libros antiguos + 27 nuevos (canon católico).
- **Navegación contextual:** desde una lectura se regresa a Inicio, Para mí, Guardados o al índice según de dónde se abrió. Se restaura el pasaje al recrear la actividad.
- **Sin EPUB:** cada pantalla explica qué falta y ofrece una acción real para importar, sin bloquear la exploración del índice, los mapas ni las obras.
- **Introducciones del EPUB Navarra:** SQLite asocia los extractos a la revisión local del EPUB para evitar mostrar introducciones de un archivo anterior; se permiten cargas parciales con ausencia explícita en libros que no se hayan reconocido.
- **Transparencia:** splash condicional, versión de ajustes derivada de la APK instalada y mensajes de error de token diferenciados. Sin enviar contenido editorial ni credenciales al repositorio.
- **Informe y evaluación:** `docs/INFORME_PRIMER_USO_0_7_2.md`. Revisión heurística del código, no estudio de usuarios real. Pendiente QA con EPUB privado en el móvil y pruebas TalkBack.

Conserva JDK17, compileSdk/targetSdk34, Gradle8.9, AGP8.7.3, las cinco pestañas, el acceso fijo a Mapas, `applicationId=com.scriptura.app` y el mismo keystore para actualizar sobre instalaciones existentes.

## Scriptura 0.7.3 · estudio de los lugares y lecturas renovadas

- **Recorridos bíblicos:** cada etapa numerada incluye lugar, acontecimiento narrado, pasajes seleccionados y acciones **Leer el pasaje**, **Situar en Google Maps** y **Conocer el lugar**. Los ocho itinerarios tienen 42 etapas narrativas contextualizadas. Las referencias se abren directamente en el lector del EPUB personal de Navarra; sin EPUB, se ofrece su importación, sin copiar ni publicar la edición.
- **Puntos del mapa:** al pulsar un marcador de ruta, libro o lugar se abre **Google Maps** con la posición señalada mediante Maps URLs (no OpenStreetMap). La capa cartográfica interactiva dentro de Scriptura sigue siendo OpenStreetMap, con la atribución © OpenStreetMap contributors. No se necesita una clave Google Maps SDK.
- **Zoom:** doble pulsación sobre el mapa, gesto de pinza con previsualización fluida y controles +/−; el lugar bajo los dedos se conserva al cambiar el nivel de zoom.
- **Inicio:** dos lecturas propuestas (una del Antiguo y otra del Nuevo Testamento), con una explicación explícita del criterio. **Ver otros dos pasajes** cambia la selección conservando la misma durante la navegación hasta renovar o pasar al día siguiente.
- **Imagen principal:** cuatro ilustraciones originales de escenas y paisajes evocadores de la Biblia, distribuidas como código gráfico **local** en la APK. Alternan cada día y al renovar Inicio; no muestran de nuevo el logo, que se conserva en la cabecera, ni necesitan conexión.
- **Textos de ayuda:** se han simplificado mensajes técnicos que distraían del estudio y se han convertido referencias antes estáticas en botones de lectura. Se mantienen únicamente avisos históricos necesarios cuando la identificación de un lugar es discutida o regional y la atribución cartográfica exigida por OpenStreetMap.
- **Validación:** pruebas unitarias del orden de etapas, relación con marcadores, enlaces a escrituras y coordenadas Google Maps. El emulador comprueba carga de teselas y presenta pantallas auténticas sin EPUB personal. Pendiente comprobar zoom multitáctil en móvil real, lectura del EPUB personal y vínculo desde todas las fichas.

El atlas reproduce lugares de geografía moderna, **no** una reconstrucción fiable de itinerarios antiguos; las etapas siguen un orden narrativo y no se deben interpretar como recorridos históricos exactos. Conserva la serie preliminar, el certificado de firma, `com.scriptura.app`, Java 17, SDK 34, Gradle 8.9 y AGP 8.7.3.


## Contexto histórico local (v0.7.4)

El lector incluye el desplegable «Contexto histórico», con 100 fichas introductorias offline sobre pueblos, grupos religiosos, trabajos, costumbres e instituciones. Explicaciones cortas y ampliables, bibliografía orientativa y distinción AT/NT. La base local \`scriptura_contexto.db\` es independiente de la Biblia privada. Véase \`docs/CONTEXTO_HISTORICO.md\`.

## Consulta ampliada de definiciones (rama de desarrollo)

- En un versículo, mantener pulsada **una sola palabra**, tocar **Definir** en la barra de selección de Android y consultar el glosario local.
- Desde el mismo globo de definición se puede buscar el término en **Enciclopedia Católica de ACI Prensa**, **Wikipedia en español** o **Wikcionario**, cada una abierta externamente por HTTPS. Se mantiene la explicación contextual opcional con Gemini y sus avisos previos.
- Las búsquedas externas se realizan solo al pulsar la fuente elegida y contienen únicamente la palabra, nunca el pasaje completo, la biblioteca EPUB, claves ni otros datos privados de Scriptura. Requieren conexión; una fuente puede no tener una entrada para ese término.
- La Enciclopedia Católica ofrece un recurso de consulta desde perspectiva católica, pero no sustituye los documentos oficiales del Magisterio. Wikipedia y Wikcionario son fuentes colaborativas, no doctrinales.
- No cambia `applicationId`, versión de la APK ni configuración de compilación o firma. Validar el menú contextual y los enlaces en un móvil Android antes de incorporar a la rama principal.


## Consulta de definiciones · 0.7.5

La selección larga del texto bíblico conserva Copiar/Compartir y ofrece Definir. El globo
es un diálogo accesible y desplazable: evita ocultar las fuentes en móviles pequeños.
También ofrece un enlace «¿No aparece Definir? Escribir palabra» para quien no consiga
seleccionar texto en su Android. Wikcionario y Wikipedia usan la página oficial de
búsqueda, no un artículo ficticio que podría dar 404. La Enciclopedia Católica abre
solo artículos concretos cuyos enlaces se comprobaron: Fariseos, Saduceos, Apóstoles
y Pecado (incluidas variantes gramaticales). Para otras palabras no se inventa una URL
de la Enciclopedia Católica. No se modifica la Biblia privada ni el acceso de GitHub.


## Estabilización 0.7.6 (sin funciones nuevas)

- La importación valida los 73 libros y al menos 25.000 versículos antes de reemplazar el EPUB. La sustitución guarda una copia temporal del archivo anterior y la restaura si la transacción SQLite no se confirma; los cambios no borran favoritos ni historial.
- Si la Biblia se importa pero la extracción secundaria de comentarios o introducciones falla, se informa explícitamente de que la importación fue parcial. No se presenta un fallo de comentarios como un error del EPUB completo.
- La programación de avisos de nuevas versiones ya no invalida el guardado de un token correcto si Android rechaza la tarea periódica; la comprobación manual continúa disponible.
- El desplegable de contexto histórico comienza cerrado en cada nuevo pasaje y no hereda el estado de la lectura anterior.
- Pruebas unitarias de sustitución y recuperación del EPUB sintético y prueba de emulador de instalación sobre la APK 0.7.5 firmada, preservando preferencias. **No se incluye el EPUB privado en CI**.
- Pendiente de prueba física: EPUB completo de Navarra, 73 libros y notas, Gemini real, fuente litúrgica y avisos en Android ARM64.
