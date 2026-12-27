"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 06."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def grafica_miniatura_svg() -> str:
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    xv = np.linspace(0.0, 50.0, 300)
    ax.plot(xv, 80.0 - 2.0 * xv, color="#66D9EF", linewidth=2.3, label=r"$2x_1 + x_2 \leq 80$")
    ax.plot(xv, (100.0 - xv) / 2.0, color="#A6E22E", linewidth=2.3, label=r"$x_1 + 2x_2 \leq 100$")
    verts = np.array([[0, 0], [40, 0], [20, 40], [0, 50]])
    ax.fill(verts[:, 0], verts[:, 1], color="#66D9EF", alpha=0.16)
    ax.plot([40, 20], [0, 40], color="#F92672", linewidth=4.2, label=r"Arista óptima ($z^*=1600$)")
    ax.scatter([40, 20], [0, 40], color="#F8F8F2", s=95, zorder=6)
    ax.set_xlim(0.0, 48.0)
    ax.set_ylim(0.0, 55.0)
    ax.set_xlabel(r"$x_1$", color="#F8F8F2", fontsize=12)
    ax.set_ylabel(r"$x_2$", color="#F8F8F2", fontsize=12)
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
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def _grafica_no_acotado_svg() -> str:
    fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    xv = np.linspace(0.0, 12.0, 300)
    ax.plot(xv, xv + 4.0, color="#66D9EF", linewidth=2.3, label=r"$-x_1 + x_2 \leq 4$")
    ax.plot(xv, (xv - 2.0) / 2.0, color="#A6E22E", linewidth=2.3, label=r"$x_1 - 2x_2 \leq 2$")
    t = np.linspace(2.0, 11.0, 50)
    ax.plot(t, t, color="#F92672", linestyle="--", linewidth=3.0, label=r"Rayo $(t, t),\, z = 5t \to \infty$")
    ax.set_xlim(0.0, 12.0)
    ax.set_ylim(0.0, 14.0)
    ax.set_xlabel(r"$x_1$", color="#F8F8F2", fontsize=12)
    ax.set_ylabel(r"$x_2$", color="#F8F8F2", fontsize=12)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="upper left", facecolor="#272822", edgecolor="#75715E", fontsize=9.2)
    for text in leg.get_texts():
        text.set_color("#F8F8F2")
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf_alt = grafica_miniatura_svg()
    graf_unb = _grafica_no_acotado_svg()

    return {
        "lamina_01": (
            "Episodio 06 · Óptimos alternativos, no acotados y software",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 3 (parte 2) · Subtemas 3.7, 3.8 y 3.9 · Invitado: George Dantzig (1914–2005)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Cómo reconocer múltiples soluciones óptimas, diagnosticar modelos no acotados y leer alertas en software.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Tres señales que todo modelador debe dominar",
            """
            <div class="grid-3">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">3.7 Óptimos alternativos</h2>
                <p style="font-size: 22px; color: #CFCFC2;">Arista completa con idéntico valor objetivo.</p>
              </div>
              <div class="card" style="border-top: 4px solid #F92672;">
                <h2 style="color: #F92672;">3.8 No acotado</h2>
                <p style="font-size: 22px; color: #CFCFC2;">Rayo factible donde el objetivo crece sin límite.</p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">3.9 Software</h2>
                <p style="font-size: 22px; color: #CFCFC2;">SciPy, Pyomo con HiGHS y Google OR-Tools.</p>
              </div>
            </div>
            """,
        ),
        "lamina_03": (
            "Señales en el tablero simplex según George Dantzig",
            """
            <div class="grid-2">
              <div class="card" style="border-left: 5px solid #66D9EF;">
                <h2 style="color: #66D9EF;">Costo reducido igual a cero</h2>
                <p style="font-size: 24px; color: #CFCFC2;">Si una variable no básica tiene costo reducido 0 en el óptimo, existe otro vértice con igual ganancia.</p>
              </div>
              <div class="card" style="border-left: 5px solid #F92672;">
                <h2 style="color: #F92672;">Columna sin entradas positivas</h2>
                <p style="font-size: 24px; color: #CFCFC2;">Si la variable entrante solo tiene coeficientes menores o iguales que 0, la solución es no acotada.</p>
              </div>
            </div>
            """,
        ),
        "lamina_04": (
            "Escenario A: arista de soluciones óptimas alternativas",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Max z = 40 x₁ + 20 x₂</h2>
                <ul class="bullet">
                  <li><strong>Vértice (40, 0):</strong> z = 1,600.</li>
                  <li><strong>Vértice (20, 40):</strong> z = 1,600.</li>
                  <li><strong>Segmento completo:</strong> infinito número de soluciones óptimas.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf_alt}" alt="Óptimos alternativos" style="width:100%; max-height:540px;" />
              </div>
            </div>
            """,
        ),
        "lamina_05": (
            "Ventaja práctica de los óptimos alternativos",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Flexibilidad operativa sin perder valor</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Cuando varias combinaciones empatan en el valor óptimo, la decisión final puede priorizar menor riesgo, estabilidad de turnos o criterios ambientales.
              </p>
            </div>
            """,
        ),
        "lamina_06": (
            "Escenario B: problema no acotado por restricción faltante",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Max z = 3 x₁ + 2 x₂</h2>
                <ul class="bullet">
                  <li><strong>Restricciones:</strong> -x₁ + x₂ ≤ 4 y x₁ - 2x₂ ≤ 2.</li>
                  <li><strong>Rayo factible:</strong> x = (t, t) con t ≥ 2 produce z = 5t → ∞.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf_unb}" alt="Problema no acotado" style="width:100%; max-height:540px;" />
              </div>
            </div>
            """,
        ),
        "lamina_07": (
            "Códigos de diagnóstico en SciPy y Google OR-Tools",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Salida real en Python</h2>
              <pre><span class="cm"># SciPy (HiGHS) — Escenario B</span>
success = <span class="kw">False</span>
status  = <span class="num">3</span>  <span class="cm"># HiGHS Status 10: Unbounded</span>

<span class="cm"># Google OR-Tools (GLOP) — Escenario B</span>
estado == pywraplp.Solver.<span class="fn">UNBOUNDED</span>  <span class="cm"># True</span></pre>
            </div>
            """,
        ),
        "lamina_08": (
            "Subtema 3.9 · Comparativa de bibliotecas abiertas",
            """
            <div class="grid-3">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">SciPy + HiGHS</h2>
                <p style="font-size: 22px; color: #CFCFC2;">Formulación matricial rápida y análisis directo en arreglos NumPy.</p>
              </div>
              <div class="card" style="border-top: 4px solid #FD971F;">
                <h2 style="color: #FD971F;">Pyomo + HiGHS</h2>
                <p style="font-size: 22px; color: #CFCFC2;">Modelación algebraica declarativa ideal para índices y escenarios.</p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Google OR-Tools</h2>
                <p style="font-size: 22px; color: #CFCFC2;">Motor industrial con solucionadores lineales, enteros y de redes.</p>
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "Lección de George Dantzig sobre diagnósticos",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Un modelo no acotado revela un supuesto incompleto</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Siempre que el solucionador reporte no acotamiento, revisa si faltó una restricción de presupuesto, capacidad o demanda máxima.
              </p>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Practica en 06_metodo_simplex_casos_especiales.ipynb</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                Agrega una cota de capacidad al Escenario B y modifica el objetivo del Escenario A para romper el empate entre sus dos vértices óptimos.
              </p>
            </div>
            """,
        ),
    }
