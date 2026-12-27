"""Renderiza un episodio completo de NonLinear Academy a video 1920x1080, miniatura, SRT y ficha YouTube."""

from __future__ import annotations

import asyncio
import base64
import html
import importlib.util
import io
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

from generar_muestra_voces import (
    MAPA_VOCES_PATH,
    _cargar_config_personaje,
    _sintetizar_segmento,
    aplicar_glosario_fonetico,
)

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"

REPO_ROOT = Path(__file__).resolve().parent.parent
GRABACIONES_ROOT = Path(r"E:\Grabaciones\NonLinear Academy\optimizacion-determinista")


def _cargar_modulo_laminas(episodio_dir: Path):
    ruta = episodio_dir / "laminas.py"
    if not ruta.exists():
        return None
    spec = importlib.util.spec_from_file_location(f"laminas_{episodio_dir.name}", ruta)
    if spec is None or spec.loader is None:
        return None
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo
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
    fig = plt.figure(figsize=(8.2, 1.3), dpi=180)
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
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def _grafica_ep01_svg_data_uri() -> str:
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")

    x_vals = np.linspace(0.0, 34.0, 400)
    ax.plot(x_vals, (120.0 - 2.0 * x_vals) / 4.0, color="#66D9EF", linewidth=2.4, label=r"$2x_1 + 4x_2 \leq 120$")
    ax.plot(x_vals, (100.0 - 3.0 * x_vals) / 2.0, color="#A6E22E", linewidth=2.4, label=r"$3x_1 + 2x_2 \leq 100$")
    ax.axvline(28.0, color="#FD971F", linestyle="--", linewidth=2.0, label=r"$x_1 \leq 28$")
    ax.axhline(25.0, color="#AE81FF", linestyle="--", linewidth=2.0, label=r"$x_2 \leq 25$")

    vertices = np.array([[0, 0], [28, 0], [28, 8], [20, 20], [10, 25], [0, 25]])
    ax.fill(vertices[:, 0], vertices[:, 1], color="#66D9EF", alpha=0.18)
    ax.scatter(vertices[:, 0], vertices[:, 1], color="#F8F8F2", s=60, zorder=5)
    ax.scatter([20], [20], color="#F92672", s=140, zorder=6, label=r"Óptimo $(20, 20),\, z^*=2600$")

    ax.annotate(
        "(20, 20)",
        xy=(20, 20),
        xytext=(22.5, 22.8),
        color="#F92672",
        fontsize=12,
        fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": "#F92672", "lw": 1.6},
    )

    ax.set_xlim(0.0, 34.0)
    ax.set_ylim(0.0, 31.0)
    ax.set_xlabel(r"$x_1$ (horas de procesador)", color="#F8F8F2", fontsize=12)
    ax.set_ylabel(r"$x_2$ (horas de acelerador)", color="#F8F8F2", fontsize=12)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="upper right", facecolor="#272822", edgecolor="#75715E", fontsize=9.5)
    for text in leg.get_texts():
        text.set_color("#F8F8F2")

    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def _construir_laminas_ep01() -> dict[str, tuple[str, str]]:
    eq_obj = _ecuacion_a_svg_data_uri(r"\max_{x_1, x_2} \; z = 50 x_1 + 80 x_2", fontsize=28, color="#A6E22E")
    eq_res1 = _ecuacion_a_svg_data_uri(r"2 x_1 + 4 x_2 \leq 120 \quad (\mathrm{presupuesto})", fontsize=24, color="#66D9EF")
    eq_res2 = _ecuacion_a_svg_data_uri(r"3 x_1 + 2 x_2 \leq 100 \quad (\mathrm{energ\acute{i}a})", fontsize=24, color="#66D9EF")
    eq_res3 = _ecuacion_a_svg_data_uri(r"0 \leq x_1 \leq 28, \quad 0 \leq x_2 \leq 25", fontsize=24, color="#FD971F")
    graf_ep01 = _grafica_ep01_svg_data_uri()

    return {
        "lamina_01": (
            "Episodio 01 · ¿Qué es optimizar de verdad?",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Optimización determinista al oído · NonLinear Academy</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                De una pregunta en lenguaje cotidiano al modelo matemático riguroso y su código reproducible en Python.
              </p>
            </div>
            <div class="grid-3">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">Doctora Rebeca Guber</h2>
                <p style="font-size: 22px; color: #CFCFC2; line-height: 1.45;">
                  Mentora histórica (Argentina, 1926–2020). Conduce el diálogo y conecta teoría clásica con cómputo actual.
                </p>
              </div>
              <div class="card" style="border-top: 4px solid #FD971F;">
                <h2 style="color: #FD971F;">Valeria</h2>
                <p style="font-size: 22px; color: #CFCFC2; line-height: 1.45;">
                  Perfil matemático y geométrico. Cuestiona supuestos, convexidad, vértices y holguras.
                </p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Mateo</h2>
                <p style="font-size: 22px; color: #CFCFC2; line-height: 1.45;">
                  Perfil computacional. Traduce el modelo a Python con SciPy, Pyomo, Google OR-Tools y NetworkX.
                </p>
              </div>
            </div>
            """,
        ),
        "lamina_02": (
            "¿Qué es optimizar de verdad?",
            """
            <div class="grid-2">
              <div class="card" style="border-left: 5px solid #FD971F;">
                <h2 style="color: #FD971F;">Intuición informal</h2>
                <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                  Probar valores al tanteo o gastar todo en la opción que rinde más por hora sin mirar los límites cruzados.
                </p>
              </div>
              <div class="card" style="border-left: 5px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Optimización determinista</h2>
                <p style="font-size: 25px; line-height: 1.55; color: #F8F8F2;">
                  Elegir la mejor decisión cuantificable respetando simultáneamente todas las restricciones del sistema, con garantía matemática de optimalidad.
                </p>
              </div>
            </div>
            """,
        ),
        "lamina_03": (
            "De Clementina al cómputo reproducible actual",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #66D9EF;">
              <h2>Lección histórica de la computación científica en América Latina</h2>
              <p style="font-size: 26px; line-height: 1.6; color: #F8F8F2;">
                En los años sesenta, alrededor de la computadora Clementina en Buenos Aires, cada hora de cálculo era un recurso escaso.
                La regla sigue vigente hoy: sin una formulación matemática clara de decisiones, objetivo y restricciones, el software más veloz no puede rescatar un mal modelo.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Caso práctico: cómputo en la nube para un laboratorio abierto",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Recursos y rendimiento</h2>
                <ul class="bullet">
                  <li><strong>Procesador estándar (x₁):</strong> 50 tareas/hora · 2 dólares/hora · 3 unidades de energía/hora.</li>
                  <li><strong>Acelerador gráfico (x₂):</strong> 80 tareas/hora · 4 dólares/hora · 2 unidades de energía/hora.</li>
                </ul>
              </div>
              <div class="card">
                <h2>Límites semanales del sistema</h2>
                <ul class="bullet">
                  <li><strong>Presupuesto máximo:</strong> 120 dólares por semana.</li>
                  <li><strong>Energía compartida:</strong> 100 unidades por semana.</li>
                  <li><strong>Colas de servicio:</strong> hasta 28 horas de procesador y 25 horas de acelerador.</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_05": (
            "Contrato mínimo de notación matemática",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Cinco elementos obligatorios</h2>
                <ul class="bullet">
                  <li><strong>1. Conjuntos e índices:</strong> tipo de instancia i en {{1, 2}}.</li>
                  <li><strong>2. Parámetros:</strong> rendimientos, costos, consumo y cotas.</li>
                  <li><strong>3. Variables de decisión:</strong> x₁, x₂ mayores o iguales que 0.</li>
                  <li><strong>4. Función objetivo:</strong> maximizar tareas semanales.</li>
                  <li><strong>5. Restricciones:</strong> presupuesto, energía y colas.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; flex-direction:column; gap:14px;">
                <img src="{eq_obj}" alt="Objetivo" style="width:100%;" />
                <img src="{eq_res1}" alt="Presupuesto" style="width:100%;" />
                <img src="{eq_res2}" alt="Energía" style="width:100%;" />
                <img src="{eq_res3}" alt="Cotas" style="width:100%;" />
              </div>
            </div>
            """,
        ),
        "lamina_06": (
            "Geometría del poliedro factible y vértice óptimo",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Teorema fundamental en el plano</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #CFCFC2; margin-bottom: 18px;">
                  La intersección de las desigualdades lineales forma un poliedro convexo y acotado con seis vértices.
                </p>
                <p style="font-size: 24px; line-height: 1.55; color: #F92672; font-weight: 700;">
                  Cruce activo de presupuesto y energía:<br/>
                  x₁* = 20 horas · x₂* = 20 horas<br/>
                  z* = 2,600 tareas por semana
                </p>
              </div>
              <div class="card" style="display:flex; justify-content:center; align-items:center;">
                <img src="{graf_ep01}" alt="Región factible del laboratorio" style="width:100%; max-height:560px;" />
              </div>
            </div>
            """,
        ),
        "lamina_07": (
            "Implementación en Python con SciPy y motor HiGHS",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Código en Google Colab</h2>
                <pre><span class="kw">import</span> numpy <span class="kw">as</span> np
<span class="kw">from</span> scipy.optimize <span class="kw">import</span> <span class="fn">linprog</span>

c = [<span class="num">-50</span>, <span class="num">-80</span>]  <span class="cm"># minimizar -z</span>
A = [[<span class="num">2</span>, <span class="num">4</span>], [<span class="num">3</span>, <span class="num">2</span>]]
b = [<span class="num">120</span>, <span class="num">100</span>]
bounds = [(<span class="num">0</span>, <span class="num">28</span>), (<span class="num">0</span>, <span class="num">25</span>)]

res = <span class="fn">linprog</span>(c, A_ub=A, b_ub=b, bounds=bounds, method=<span class="str">"highs"</span>)</pre>
              </div>
              <div class="card">
                <h2>Salida del solucionador</h2>
                <pre><span class="cm"># Estado: Optimalidad alcanzada</span>
x1* = <span class="num">20.00</span> horas (procesador)
x2* = <span class="num">20.00</span> horas (acelerador)
z*  = <span class="num">2600.00</span> tareas/semana</pre>
              </div>
            </div>
            """,
        ),
        "lamina_08": (
            "Ecosistema abierto: SciPy, Pyomo, Google OR-Tools y NetworkX",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Pyomo con HiGHS y Google OR-Tools</h2>
                <pre><span class="cm"># Pyomo (declarativo)</span>
modelo.obj = pyo.<span class="fn">Objective</span>(
    expr=<span class="num">50</span>*modelo.x1 + <span class="num">80</span>*modelo.x2,
    sense=pyo.maximize
)
pyo.<span class="fn">SolverFactory</span>(<span class="str">"appsi_highs"</span>).<span class="fn">solve</span>(modelo)

<span class="cm"># Google OR-Tools (GLOP)</span>
solver = pywraplp.Solver.<span class="fn">CreateSolver</span>(<span class="str">"GLOP"</span>)</pre>
              </div>
              <div class="card">
                <h2>Consistencia verificada</h2>
                <ul class="bullet">
                  <li><strong>SciPy (HiGHS):</strong> (20.00, 20.00) · z* = 2600.00</li>
                  <li><strong>Pyomo (HiGHS):</strong> (20.00, 20.00) · z* = 2600.00</li>
                  <li><strong>Google OR-Tools (GLOP):</strong> (20.00, 20.00) · z* = 2600.00</li>
                  <li><strong>NetworkX:</strong> listo para grafos y flujos en redes.</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "Interpretación de holguras y cuellos de botella",
            """
            <div class="grid-2">
              <div class="card" style="border-left: 5px solid #F92672;">
                <h2 style="color: #F92672;">Restricciones activas (holgura = 0)</h2>
                <ul class="bullet">
                  <li><strong>Presupuesto:</strong> 2(20) + 4(20) = 120 dólares (holgura: 0).</li>
                  <li><strong>Energía:</strong> 3(20) + 2(20) = 100 unidades (holgura: 0).</li>
                </ul>
              </div>
              <div class="card" style="border-left: 5px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Capacidad disponible (holgura &gt; 0)</h2>
                <ul class="bullet">
                  <li><strong>Cola de procesador:</strong> 28 - 20 = 8 horas libres.</li>
                  <li><strong>Cola de acelerador:</strong> 25 - 20 = 5 horas libres.</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_10": (
            "Mapa de los dieciséis episodios y cuaderno en Google Colab",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Invitados de la temporada</h2>
                <ul class="bullet">
                  <li><strong>Lineal y simplex:</strong> Joseph Fourier, George Stigler, Leonid Kantorovich, George Dantzig.</li>
                  <li><strong>Sensibilidad y dualidad:</strong> Abraham Charnes, Tjalling Koopmans, John von Neumann.</li>
                  <li><strong>Transporte, redes y entera:</strong> Frank Hitchcock, Harold Kuhn, Edsger Dijkstra, Lester Ford, Delbert Fulkerson, Egon Balas y Ailsa Land.</li>
                </ul>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Siguiente paso en tu cuaderno</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #F8F8F2;">
                  Abre el cuaderno <strong>01_que_es_optimizar.ipynb</strong> en Google Colab y resuelve los dos ejercicios cortos con solución sobre presupuesto y demanda mínima.
                </p>
              </div>
            </div>
            """,
        ),
    }


def _envolver_html(cfg: dict, titulo_escena: str, cuerpo_html: str) -> str:
    nombre = html.escape(cfg["nombre_completo"])
    rol_texto = cfg.get("rol") or f"Participación histórica ({cfg.get('fechas', '')})"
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
  .speaker {{ display: flex; align-items: center; gap: 18px; }}
  .dot {{
    width: 18px; height: 18px; border-radius: 50%;
    background: {color}; box-shadow: 0 0 14px {color};
  }}
  .speaker-name {{ font-size: 28px; font-weight: 700; color: {color}; }}
  .speaker-role {{ font-size: 22px; color: #CFCFC2; margin-left: 8px; }}
  .brand {{ font-size: 22px; color: #75715E; letter-spacing: 0.6px; }}
  .main {{
    flex: 1;
    padding: 48px 72px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 30px;
  }}
  h1 {{
    font-size: 44px;
    font-weight: 700;
    color: #F8F8F2;
    border-left: 6px solid {color};
    padding-left: 22px;
  }}
  .grid-2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 36px; align-items: center; }}
  .grid-3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 28px; }}
  .card {{
    background: #1E1F1C;
    border: 1px solid #3E3D32;
    border-radius: 14px;
    padding: 30px 34px;
  }}
  .card h2 {{ font-size: 27px; color: #66D9EF; margin-bottom: 16px; }}
  ul.bullet {{ list-style: none; display: flex; flex-direction: column; gap: 16px; }}
  ul.bullet li {{ font-size: 23px; line-height: 1.48; color: #CFCFC2; }}
  ul.bullet li strong {{ color: #F8F8F2; }}
  pre {{
    font-family: "Cascadia Code", "Consolas", monospace;
    font-size: 22px;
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


def _html_miniatura(guion: dict, graf_svg: str) -> str:
    titulo = html.escape(guion["titulo"])
    subtitulo = html.escape(guion["subtitulo"])
    invitado = guion.get("invitado")
    if invitado:
        participantes = f"Con la Doctora Rebeca Guber, {html.escape(invitado)}, Valeria y Mateo"
    else:
        participantes = "Con la Doctora Rebeca Guber, Valeria y Mateo"
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1280px;
    height: 720px;
    background: #272822;
    color: #F8F8F2;
    font-family: "Segoe UI", system-ui, sans-serif;
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    padding: 54px;
    gap: 36px;
    align-items: center;
    border-top: 10px solid #66D9EF;
  }}
  .badge {{
    display: inline-block;
    background: #1E1F1C;
    border: 2px solid #A6E22E;
    color: #A6E22E;
    font-size: 24px;
    font-weight: 700;
    padding: 10px 20px;
    border-radius: 10px;
    margin-bottom: 24px;
  }}
  h1 {{ font-size: 54px; line-height: 1.14; color: #F8F8F2; margin-bottom: 22px; }}
  .sub {{ font-size: 28px; color: #66D9EF; font-weight: 600; margin-bottom: 24px; }}
  .tools {{ font-size: 23px; color: #FD971F; font-weight: 600; }}
  .panel {{
    background: #1E1F1C;
    border: 2px solid #3E3D32;
    border-radius: 16px;
    padding: 20px;
    display: flex;
    justify-content: center;
    align-items: center;
  }}
</style>
</head>
<body>
  <div>
    <div class="badge">NonLinear Academy · {subtitulo}</div>
    <h1>{titulo}</h1>
    <div class="sub">{participantes}</div>
    <div class="tools">Python · SciPy · Pyomo · HiGHS · Google OR-Tools</div>
  </div>
  <div class="panel">
    <img src="{graf_svg}" alt="Poliedro óptimo" style="width:100%;" />
  </div>
</body>
</html>"""


def _capturar_png_edge(
    edge_path: Path, html_path: Path, png_path: Path, perfil_dir: Path, width: int, height: int
) -> None:
    cmd = [
        str(edge_path),
        "--headless=new",
        "--disable-gpu",
        "--no-first-run",
        f"--window-size={width},{height}",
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


def _formato_capitulo(segundos: float) -> str:
    total_seg = int(round(segundos))
    minutos, segs = divmod(total_seg, 60)
    return f"{minutos:02d}:{segs:02d}"


def _escribir_srt_y_capitulos(
    guion: dict, duraciones: list[float], srt_path: Path
) -> list[tuple[str, str]]:
    lineas_srt: list[str] = []
    titulos_bloque = {b["id"]: b["titulo"] for b in guion["bloques"]}
    capitulos: list[tuple[str, str]] = []
    bloques_vistos: set[str] = set()

    acumulado = 0.0
    for idx, (parlamento, dur) in enumerate(zip(guion["parlamentos"], duraciones), start=1):
        bloque_id = parlamento["bloque"]
        if bloque_id not in bloques_vistos:
            bloques_vistos.add(bloque_id)
            capitulos.append((_formato_capitulo(acumulado), titulos_bloque[bloque_id]))

        inicio = acumulado
        fin = acumulado + dur
        lineas_srt.append(
            f"{idx}\n{_formato_srt(inicio)} --> {_formato_srt(fin)}\n{parlamento['texto']}\n"
        )
        acumulado += dur + 0.5

    srt_path.write_text("\n".join(lineas_srt), encoding="utf-8")
    return capitulos


def _escribir_ficha_youtube(
    guion: dict, capitulos: list[tuple[str, str]], youtube_path: Path
) -> None:
    slug = guion["slug"]
    cap_md = "\n".join(f"{marca} {titulo}" for marca, titulo in capitulos)
    etiquetas_md = ", ".join(guion["etiquetas"])
    invitado = guion.get("invitado")
    extra_invitado = f", con la participación histórica de {invitado}" if invitado else ""
    contenido = f"""# Ficha de YouTube — {guion['titulo']}

## Título sugerido

Episodio {guion['episodio']:02d}: {guion['titulo']} | Optimización determinista al oído

## Descripción

{guion['descripcion_corta']}

En este episodio participan la Doctora Rebeca Guber (mentora histórica, Argentina, 1926-2020){extra_invitado}, Valeria (enfoque matemático) y Mateo (enfoque computacional).

Cuaderno ejecutable en Google Colab y código fuente abierto en GitHub:
https://github.com/julihocc/optimizacion-determinista-nonlinear/tree/main/es/episodios/{slug}

## Capítulos

{cap_md}

## Licencia

Creative Commons - Atribución 4.0 Internacional (CC BY 4.0).

## Etiquetas

{etiquetas_md}
"""
    youtube_path.write_text(contenido, encoding="utf-8")


async def main(episodio_rel: str) -> None:
    episodio_dir = (REPO_ROOT / episodio_rel).resolve()
    guion_path = episodio_dir / "guion.json"
    guion = json.loads(guion_path.read_text(encoding="utf-8"))
    slug = guion["slug"]

    mapa = json.loads(MAPA_VOCES_PATH.read_text(encoding="utf-8"))
    glosario = mapa.get("glosario_fonetico_base", {})
    edge_path = _encontrar_edge()

    salida_dir = GRABACIONES_ROOT / slug
    salida_dir.mkdir(parents=True, exist_ok=True)
    modulo_laminas = _cargar_modulo_laminas(episodio_dir)
    if modulo_laminas is not None:
        laminas = modulo_laminas.construir_laminas()
        graf_mini = modulo_laminas.grafica_miniatura_svg()
    else:
        laminas = _construir_laminas_ep01()
        graf_mini = _grafica_ep01_svg_data_uri()

    tmp_dir = Path(tempfile.mkdtemp(prefix=f"nl_{slug}_"))
    try:
        html_dir = tmp_dir / "html"
        png_dir = tmp_dir / "png"
        audio_dir = tmp_dir / "audio"
        clip_dir = tmp_dir / "clips"
        perfil_dir = tmp_dir / "edge_profile"
        for d in (html_dir, png_dir, audio_dir, clip_dir, perfil_dir):
            d.mkdir(parents=True, exist_ok=True)

        # Miniatura 1280x720
        mini_html = html_dir / "miniatura.html"
        mini_html.write_text(_html_miniatura(guion, graf_mini), encoding="utf-8")
        mini_png = salida_dir / f"{slug}-miniatura.png"
        _capturar_png_edge(edge_path, mini_html, mini_png, perfil_dir, 1280, 720)

        # Láminas HTML y PNGs 1920x1080 por parlamento
        pngs: list[Path] = []
        cache_pngs: dict[tuple[str, str], Path] = {}
        for idx, p in enumerate(guion["parlamentos"], start=1):
            hablante = p["hablante"]
            lamina_id = p["lamina"]
            llave = (hablante, lamina_id)
            if llave not in cache_pngs:
                cfg = _cargar_config_personaje(mapa, hablante)
                titulo_lam, cuerpo_lam = laminas[lamina_id]
                h_path = html_dir / f"lam_{hablante}_{lamina_id}.html"
                p_path = png_dir / f"lam_{hablante}_{lamina_id}.png"
                h_path.write_text(_envolver_html(cfg, titulo_lam, cuerpo_lam), encoding="utf-8")
                _capturar_png_edge(edge_path, h_path, p_path, perfil_dir, 1920, 1080)
                cache_pngs[llave] = p_path
            pngs.append(cache_pngs[llave])

        # Síntesis de audio con edge-tts
        semaforo = asyncio.Semaphore(int(mapa["politica_voces"]["concurrencia_maxima"]))
        reintentos = int(mapa["politica_voces"]["reintentos_por_segmento"])
        audios: list[Path] = []
        tareas = []
        for idx, p in enumerate(guion["parlamentos"], start=1):
            cfg = _cargar_config_personaje(mapa, p["hablante"])
            audio_path = audio_dir / f"seg_{idx:03d}_{p['hablante']}.mp3"
            audios.append(audio_path)
            tareas.append(
                _sintetizar_segmento(
                    semaforo=semaforo,
                    texto=aplicar_glosario_fonetico(p["texto"], glosario),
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
            clip_path = clip_dir / f"clip_{idx:03d}.mp4"
            _renderizar_escena(png_path, audio_path, dur, clip_path)
            clips.append(clip_path)

        lista_concat = tmp_dir / "concat.txt"
        lista_concat.write_text(
            "\n".join(f"file '{c.as_posix()}'" for c in clips),
            encoding="utf-8",
        )
        video_final = salida_dir / f"{slug}.mp4"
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

        srt_final = salida_dir / f"{slug}.srt"
        capitulos = _escribir_srt_y_capitulos(guion, duraciones, srt_final)

        youtube_final = salida_dir / f"{slug}-youtube.md"
        _escribir_ficha_youtube(guion, capitulos, youtube_final)

        print(f"Video: {video_final}")
        print(f"Miniatura: {mini_png}")
        print(f"Subtítulos: {srt_final}")
        print(f"Ficha YouTube: {youtube_final}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else r"es\episodios\01_que_es_optimizar"
    asyncio.run(main(arg))
