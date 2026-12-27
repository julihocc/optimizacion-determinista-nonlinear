# Optimización Determinista al Oído — NonLinear Academy

Curso abierto de **NonLinear Academy** en formato videopodcast sobre optimización determinista, desde los fundamentos matemáticos y geométricos hasta su implementación reproducible en Python.

## Propuesta del curso

- **Formato sin personajes visibles:** en pantalla únicamente se muestran ecuaciones vectoriales, gráficas, diagramas de redes, tablas y código en vivo con tema Monokai (`1920x1080`), acompañados por una barra discreta que identifica a quien habla.
- **Narrativa en diálogo:** cada episodio reúne a dos estudiantes universitarios con perfiles complementarios y a una experta facilitadora que conversan con figuras históricas clásicas de la investigación de operaciones y la matemática aplicada.
- **Temporada:** dieciséis episodios de quince a veintidós minutos, primero en español (`es/`) y con arquitectura preparada para su espejo futuro en inglés (`en/`).

## Elenco fijo

- **Doctora Rebeca Guber (Argentina, 1926–2020):** mentora histórica fija. Doctora en matemáticas, coautora del manual *Sadosky-Guber* y madre fundadora de la computación científica en América Latina con la computadora Clementina. Modera la conversación con cada invitado histórico, estructura el ciclo completo de modelación y guía la transición de la teoría a Python.
- **Valeria:** estudiante universitaria con perfil matemático y geométrico. Cuestiona supuestos, convexidad, optimalidad, convergencia y dualidad.
- **Mateo:** estudiante universitario con perfil computacional y de ciencia de datos. Traduce el modelo a estructuras de datos, código reproducible y pruebas en Python.

## Herramientas y cuadernos en Google Colab

Cada episodio incluye un cuaderno ejecutable en Google Colab (ubicado en `es/episodios/`) con datos sintéticos o abiertos reproducibles mediante semilla fija y una sección final de ejercicios cortos con solución. Se emplean exclusivamente bibliotecas abiertas:

- `SciPy` (`scipy.optimize.linprog`, `scipy.optimize.milp`, `scipy.optimize.linear_sum_assignment` con motor `HiGHS`)
- `Pyomo` con solucionador `HiGHS` (`highspy`)
- `Google OR-Tools` (`ortools`)
- `NetworkX` (`networkx`)
- `NumPy` y `Matplotlib`

## Mapa de los dieciséis episodios y cuadernos

1. **Episodio 01 — Apertura:** [¿Qué es optimizar de verdad? Mapa del curso y entorno en Python](es/episodios/01_que_es_optimizar/01_que_es_optimizar.ipynb).
2. **Episodio 02 — Tema 1:** [El problema de programación lineal y su geometría en el plano](es/episodios/02_programacion_lineal_geometria/02_programacion_lineal_geometria.ipynb) (invitado: Joseph Fourier).
3. **Episodio 03 — Tema 2 (parte 1):** [Los siete pasos para modelar y los clásicos de mezcla y producción](es/episodios/03_modelacion_siete_pasos_mezcla/03_modelacion_siete_pasos_mezcla.ipynb) (invitado: George Stigler).
4. **Episodio 04 — Tema 2 (parte 2):** [Escalamiento multi-índice y planeación multiperiodo](es/episodios/04_modelacion_multiindice_multiperiodo/04_modelacion_multiindice_multiperiodo.ipynb) (invitado: Leonid Kantorovich).
5. **Episodio 05 — Tema 3 (parte 1):** [El método simplex por dentro: bases, pivoteo y optimalidad](es/episodios/05_metodo_simplex_mecanica/05_metodo_simplex_mecanica.ipynb) (invitado: George Dantzig).
6. **Episodio 06 — Tema 3 (parte 2):** [Óptimos alternativos, problemas no acotados y software moderno](es/episodios/06_metodo_simplex_casos_especiales/06_metodo_simplex_casos_especiales.ipynb) (invitado: George Dantzig).
7. **Episodio 07 — Tema 4:** [Soluciones iniciales e infactibilidad: método de la M-Grande y dos fases](es/episodios/07_soluciones_iniciales_infactibilidad/07_soluciones_iniciales_infactibilidad.ipynb) (invitado: Abraham Charnes).
8. **Episodio 08 — Tema 5:** [Análisis de sensibilidad: costos reducidos, rangos y precios sombra](es/episodios/08_analisis_de_sensibilidad/08_analisis_de_sensibilidad.ipynb) (invitado: Tjalling Koopmans).
9. **Episodio 09 — Tema 6:** [Dualidad, holgura complementaria y el algoritmo simplex dual](es/episodios/09_dualidad_y_simplex_dual/09_dualidad_y_simplex_dual.ipynb) (invitado: John von Neumann).
10. **Episodio 10 — Tema 7 (parte 1):** [El problema de transporte: esquina noroeste, método de Vogel y simplex de transporte](es/episodios/10_modelos_de_transporte/10_modelos_de_transporte.ipynb) (invitado: Frank Lauren Hitchcock).
11. **Episodio 11 — Tema 7 (parte 2):** [El problema de asignación, el método húngaro y la unimodularidad total](es/episodios/11_asignacion_y_metodo_hungaro/11_asignacion_y_metodo_hungaro.ipynb) (invitado: Harold Kuhn).
12. **Episodio 12 — Tema 8 (parte 1):** [Redes y camino más corto: del grafo al algoritmo](es/episodios/12_redes_y_camino_mas_corto/12_redes_y_camino_mas_corto.ipynb) (invitado: Edsger Dijkstra).
13. **Episodio 13 — Tema 8 (parte 2):** [Flujo máximo, flujo de costo mínimo y método simplex para redes](es/episodios/13_flujo_maximo_y_costo_minimo/13_flujo_maximo_y_costo_minimo.ipynb) (invitados: Lester Ford y Delbert Fulkerson).
14. **Episodio 14 — Tema 9 (parte 1):** [Programación entera: variables binarias, restricciones lógicas y planos cortantes](es/episodios/14_programacion_entera_planos_cortantes/14_programacion_entera_planos_cortantes.ipynb) (invitado: Egon Balas).
15. **Episodio 15 — Tema 9 (parte 2):** [Ramificación y acotamiento: cómo exploran los solucionadores el árbol discreto](es/episodios/15_ramificacion_y_acotamiento/15_ramificacion_y_acotamiento.ipynb) (invitada: Ailsa Land).
16. **Episodio 16 — Cierre integrador:** [Del problema abierto al modelo correcto: cómo elegir entre lineal, redes y entera](es/episodios/16_cierre_integrador/16_cierre_integrador.ipynb).

## Documentación de diseño

- [Biblia de la serie](diseno/biblia-de-la-serie.md)
- [Mapa de voces en edge-tts](diseno/mapa-de-voces-edge-tts.json)

## Licencias

- Contenidos educativos, guiones y documentación: **Creative Commons - Atribución 4.0 Internacional (CC BY 4.0)**.
- Código fuente y cuadernos de Jupyter: **Licencia MIT**.
