"""Genera una muestra audiovisual piloto 1920x1080 sin personajes visibles."""

from __future__ import annotations

import asyncio
import base64
import html
import io
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

import edge_tts
import matplotlib
import matplotlib.pyplot as plt
import numpy as np

from generar_muestra_voces import (
    ESCENA_PRUEBA,
    MAPA_VOCES_PATH,
    SALIDA_DIR,
    _cargar_config_personaje,
    _sintetizar_segmento,
    aplicar_glosario_fonetico,
)

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def _encontrar_edge() -> Path:
    candidatos = [
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    ]
    for ruta in candidatos:
        if ruta.exists():
            return ruta
    en_path = shutil.which("msedge") or shutil.which("msedge.exe")
    if en_path:
        return Path(en_path)
    raise FileNotFoundError("No se encontró msedge.exe en el sistema.")


def _ecuacion_a_svg_data_uri(expresion: str, fontsize: int = 28, color: str = "#F8F8F2") -> str:
    fig = plt.figure(figsize=(8.0, 1.4), dpi=180)
    fig.patch.set_alpha(0.0)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    ax.text(
        0.5,
        0.5,
        f"${expresion}$",
        fontsize=fontsize,
        color=color,
        ha="center",
        va="center",
        transform=ax.transAxes,
    )
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def _grafica_poliedro_svg_data_uri() -> str:
    fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")

    x1 = np.linspace(0, 6.5, 400)
    y_c1 = 6.0 - x1
    y_c2 = (8.0 - x1) / 2.0
    y_c3 = np.full_like(x1, 3.0)

    ax.plot(x1, y_c1, color="#66D9EF", linewidth=2.2, label=r"$x_1 + x_2 \leq 6$")
    ax.plot(x1, y_c2, color="#A6E22E", linewidth=2.2, label=r"$x_1 + 2x_2 \leq 8$")
    ax.plot(x1, y_c3, color="#FD971F", linewidth=2.2, label=r"$x_2 \leq 3$")

    vertices = np.array([[0, 0], [6, 0], [4, 2], [2, 3], [0, 3]])
    ax.fill(vertices[:, 0], vertices[:, 1], color="#66D9EF", alpha=0.18)
    ax.scatter(vertices[:, 0], vertices[:, 1], color="#F8F8F2", s=55, zorder=5)
    ax.scatter([4], [2], color="#F92672", s=130, zorder=6, label="Óptimo (4, 2)")

    ax.annotate(
        "(4, 2)",
        xy=(4, 2),
        xytext=(4.35, 2.35),
        color="#F92672",
        fontsize=12,
        fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": "#F92672", "lw": 1.5},
    )

    ax.set_xlim(0, 6.5)
    ax.set_ylim(0, 4.5)
    ax.set_xlabel(r"$x_1$", color="#F8F8F2", fontsize=13)
    ax.set_ylabel(r"$x_2$", color="#F8F8F2", fontsize=13)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="upper right", facecolor="#272822", edgecolor="#75715E", fontsize=10)
    for text in leg.get_texts():
        text.set_color("#F8F8F2")

    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def _envolver_html(cfg: dict, titulo_escena: str, cuerpo_html: str) -> str:
    nombre = html.escape(cfg["nombre_completo"])
    rol_texto = cfg.get("rol") or f"Invitado histórico ({cfg.get('fechas', '')})"
    rol = html.escape(rol_texto)
    color = cfg["color_monokai"]
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1920px;
    height: 1080px;
    background: #272822;
    color: #F8F8F2;
    font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  .topbar {{
    height: 92px;
    background: #1E1F1C;
    border-bottom: 3px solid {color};
    padding: 0 56px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .speaker {{
    display: flex;
    align-items: center;
    gap: 18px;
  }}
  .dot {{
    width: 18px;
    height: 18px;
    border-radius: 50%;
    background: {color};
    box-shadow: 0 0 14px {color};
  }}
  .speaker-name {{
    font-size: 28px;
    font-weight: 700;
    color: {color};
  }}
  .speaker-role {{
    font-size: 22px;
    color: #CFCFC2;
    margin-left: 8px;
  }}
  .brand {{
    font-size: 22px;
    color: #75715E;
    letter-spacing: 0.6px;
  }}
  .main {{
    flex: 1;
    padding: 54px 72px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 32px;
  }}
  h1 {{
    font-size: 46px;
    font-weight: 700;
    color: #F8F8F2;
    border-left: 6px solid {color};
    padding-left: 22px;
  }}
  .grid-2 {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 40px;
    align-items: center;
  }}
  .card {{
    background: #1E1F1C;
    border: 1px solid #3E3D32;
    border-radius: 14px;
    padding: 32px 36px;
  }}
  .card h2 {{
    font-size: 28px;
    color: #66D9EF;
    margin-bottom: 18px;
  }}
  .step-list {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 24px;
  }}
  .step {{
    background: #1E1F1C;
    border-top: 4px solid #66D9EF;
    border-radius: 12px;
    padding: 28px;
  }}
  .step-num {{
    font-size: 20px;
    font-weight: 700;
    color: #A6E22E;
    margin-bottom: 10px;
  }}
  .step-title {{
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 12px;
  }}
  .step p {{
    font-size: 21px;
    line-height: 1.45;
    color: #CFCFC2;
  }}
  pre {{
    font-family: "Cascadia Code", "Consolas", monospace;
    font-size: 24px;
    line-height: 1.5;
    color: #F8F8F2;
    white-space: pre-wrap;
  }}
  .kw {{ color: #F92672; }}
  .fn {{ color: #A6E22E; }}
  .str {{ color: #E6DB74; }}
  .cm {{ color: #75715E; }}
  .num {{ color: #AE81FF; }}
</style>
</head>
<body>
  <header class="topbar">
    <div class="speaker">
      <span class="dot"></span>
      <span class="speaker-name">{nombre}</span>
      <span class="speaker-role">· {rol}</span>
    </div>
    <div class="brand">NonLinear Academy · Optimización determinista al oído</div>
  </header>
  <main class="main">
    <h1>{html.escape(titulo_escena)}</h1>
    {cuerpo_html}
  </main>
</body>
</html>"""


def _construir_htmls(mapa: dict, html_dir: Path) -> list[Path]:
    eq_obj = _ecuacion_a_svg_data_uri(r"\min_{x \in \mathbb{R}^n} \; c^T x", fontsize=30, color="#A6E22E")
    eq_res = _ecuacion_a_svg_data_uri(r"\mathrm{sujeto\ a:} \quad A x \leq b, \quad x \geq 0", fontsize=28, color="#66D9EF")
    graf_poly = _grafica_poliedro_svg_data_uri()

    escenas = [
        (
            "rebeca_guber",
            "Del problema real al código reproducible en Python",
            """
            <div class="card" style="padding: 36px 42px;">
              <h2>Optimización determinista al oído · Temporada piloto</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Cuatro etapas conectadas en cada episodio: intuición histórica, formulación algebraica formal,
                implementación en software abierto e interpretación económica de resultados.
              </p>
            </div>
            <div class="step-list">
              <div class="step">
                <div class="step-num">ETAPA 01</div>
                <div class="step-title">Enunciado</div>
                <p>Identificar decisiones, recursos escasos y objetivo cuantificable.</p>
              </div>
              <div class="step" style="border-top-color: #FD971F;">
                <div class="step-num">ETAPA 02</div>
                <div class="step-title">Modelo formal</div>
                <p>Conjuntos, parámetros, variables, función objetivo y restricciones.</p>
              </div>
              <div class="step" style="border-top-color: #A6E22E;">
                <div class="step-num">ETAPA 03</div>
                <div class="step-title">Cómputo abierto</div>
                <p>Implementación en Python con SciPy, Pyomo, Google OR-Tools y NetworkX.</p>
              </div>
              <div class="step" style="border-top-color: #AE81FF;">
                <div class="step-num">ETAPA 04</div>
                <div class="step-title">Interpretación</div>
                <p>Validar factibilidad, holguras, precios duales y sensibilidad.</p>
              </div>
            </div>
            """,
        ),
        (
            "valeria",
            "Geometría del problema lineal y vértices del poliedro",
            f"""
            <div class="grid-2">
              <div class="card" style="display:flex; flex-direction:column; gap:24px;">
                <h2>Forma canónica del modelo</h2>
                <img src="{eq_obj}" alt="Objetivo lineal" style="width:100%;" />
                <img src="{eq_res}" alt="Restricciones lineales" style="width:100%;" />
                <p style="font-size: 22px; line-height: 1.5; color: #CFCFC2;">
                  Cuando el conjunto factible es un poliedro convexo acotado y no vacío,
                  el óptimo se alcanza en al menos uno de sus puntos extremos.
                </p>
              </div>
              <div class="card" style="display:flex; justify-content:center; align-items:center;">
                <img src="{graf_poly}" alt="Poliedro factible" style="width:100%; max-height:580px;" />
              </div>
            </div>
            """,
        ),
        (
            "mateo",
            "Implementación en Python con SciPy y motor HiGHS",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Código en Google Colab</h2>
                <pre><span class="kw">from</span> scipy.optimize <span class="kw">import</span> <span class="fn">linprog</span>

c = [<span class="num">-3</span>, <span class="num">-2</span>]
A = [[<span class="num">1</span>, <span class="num">1</span>], [<span class="num">1</span>, <span class="num">2</span>], [<span class="num">0</span>, <span class="num">1</span>]]
b = [<span class="num">6</span>, <span class="num">8</span>, <span class="num">3</span>]

res = <span class="fn">linprog</span>(c, A_ub=A, b_ub=b, method=<span class="str">"highs"</span>)
<span class="fn">print</span>(res.x, -res.fun)</pre>
              </div>
              <div class="card">
                <h2>Salida verificada del solucionador</h2>
                <pre><span class="cm"># Estado: Optimalidad alcanzada</span>
x* = [<span class="num">4.0</span>, <span class="num">2.0</span>]
z* = <span class="num">16.0</span>

<span class="cm"># Ecosistema del curso:</span>
- SciPy + HiGHS
- Pyomo + highspy
- Google OR-Tools
- NetworkX</pre>
              </div>
            </div>
            """,
        ),
        (
            "george_dantzig",
            "De las calculadoras mecánicas de 1947 al motor HiGHS",
            """
            <div class="grid-2">
              <div class="card" style="border-left: 5px solid #AE81FF;">
                <h2 style="color: #AE81FF;">1947 · Algoritmo simplex manual</h2>
                <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                  Pivoteo paso a paso sobre tableros en papel y calculadoras mecánicas de escritorio.
                  Un modelo mediano podía exigir semanas de trabajo de un equipo completo.
                </p>
              </div>
              <div class="card" style="border-left: 5px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Hoy · Solucionadores en Python</h2>
                <p style="font-size: 25px; line-height: 1.55; color: #F8F8F2;">
                  La misma geometría de vértices y bases ejecutada con precisión numérica en
                  milisegundos dentro de Google Colab, lista para analizar sensibilidad y redes.
                </p>
              </div>
            </div>
            """,
        ),
    ]

    rutas: list[Path] = []
    for idx, (clave, titulo, cuerpo) in enumerate(escenas, start=1):
        cfg = _cargar_config_personaje(mapa, clave)
        ruta = html_dir / f"escena_{idx:02d}_{clave}.html"
        ruta.write_text(_envolver_html(cfg, titulo, cuerpo), encoding="utf-8")
        rutas.append(ruta)
    return rutas


def _capturar_png_edge(edge_path: Path, html_path: Path, png_path: Path, perfil_dir: Path) -> None:
    cmd = [
        str(edge_path),
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        "--window-size=1920,1080",
        "--hide-scrollbars",
        f"--user-data-dir={perfil_dir}",
        f"--screenshot={png_path}",
        html_path.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 or not png_path.exists():
        raise RuntimeError(f"Edge falló capturando {html_path.name}: {res.stderr}")


def _duracion_audio(audio_path: Path) -> float:
    res = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(audio_path),
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return float(res.stdout.strip())


def _renderizar_escena(png_path: Path, audio_path: Path, duracion: float, salida_mp4: Path) -> None:
    dur_total = duracion + 0.5
    cmd = [
        "ffmpeg",
        "-y",
        "-loop",
        "1",
        "-i",
        str(png_path),
        "-i",
        str(audio_path),
        "-t",
        f"{dur_total:.3f}",
        "-vf",
        "scale=1920:1080,format=yuv420p",
        "-af",
        "loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur=0.5",
        "-c:v",
        "h264_nvenc",
        "-preset",
        "p4",
        "-cq",
        "22",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        str(salida_mp4),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg falló en {salida_mp4.name}: {res.stderr}")


def _formato_srt(segundos: float) -> str:
    ms_totales = int(round(segundos * 1000))
    horas, resto = divmod(ms_totales, 3_600_000)
    minutos, resto = divmod(resto, 60_000)
    segs, ms = divmod(resto, 1000)
    return f"{horas:02d}:{minutos:02d}:{segs:02d},{ms:03d}"


def _escribir_srt(duraciones: list[float], srt_path: Path) -> None:
    lineas: list[str] = []
    acumulado = 0.0
    for idx, ((_, texto), dur) in enumerate(zip(ESCENA_PRUEBA, duraciones), start=1):
        inicio = acumulado
        fin = acumulado + dur
        lineas.append(f"{idx}\n{_formato_srt(inicio)} --> {_formato_srt(fin)}\n{texto}\n")
        acumulado += dur + 0.5
    srt_path.write_text("\n".join(lineas), encoding="utf-8")


async def main() -> None:
    mapa = json.loads(MAPA_VOCES_PATH.read_text(encoding="utf-8"))
    glosario = mapa.get("glosario_fonetico_base", {})
    edge_path = _encontrar_edge()
    SALIDA_DIR.mkdir(parents=True, exist_ok=True)

    tmp_dir = Path(tempfile.mkdtemp(prefix="nl_video_piloto_"))
    try:
        html_dir = tmp_dir / "html"
        png_dir = tmp_dir / "png"
        audio_dir = tmp_dir / "audio"
        clip_dir = tmp_dir / "clips"
        perfil_dir = tmp_dir / "edge_profile"
        for d in (html_dir, png_dir, audio_dir, clip_dir, perfil_dir):
            d.mkdir(parents=True, exist_ok=True)

        htmls = _construir_htmls(mapa, html_dir)
        pngs: list[Path] = []
        for html_path in htmls:
            png_path = png_dir / f"{html_path.stem}.png"
            _capturar_png_edge(edge_path, html_path, png_path, perfil_dir)
            pngs.append(png_path)

        semaforo = asyncio.Semaphore(int(mapa["politica_voces"]["concurrencia_maxima"]))
        reintentos = int(mapa["politica_voces"]["reintentos_por_segmento"])
        audios: list[Path] = []
        tareas = []
        for idx, (clave, texto) in enumerate(ESCENA_PRUEBA, start=1):
            cfg = _cargar_config_personaje(mapa, clave)
            audio_path = audio_dir / f"seg_{idx:02d}_{clave}.mp3"
            audios.append(audio_path)
            tareas.append(
                _sintetizar_segmento(
                    semaforo=semaforo,
                    texto=aplicar_glosario_fonetico(texto, glosario),
                    voice=cfg["voice"],
                    rate=cfg["rate"],
                    pitch=cfg["pitch"],
                    destino=audio_path,
                    reintentos=reintentos,
                )
            )
        await asyncio.gather(*tareas)

        duraciones = [_duracion_audio(a) for a in audios]
        clips: list[Path] = []
        for idx, (png_path, audio_path, dur) in enumerate(zip(pngs, audios, duraciones), start=1):
            clip_path = clip_dir / f"clip_{idx:02d}.mp4"
            _renderizar_escena(png_path, audio_path, dur, clip_path)
            clips.append(clip_path)

        lista_concat = tmp_dir / "concat.txt"
        lista_concat.write_text(
            "\n".join(f"file '{c.as_posix()}'" for c in clips),
            encoding="utf-8",
        )
        video_final = SALIDA_DIR / "muestra_video_piloto.mp4"
        res_concat = subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(lista_concat),
                "-c",
                "copy",
                str(video_final),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if res_concat.returncode != 0:
            raise RuntimeError(f"ffmpeg concat falló: {res_concat.stderr}")

        srt_final = SALIDA_DIR / "muestra_video_piloto.srt"
        _escribir_srt(duraciones, srt_final)
        print(f"Video generado: {video_final}")
        print(f"Subtítulos generados: {srt_final}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    asyncio.run(main())
