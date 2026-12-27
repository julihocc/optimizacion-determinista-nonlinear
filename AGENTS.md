# Instrucciones para agentes — `optimizacion-determinista-nonlinear`

Este repositorio aloja el diseño, los guiones estructurados y los cuadernos reproducibles del curso abierto de optimización determinista en formato videopodcast para **NonLinear Academy**.

## Reglas operativas obligatorias

1. **Independencia total del curso:** este proyecto es completamente independiente de cursos universitarios presenciales o institucionales. No incluir códigos de asignaturas ni referencias a instituciones externas en guiones, cuadernos, fichas o documentación.
2. **Separación de almacenamiento:** guardar en este repositorio únicamente archivos fuente y documentación (`.md`, `.json`, `.yaml`, `.py`, `.ipynb`, `.html`, `.tex`). Guardar todos los paquetes audiovisuales pesados (`.mp4`, `-miniatura.png`, `.srt`, `-youtube.md`, audios temporales) en `E:\Grabaciones\NonLinear Academy\optimizacion-determinista\`.
3. **Sin personajes visibles en pantalla:** no incluir avatares, retratos ni ilustraciones de personajes en el lienzo del video. La pantalla (`1920x1080`, tema Monokai) muestra exclusivamente el contenido técnico (fórmulas, gráficas, diagramas y código en Python) junto con una barra discreta de identificación del hablante activo (nombre, rol y color).
4. **Reglas de redacción en español:** no utilizar abreviaturas en guiones, subtítulos, fichas de YouTube ni documentación (nunca escribir `p. ej.`, `etc.`, `Dra.`, `ep.`, `hrs`; escribir siempre las palabras completas: «por ejemplo», «Doctora», «episodio», «horas»).
5. **Voces verificadas y validación fonética previa:**
   - Usar exclusivamente los identificadores de voz verificados en [mapa-de-voces-edge-tts.json](diseno/mapa-de-voces-edge-tts.json), manteniendo acentos latinoamericanos y españoles diferenciados por personaje (`es-AR-ElenaNeural` para la Doctora Rebeca Guber, `es-PE-CamilaNeural` para Valeria, `es-CO-GonzaloNeural` para Mateo, y voces en `es-ES`, `es-CL`, `es-UY`, `es-EC` y `es-CR` para los invitados históricos, sin repetir acento en ningún episodio) junto con el glosario fonético adaptado al español.
   - Limitar la concurrencia en `edge-tts` (`asyncio.Semaphore(2)`) con hasta tres reintentos ante `NoAudioReceived`.
   - Antes de producir episodios en lote, generar una muestra corta de audio para validar el contraste entre voces y la pronunciación del glosario fonético.
6. **Flujo técnico de NonLinear Academy:**
   - Captura HTML con Microsoft Edge sin interfaz (`msedge.exe --headless=new --remote-debugging-port=...`) usando un perfil temporal (`tempfile.mkdtemp`).
   - Fórmulas matemáticas vectoriales renderizadas con `matplotlib` (`mathtext.fontset = "stix"`) a SVG transparente incrustado como Data URI, evitando `\iff`, `\le`, `\ge` y `\land` (usar `\Longleftrightarrow`, `\leq`, `\geq` y `,` o `\wedge`).
   - Codificación con `ffmpeg` pasando `-t {dur_audio + 0.5:.3f}`, `-af "loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=0.5"`, `-c:v h264_nvenc -preset p4 -cq 22 -pix_fmt yuv420p` y `-c:a aac -b:a 192k`.
   - Resolución de video `1920x1080` y miniatura `1280x720`.
7. **Control de versiones:** no ejecutar `git commit` ni `git push` de forma automática sin confirmación explícita del usuario.
8. **Archivos de control:** mantener actualizados `MEMORY.md`, `TODO.md` y `CHANGELOG.md` usando fechas con el nombre del mes completo y sin abreviaturas.
