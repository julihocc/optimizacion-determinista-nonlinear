# Biblia de la serie — Optimización Determinista al Oído

Documento maestro de diseño para el curso abierto de **NonLinear Academy** en formato videopodcast sobre optimización determinista.

---

## 1. Identidad de la serie

- **Título principal propuesto:** *Optimización determinista al oído: de la pizarra a Python*
- **Alternativas de título:**
  1. *Diálogos de optimización: teoría clásica y código en Python*
  2. *Del simplex a los grafos: curso en audio sobre optimización determinista*
- **Propósito:** enseñar optimización determinista de nivel universitario con rigor matemático e implementación computacional reproducible, aprovechando el formato de conversación guiada para hacer explícitas las dudas reales de quien aprende por primera vez.
- **Audiencia objetivo:** estudiantes de ingeniería, matemáticas aplicadas, ciencia de datos, economía cuantitativa y profesionales que desean pasar de intuiciones sueltas a modelos formales ejecutables en Python.
- **Idioma y estrategia bilingüe:** producción inicial completa en español (`es/episodios/`), con arquitectura preparada para derivar el espejo en inglés (`en/episodios/`) una vez validada la temporada.
- **Licencias:** Creative Commons - Atribución 4.0 Internacional (`CC BY 4.0`) para guiones, documentación y videos; licencia MIT para código fuente y cuadernos de Jupyter.

---

## 2. Elenco fijo y dinámica pedagógica

Como el formato no muestra personajes en pantalla, la audiencia distingue a los participantes únicamente por el timbre de voz, el ritmo del discurso, el tipo de preguntas que formulan y una etiqueta discreta de color en pantalla.

| Personaje | Rol | Perfil y función en cada episodio | Voz principal (`edge-tts`) y color Monokai |
|---|---|---|---|
| **Doctora Rebeca Guber** | Mentora histórica fija (Argentina, 1926–2020) | Doctora en matemáticas, coautora del manual *Sadosky-Guber* y madre fundadora de la computación científica en América Latina con la computadora Clementina. Conduce el episodio, modera la entrevista con el invitado histórico, estructura el ciclo de modelación matemática y guía la transición hacia Python con un tono cálido, preciso y riguroso. | `es-AR-ElenaNeural` (`rate: -2%`, `pitch: +0Hz`) · Cian `#66D9EF` |
| **Valeria** | Estudiante (perfil matemático) | Estudiante universitaria con formación sólida en álgebra lineal y análisis. Cuestiona los supuestos de convexidad, factibilidad, optimalidad, convergencia y dualidad; exige definiciones claras y demostraciones intuitivas antes de aceptar una fórmula. | `es-PE-CamilaNeural` (`rate: +3%`, `pitch: +3Hz`) · Naranja `#FD971F` |
| **Mateo** | Estudiante (perfil computacional) | Estudiante universitario enfocado en computación y ciencia de datos. Traduce la notación matemática a arreglos, diccionarios y modelos declarativos; verifica unidades, tiempos de ejecución, estabilidad numérica y reproducibilidad en Python. | `es-CO-GonzaloNeural` (`rate: +2%`, `pitch: +0Hz`) · Verde `#A6E22E` |

### Reglas de interacción del trío

- Valeria nunca escribe primero el código; pregunta por qué existe el óptimo o qué pasa si el conjunto factible no es acotado.
- Mateo nunca da por sentada una demostración sin comprobarla numéricamente; pregunta cómo se indexan los datos, qué estructura usa el solucionador y cómo se valida la salida.
- La Doctora Rebeca Guber evita el monólogo: enlaza las dudas de Valeria y Mateo con el criterio del invitado histórico y cierra cada bloque con una síntesis clara.

---

## 3. Política de invitados históricos

- **Criterio de selección:** todos los invitados históricos son figuras clásicas ya fallecidas de la investigación de operaciones, la economía matemática y la ciencia de la computación, evitando ficcionar a personas vivas. Se incluye expresamente a **Ailsa Land** (1927–2021) en el episodio sobre ramificación y acotamiento.
- **Rigor y tono:** cada invitado aporta el contexto real de por qué surgió el problema o algoritmo en su época, con precisión histórica y un toque ligero de humor ante la velocidad del software moderno como `HiGHS` o `Google OR-Tools`.
- **Momentos de intervención:**
  1. **Bloque conceptual e histórico:** conversa con la Doctora Rebeca Guber, Valeria y Mateo sobre la idea central del tema y las dificultades de cómputo en su tiempo.
  2. **Cierre de resultados en Python:** observa la ejecución del modelo moderno en pantalla y comenta la interpretación de la solución óptima frente a lo que antes tomaba semanas de cálculo manual.

---

## 4. Mapa completo de la temporada (dieciséis episodios)

Duración objetivo por episodio: **quince a veintidós minutos**. Todos los casos emplean conjuntos de datos sintéticos o abiertos reproducibles mediante semilla fija en Python.

| Episodio | Tema y subtemas cubiertos | Invitado histórico | Caso realista del episodio | Herramientas en Python |
|---|---|---|---|---|
| **Episodio 01** | **Apertura:** ¿Qué es optimizar de verdad? Mapa del curso y entorno de trabajo | Sin invitado histórico (presentación del trío fijo) | Asignación inicial de presupuesto de cómputo en dos variables para presentar el ciclo completo | `SciPy`, `Pyomo` con `HiGHS`, `Google OR-Tools`, `NetworkX` |
| **Episodio 02** | **Tema 1 (1.1, 1.2, 1.3):** Estructura del problema lineal; variables de decisión, restricciones y función objetivo; solución gráfica en dos variables | **Joseph Fourier** (1768–1830) | Planeación de mezcla energética renovable con dos fuentes de generación y límites de capacidad | `NumPy`, `Matplotlib`, `SciPy` (`linprog`) |
| **Episodio 03** | **Tema 2, parte 1 (2.1, 2.2):** Los siete pasos para construir modelos; ejemplos de modelación de mezcla y producción | **George Stigler** (1911–1991) | Dieta nutritiva de costo mínimo y mezcla industrial de materias primas | `SciPy` (`linprog`) |
| **Episodio 04** | **Tema 2, parte 2 (2.2):** Escalamiento multi-índice y planeación multiperiodo | **Leonid Kantorovich** (1912–1986) | Programación de producción e inventarios en una planta regional durante seis meses | `Pyomo` con `HiGHS`, `Google OR-Tools` |
| **Episodio 05** | **Tema 3, parte 1 (3.1, 3.2, 3.3, 3.4, 3.5, 3.6):** Forma estándar; tablero simplex; variables básicas y no básicas; criterio de optimalidad; variables de entrada y salida | **George Dantzig** (1914–2005) | Asignación de capacidad en talleres manufactureros (traza en instancia pequeña y verificación numérica) | `NumPy`, `SciPy` (`linprog` con `highs`) |
| **Episodio 06** | **Tema 3, parte 2 (3.7, 3.8, 3.9):** Soluciones óptimas alternativas; problemas no acotados; software para el algoritmo simplex | **George Dantzig** (segunda visita) | Diagnóstico de modelos de distribución mal acotados y planes alternativos de producción con igual ganancia | `SciPy`, `Pyomo` con `HiGHS`, `Google OR-Tools` |
| **Episodio 07** | **Tema 4 (4.1, 4.2, 4.3):** Método de la M-Grande; método de dos fases; problemas infactibles | **Abraham Charnes** (1917–1992) | Planeación de turnos con metas mínimas conflictivas y detección de restricciones incompatibles | `NumPy`, `SciPy` (`linprog`), `Pyomo` |
| **Episodio 08** | **Tema 5 (5.1, 5.2, 5.3, 5.4, 5.5, 5.6):** Introducción gráfica; rangos en coeficientes objetivo; costos reducidos; rangos en el lado derecho; precios sombra y precios duales; signos de los precios duales | **Tjalling Koopmans** (1910–1985) | Evaluación económica de ampliar capacidad en una micro-red eléctrica y lectura de precios duales | `SciPy` (marginales), `Pyomo` (sufijos duales), `Google OR-Tools` |
| **Episodio 09** | **Tema 6 (6.1, 6.2, 6.3, 6.4, 6.5):** Definición del problema dual; interpretación económica; teoremas de dualidad; holgura complementaria; algoritmo simplex dual | **John von Neumann** (1903–1957) | Valoración de recursos compartidos en una cooperativa logística y reoptimización ante una restricción nueva | `SciPy`, `Pyomo` con `HiGHS` |
| **Episodio 10** | **Tema 7, parte 1 (7.1, 7.2, 7.3, 7.4, 7.5):** Formulaciones del problema de transporte; soluciones básicas factibles; esquina noroeste; método de Vogel; algoritmo simplex de transporte | **Frank Lauren Hitchcock** (1875–1957) | Distribución de insumos médicos desde almacenes regionales hacia clínicas | `SciPy`, `Pyomo`, `Google OR-Tools` |
| **Episodio 11** | **Tema 7, parte 2 (7.6, 7.7):** El problema de asignación; método húngaro; unimodularidad total | **Harold Kuhn** (1925–2014) | Asignación óptima de brigadas de mantenimiento urbano a zonas de atención | `SciPy` (`linear_sum_assignment`), `Pyomo`, `Google OR-Tools` |
| **Episodio 12** | **Tema 8, parte 1 (8.1, 8.2):** Definiciones básicas de grafos y redes; problemas de camino más corto | **Edsger Dijkstra** (1930–2002) | Enrutamiento de vehículos de emergencia en una red vial urbana con tiempos variables | `NetworkX`, `Pyomo` |
| **Episodio 13** | **Tema 8, parte 2 (8.3, 8.4, 8.5):** Problemas de máximo flujo; problemas de flujo de costo mínimo; método simplex para redes | **Lester Ford** (1927–2017) y **Delbert Fulkerson** (1924–1976) | Detección de cuellos de botella en una red de distribución de agua y despacho a costo mínimo | `NetworkX`, `Google OR-Tools` (`SimpleMaxFlow`, `SimpleMinCostFlow`), `Pyomo` |
| **Episodio 14** | **Tema 9, parte 1 (9.1, 9.2):** Formulación de problemas enteros y binarios; método de planos cortantes | **Egon Balas** (1922–2019) | Selección de proyectos de infraestructura con presupuesto fijo y dependencias lógicas | `SciPy` (`milp`), `Pyomo` con `HiGHS`, `Google OR-Tools` |
| **Episodio 15** | **Tema 9, parte 2 (9.3):** Ramificación y acotamiento en programación entera mixta | **Ailsa Land** (1927–2021) | Localización de centros de acopio con costos fijos de apertura y análisis de brecha de relajación lineal | `SciPy` (`milp`), `Pyomo` con `HiGHS`, `Google OR-Tools` |
| **Episodio 16** | **Cierre integrador:** Del problema abierto al modelo correcto: cómo elegir entre lineal, redes y entera | Sin invitado nuevo (síntesis del trío fijo retomando los aportes de la temporada) | Problema híbrido de cadena de suministro con apertura de plantas, flujo en red y análisis de sensibilidad | `Pyomo` con `HiGHS`, `Google OR-Tools`, `NetworkX` |

---

## 5. Arquitectura interna de cada episodio (guion en cinco bloques)

Cada episodio sigue una estructura uniforme para mantener ritmo conversacional y claridad didáctica dentro de los quince a veintidós minutos:

1. **Bloque 1 — Gancho y planteamiento del problema (dos a tres minutos):** Mateo presenta el caso práctico del día con sus datos y restricciones cotidianas; Valeria identifica qué está en juego matemáticamente; la Doctora Rebeca Guber anuncia el objetivo del episodio.
2. **Bloque 2 — Entrevista conceptual con el invitado histórico (cuatro a cinco minutos):** la Doctora Rebeca Guber presenta al personaje histórico, quien explica la idea matemática central y su motivación original mientras Valeria pregunta por los supuestos clave.
3. **Bloque 3 — Formulación matemática formal en pizarra (cuatro a cinco minutos):** siguiendo siempre el contrato mínimo de notación (`conjuntos e índices`, `parámetros`, `variables de decisión`, `función objetivo`, `restricciones`), Valeria y la Doctora Rebeca Guber construyen el modelo en la pizarra vectorial.
4. **Bloque 4 — Implementación en Python y verificación (cuatro a seis minutos):** Mateo traduce el modelo a `SciPy`, `Pyomo`, `Google OR-Tools` o `NetworkX`, ejecuta el solucionador y valida unidades, factibilidad y holguras. El invitado histórico reacciona con humor ligero al resultado instantáneo.
5. **Bloque 5 — Interpretación y reto para la audiencia (dos a tres minutos):** el trío traduce los números a decisiones reales e invita a la audiencia a abrir el cuaderno en Google Colab y resolver los ejercicios propuestos al final.

### Contrato de guion estructurado

Los guiones de cada episodio se almacenarán en formato YAML o JSON por parlamento (`id_escena`, `hablante`, `texto`, `glosa_fonetica`, `elemento_visual`, `duracion_estimada`) para alimentar directamente el generador de audio con `edge-tts`, la captura de diapositivas HTML y la generación automática de subtítulos `.srt` y capítulos de YouTube.

---

## 6. Contrato visual sin personajes visibles y flujo técnico

- **Lienzo único (`1920x1080`, tema Monokai):** fondo `#272822`, texto principal `#F8F8F2`, comentarios `#75715E`, acentos `#66D9EF`, `#FD971F`, `#A6E22E`, `#AE81FF` y `#F92672`.
- **Cero avatares:** no se muestran retratos ni ilustraciones de los hablantes. En la parte superior o inferior aparece únicamente una barra discreta con el nombre completo, rol y punto de color del hablante activo.
- **Área central técnica:** reservada para ecuaciones vectoriales SVG generadas con `matplotlib` (`mathtext.fontset = "stix"`), diagramas de regiones factibles o redes, tablas de sensibilidad y bloques de código en Python con resaltado sintáctico.
- **Restricciones de ecuaciones en `matplotlib`:** evitar `\iff`, `\le`, `\ge` y `\land`; utilizar siempre `\Longleftrightarrow`, `\leq`, `\geq` y `,` o `\wedge`.
- **Motor de voces (`edge-tts`):** se emplean acentos latinoamericanos y españoles diferenciados por personaje (`es-AR-ElenaNeural` para la Doctora Rebeca Guber, `es-PE-CamilaNeural` para Valeria, `es-CO-GonzaloNeural` para Mateo, e invitados en `es-ES`, `es-CL`, `es-UY`, `es-EC` y `es-CR`, sin repetir país ni acento en ningún episodio) junto con el glosario fonético adaptado al español definido en [mapa-de-voces-edge-tts.json](mapa-de-voces-edge-tts.json).
- **Empaquetado audiovisual:** las miniaturas (`1280x720`), videos finales (`.mp4` con `h264_nvenc` y `loudnorm`), subtítulos `.srt` y fichas `-youtube.md` se guardan exclusivamente en `E:\Grabaciones\NonLinear Academy\optimizacion-determinista\`.

---

## 7. Estándar de cuadernos en Google Colab

Cada episodio tendrá un cuaderno único en `es/episodios/NN_titulo/NN_titulo.ipynb` con cinco secciones obligatorias:

1. **Encabezado e instalación reproducible:** enlace de apertura en Google Colab y celda única de instalación de dependencias (`pyomo`, `highspy`, `ortools`, `networkx`, `scipy`, `matplotlib`, `numpy`).
2. **Datos del caso con semilla fija:** generación o carga reproducible del conjunto de datos sintético o abierto del episodio.
3. **Formulación matemática y código paso a paso:** correspondencia directa entre las ecuaciones de la pizarra y las variables, objetivo y restricciones en Python.
4. **Verificación e interpretación:** comprobación de estado del solucionador, consistencia dimensional, holguras, precios sombra o brecha de optimalidad, más visualización gráfica.
5. **Ejercicios cortos con solución:** dos o tres ejercicios breves de práctica al final del cuaderno con su celda de solución comentada.

---

## 8. Plan de producción y ruta bilingüe

1. **Fase 1 — Prueba auditiva y piloto del Episodio 01:** generar una muestra audiovisual piloto para validar acentos diferenciados y pronunciación fonética entre la Doctora Rebeca Guber, Valeria, Mateo y el invitado histórico; luego producir el guion, el lienzo HTML y el cuaderno del Episodio 01.
2. **Fase 2 — Temporada completa en español:** producir por bloques (Bloque 1: episodios 02 al 09; Bloque 2: episodios 10 al 16) manteniendo validación fonética y de formato antes de renderizar en lote.
3. **Fase 3 — Espejo en inglés (`en/episodios/`):** adaptar guiones, cuadernos y voces (`en-US-AriaNeural` y voces masculinas `en-US`) una vez publicada y validada la temporada en español.
