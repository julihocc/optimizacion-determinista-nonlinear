"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 07."""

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
    xv = np.linspace(0.0, 12.5, 200)
    ax.fill([0, 5, 5, 0], [0, 0, 5, 5], color="#66D9EF", alpha=0.25, label="Capacidad [0,5] x [0,5]")
    ax.plot(xv, 12.0 - xv, color="#F92672", linewidth=2.8, label=r"Meta $x_1 + x_2 \geq 12$")
    ax.scatter([5.0], [5.0], color="#A6E22E", s=130, zorder=6, label="Déficit mínimo r* = 2")
    ax.annotate("Brecha = 2", xy=(5.0, 5.0), xytext=(6.2, 7.6), color="#F92672", fontsize=12, fontweight="bold",
                arrowprops={"arrowstyle": "->", "color": "#F92672", "lw": 1.6})
    ax.set_xlim(0.0, 12.5)
    ax.set_ylim(0.0, 12.5)
    ax.set_xlabel(r"$x_1$ (diurnos)", color="#F8F8F2", fontsize=11.5)
    ax.set_ylabel(r"$x_2$ (nocturnos)", color="#F8F8F2", fontsize=11.5)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="upper right", facecolor="#272822", edgecolor="#75715E", fontsize=9.2)
    for text in leg.get_texts():
        text.set_color("#F8F8F2")
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 07 · Soluciones iniciales e infactibilidad",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 4 · Subtemas 4.1, 4.2 y 4.3 · Invitado: Abraham Charnes (1917–1992)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Método de la M-Grande, método de dos fases y cómo diagnosticar cuantitativamente restricciones incompatibles.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Caso práctico: metas mínimas de turnos conflictivas",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>¿Qué ocurre cuando 5 + 5 es menor que 12?</h2>
              <ul class="bullet">
                <li><strong>Meta:</strong> x₁ + x₂ ≥ 12 turnos totales.</li>
                <li><strong>Disponibilidad:</strong> 0 ≤ x₁ ≤ 5 y 0 ≤ x₂ ≤ 5.</li>
                <li><strong>Diagnóstico:</strong> región factible vacía (infactible).</li>
              </ul>
            </div>
            """,
        ),
        "lamina_03": (
            "Abraham Charnes y las variables artificiales",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Variables de ayuda para hallar factibilidad</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Al añadir una variable artificial r ≥ 0 (x₁ + x₂ + r ≥ 12) y penalizarla, el algoritmo busca primero acercarse lo máximo posible al conjunto factible.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Subtema 4.1 · Método de la M-Grande",
            """
            <div class="card" style="padding: 36px 44px; border-left: 5px solid #FD971F;">
              <h2 style="color: #FD971F;">Una sola corrida con penalización M · r</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                Minimizar x₁ + 2x₂ + M·r. Es sencillo en pizarra, pero valores gigantes de M pueden deteriorar la precisión numérica en punto flotante.
              </p>
            </div>
            """,
        ),
        "lamina_05": (
            "Subtema 4.2 · Método de dos fases",
            """
            <div class="grid-2">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">Fase 1</h2>
                <p style="font-size: 23px; color: #CFCFC2;">Minimizar únicamente r (sin usar M). Si r* = 0 existe base factible; si r* &gt; 0 es infactible.</p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Fase 2</h2>
                <p style="font-size: 23px; color: #CFCFC2;">Descartar r y optimizar el costo real partiendo de la base factible hallada.</p>
              </div>
            </div>
            """,
        ),
        "lamina_06": (
            "Subtema 4.3 · Diagnóstico de infactibilidad en SciPy",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Código de estado en HiGHS</h2>
              <pre>res_inf = <span class="fn">linprog</span>([<span class="num">1</span>, <span class="num">2</span>], A_ub=[[<span class="num">-1</span>, <span class="num">-1</span>]], b_ub=[<span class="num">-12</span>], bounds=[(<span class="num">0</span>, <span class="num">5</span>), (<span class="num">0</span>, <span class="num">5</span>)])
<span class="cm"># success = False | status = 2 (Infeasible, HiGHS Status 8)</span></pre>
            </div>
            """,
        ),
        "lamina_07": (
            "Cuantificando el déficit mínimo con Fase 1 y M-Grande",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Resultados verificados en SciPy y Pyomo</h2>
              <ul class="bullet">
                <li><strong>Fase 1:</strong> x = (5, 5), <strong style="color:#F92672;">déficit mínimo r* = 2.00 turnos</strong>.</li>
                <li><strong>M-Grande (M = 1,000):</strong> x = (5, 5, 2), objetivo penalizado = 2,015.00.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_08": (
            "Geometría del vacío de infactibilidad",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Corrección operativa</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #A6E22E;">
                  Al ampliar la disponibilidad diurna a x₁ ≤ 7, el modelo recupera factibilidad: x* = (7, 5), costo = 17.00.
                </p>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Infactibilidad" style="width:100%; max-height:540px;" />
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "Aporte de Abraham Charnes",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Convertir un error en información accionable</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Las variables artificiales permiten explicar exactamente cuánta capacidad falta para volver factible un plan.
              </p>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Practica en 07_soluciones_iniciales_infactibilidad.ipynb</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                Comprueba qué sucede cuando la meta baja a 9 turnos y observa por qué M = 1 falla como penalización en el método de la M-Grande.
              </p>
            </div>
            """,
        ),
    }
