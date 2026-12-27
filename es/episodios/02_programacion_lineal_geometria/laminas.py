"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 02."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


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


def grafica_miniatura_svg() -> str:
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")

    x_vals = np.linspace(0.0, 95.0, 400)
    ax.plot(x_vals, 100.0 - x_vals, color="#66D9EF", linewidth=2.4, label=r"$x_1 + x_2 \geq 100$")
    ax.plot(x_vals, (180.0 - x_vals) / 3.0, color="#A6E22E", linewidth=2.4, label=r"$x_1 + 3x_2 \geq 180$")
    ax.axvline(80.0, color="#FD971F", linestyle="--", linewidth=2.0, label=r"$x_1 \leq 80$")
    ax.axhline(70.0, color="#AE81FF", linestyle="--", linewidth=2.0, label=r"$x_2 \leq 70$")
    ax.plot(x_vals, (4800.0 - 40.0 * x_vals) / 60.0, color="#F92672", linestyle=":", linewidth=2.2, label=r"$40x_1 + 60x_2 = 4800$")

    vertices = np.array([[60.0, 40.0], [80.0, 100.0 / 3.0], [80.0, 70.0], [30.0, 70.0]])
    ax.fill(vertices[:, 0], vertices[:, 1], color="#66D9EF", alpha=0.20)
    ax.scatter(vertices[:, 0], vertices[:, 1], color="#F8F8F2", s=65, zorder=5)
    ax.scatter([60.0], [40.0], color="#F92672", s=140, zorder=6, label=r"Óptimo $(60, 40)$")

    ax.annotate(
        "(60, 40)",
        xy=(60.0, 40.0),
        xytext=(42.0, 22.0),
        color="#F92672",
        fontsize=12,
        fontweight="bold",
        arrowprops={"arrowstyle": "->", "color": "#F92672", "lw": 1.6},
    )

    ax.set_xlim(0.0, 90.0)
    ax.set_ylim(0.0, 82.0)
    ax.set_xlabel(r"$x_1$ (megavatios-hora solares)", color="#F8F8F2", fontsize=11.5)
    ax.set_ylabel(r"$x_2$ (megavatios-hora eólicos)", color="#F8F8F2", fontsize=11.5)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="lower left", facecolor="#272822", edgecolor="#75715E", fontsize=9.0)
    for text in leg.get_texts():
        text.set_color("#F8F8F2")

    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    eq_obj = _ecuacion_a_svg_data_uri(r"\min_{x_1, x_2} \; z = 40 x_1 + 60 x_2", fontsize=28, color="#A6E22E")
    eq_res1 = _ecuacion_a_svg_data_uri(r"x_1 + x_2 \geq 100 \quad (\mathrm{demanda\ m\acute{i}nima})", fontsize=23, color="#66D9EF")
    eq_res2 = _ecuacion_a_svg_data_uri(r"x_1 + 3 x_2 \geq 180 \quad (\mathrm{respaldo\ nocturno})", fontsize=23, color="#66D9EF")
    eq_res3 = _ecuacion_a_svg_data_uri(r"0 \leq x_1 \leq 80, \quad 0 \leq x_2 \leq 70", fontsize=23, color="#FD971F")
    graf = grafica_miniatura_svg()

    return {
        "lamina_01": (
            "Episodio 02 · El problema de programación lineal y su geometría",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 1 · Subtemas 1.1, 1.2 y 1.3 · Invitado: Joseph Fourier (1768–1830)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                De los sistemas de desigualdades lineales del siglo diecinueve al despacho energético en Python.
              </p>
            </div>
            <div class="grid-3">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">1.1 Estructura lineal</h2>
                <p style="font-size: 22px; color: #CFCFC2;">Proporcionalidad, aditividad y divisibilidad continua.</p>
              </div>
              <div class="card" style="border-top: 4px solid #FD971F;">
                <h2 style="color: #FD971F;">1.2 Elementos del modelo</h2>
                <p style="font-size: 22px; color: #CFCFC2;">Variables de decisión, restricciones y función objetivo.</p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">1.3 Solución gráfica</h2>
                <p style="font-size: 22px; color: #CFCFC2;">Semiplanos, poliedro convexo, vértices y rectas de nivel.</p>
              </div>
            </div>
            """,
        ),
        "lamina_02": (
            "Caso práctico: despacho diario de energía renovable",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Fuentes y costos de generación</h2>
                <ul class="bullet">
                  <li><strong>Energía solar (x₁):</strong> 40 dólares por megavatio-hora · máximo 80 al día.</li>
                  <li><strong>Energía eólica (x₂):</strong> 60 dólares por megavatio-hora · máximo 70 al día.</li>
                </ul>
              </div>
              <div class="card">
                <h2>Requisitos operativos</h2>
                <ul class="bullet">
                  <li><strong>Demanda mínima diaria:</strong> al menos 100 megavatios-hora combinados.</li>
                  <li><strong>Respaldo nocturno ponderado:</strong> x₁ + 3 x₂ mayor o igual que 180.</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_03": (
            "Joseph Fourier y la geometría de desigualdades lineales",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Década de 1820 · Proyección y semiplanos</h2>
              <p style="font-size: 26px; line-height: 1.6; color: #F8F8F2;">
                Cada desigualdad lineal divide el plano en dos mitades. Al intersecar varios semiplanos cerrados se obtiene un poliedro convexo delimitado por aristas y vértices.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Subtema 1.1 · Hipótesis de linealidad",
            """
            <div class="grid-3">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">Proporcionalidad</h2>
                <p style="font-size: 22px; color: #CFCFC2; line-height: 1.45;">Duplicar la generación solar duplica su costo y su aporte energético.</p>
              </div>
              <div class="card" style="border-top: 4px solid #FD971F;">
                <h2 style="color: #FD971F;">Aditividad</h2>
                <p style="font-size: 22px; color: #CFCFC2; line-height: 1.45;">El costo total es la suma directa de solar más eólica, sin términos cruzados.</p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Divisibilidad</h2>
                <p style="font-size: 22px; color: #CFCFC2; line-height: 1.45;">Las variables toman valores reales continuos dentro de sus cotas.</p>
              </div>
            </div>
            """,
        ),
        "lamina_05": (
            "Subtema 1.2 · Formulación matemática formal",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Modelo del despacho</h2>
                <ul class="bullet">
                  <li><strong>Variables:</strong> x₁ (solar) y x₂ (eólica), no negativas.</li>
                  <li><strong>Objetivo:</strong> minimizar el costo diario total.</li>
                  <li><strong>Restricciones:</strong> demanda mínima, respaldo nocturno y capacidades máximas.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; flex-direction:column; gap:14px;">
                <img src="{eq_obj}" alt="Objetivo" style="width:100%;" />
                <img src="{eq_res1}" alt="Demanda" style="width:100%;" />
                <img src="{eq_res2}" alt="Respaldo" style="width:100%;" />
                <img src="{eq_res3}" alt="Capacidades" style="width:100%;" />
              </div>
            </div>
            """,
        ),
        "lamina_06": (
            "Subtema 1.3 · Solución gráfica y curvas de nivel",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Poliedro factible en dos variables</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #CFCFC2; margin-bottom: 18px;">
                  La recta de nivel 40x₁ + 60x₂ desciende hasta tocar el último punto dentro del poliedro convexo.
                </p>
                <p style="font-size: 25px; line-height: 1.55; color: #F92672; font-weight: 700;">
                  Vértice óptimo: (60, 40)<br/>
                  Costo mínimo: 4,800 dólares/día
                </p>
              </div>
              <div class="card" style="display:flex; justify-content:center; align-items:center;">
                <img src="{graf}" alt="Poliedro renovable" style="width:100%; max-height:560px;" />
              </div>
            </div>
            """,
        ),
        "lamina_07": (
            "Evaluación de los cuatro vértices del poliedro",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Comparación directa en puntos extremos</h2>
              <ul class="bullet">
                <li><strong>Vértice (60, 40):</strong> 40(60) + 60(40) = <strong style="color:#A6E22E;">4,800 dólares</strong> (óptimo global).</li>
                <li><strong>Vértice (80, 33.33):</strong> 40(80) + 60(100/3) = 5,200 dólares.</li>
                <li><strong>Vértice (30, 70):</strong> 40(30) + 60(70) = 5,400 dólares.</li>
                <li><strong>Vértice (80, 70):</strong> 40(80) + 60(70) = 7,400 dólares.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_08": (
            "Conversión de desigualdades en SciPy (linprog)",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Regla de signo en SciPy</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #CFCFC2;">
                  La función linprog recibe restricciones de tipo menor o igual que. Multiplicar por menos uno transforma restricciones de tipo mayor o igual que sin alterar el conjunto factible.
                </p>
              </div>
              <div class="card">
                <h2>Código en Python</h2>
                <pre><span class="kw">from</span> scipy.optimize <span class="kw">import</span> <span class="fn">linprog</span>

c = [<span class="num">40</span>, <span class="num">60</span>]
A_ub = [[<span class="num">-1</span>, <span class="num">-1</span>], [<span class="num">-1</span>, <span class="num">-3</span>]]
b_ub = [<span class="num">-100</span>, <span class="num">-180</span>]
bounds = [(<span class="num">0</span>, <span class="num">80</span>), (<span class="num">0</span>, <span class="num">70</span>)]

res = <span class="fn">linprog</span>(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method=<span class="str">"highs"</span>)</pre>
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "Verificación en Pyomo y lectura de holguras",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Pyomo con HiGHS</h2>
                <pre>modelo.demanda = pyo.<span class="fn">Constraint</span>(
    expr=modelo.x1 + modelo.x2 &gt;= <span class="num">100</span>
)
modelo.respaldo = pyo.<span class="fn">Constraint</span>(
    expr=modelo.x1 + <span class="num">3</span>*modelo.x2 &gt;= <span class="num">180</span>
)
<span class="cm"># Resultado: x1*=60, x2*=40, z*=4800</span></pre>
              </div>
              <div class="card">
                <h2>Excedentes y holguras</h2>
                <ul class="bullet">
                  <li><strong>Demanda mínima:</strong> excedente 0 (activa).</li>
                  <li><strong>Respaldo nocturno:</strong> excedente 0 (activa).</li>
                  <li><strong>Capacidad solar:</strong> 20 megavatios-hora libres.</li>
                  <li><strong>Capacidad eólica:</strong> 30 megavatios-hora libres.</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="grid-2">
              <div class="card" style="border-left: 5px solid #AE81FF;">
                <h2 style="color: #AE81FF;">Puente histórico</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #F8F8F2;">
                  La geometría de semiplanos de Joseph Fourier explica por qué un cambio en los costos relativos puede desplazar la solución hacia otro vértice del poliedro.
                </p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Practica en el cuaderno</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #CFCFC2;">
                  Abre <strong>02_programacion_lineal_geometria.ipynb</strong> y prueba qué ocurre si el costo eólico sube a 90 dólares o si la demanda mínima sube a 130 megavatios-hora.
                </p>
              </div>
            </div>
            """,
        ),
    }
