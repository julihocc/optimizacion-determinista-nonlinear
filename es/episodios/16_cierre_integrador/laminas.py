"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 16."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def grafica_miniatura_svg() -> str:
    escenarios = ["Bajo\n(0.85x)", "Base\n(1.00x)", "Alto\n(1.25x)"]
    costos = [597.25, 655.00, 758.75]
    colores = ["#66D9EF", "#A6E22E", "#FD971F"]
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    barras = ax.bar(escenarios, costos, color=colores, width=0.58)
    for b, v in zip(barras, costos):
        ax.text(b.get_x() + b.get_width() / 2, v + 14, f"${v:.2f}", color="#F8F8F2", ha="center", fontsize=12.5, fontweight="bold")
    ax.set_ylim(0, 880)
    ax.set_ylabel("Costo total óptimo (dólares)", color="#F8F8F2", fontsize=11.5)
    ax.set_title("Diseño robusto: plantas {1, 2} abiertas", color="#F8F8F2", fontsize=12.5)
    ax.tick_params(colors="#CFCFC2", labelsize=10.5)
    for spine in ax.spines.values(): spine.set_color("#75715E")
    ax.grid(color="#3E3D32", axis="y", linestyle="--", linewidth=0.7)
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 16 · Cierre integrador de temporada",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Del problema abierto al modelo correcto · NonLinear Academy</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Cómo combinar programación lineal, flujos en redes, programación entera mixta y análisis de escenarios.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Árbol rápido de selección de modelo",
            """
            <div class="grid-3">
              <div class="card" style="border-top: 4px solid #66D9EF;"><h2 style="color:#66D9EF;">Lineal continua</h2><p style="font-size:22px; color:#CFCFC2;">Mezcla, dieta, planeación multiperiodo y precios sombra.</p></div>
              <div class="card" style="border-top: 4px solid #A6E22E;"><h2 style="color:#A6E22E;">Redes puras</h2><p style="font-size:22px; color:#CFCFC2;">Transporte, asignación, camino más corto y flujos enteros automáticos.</p></div>
              <div class="card" style="border-top: 4px solid #F92672;"><h2 style="color:#F92672;">Entera mixta</h2><p style="font-size:22px; color:#CFCFC2;">Costos fijos de apertura, dependencias lógicas y decisiones binarias.</p></div>
            </div>
            """,
        ),
        "lamina_03": (
            "Catorce figuras históricas de la temporada",
            """
            <div class="card" style="padding: 34px 42px;">
              <ul class="bullet">
                <li><strong>Lineal y simplex:</strong> Joseph Fourier, George Stigler, Leonid Kantorovich y George Dantzig.</li>
                <li><strong>Factibilidad y dualidad:</strong> Abraham Charnes, Tjalling Koopmans y John von Neumann.</li>
                <li><strong>Transporte, redes y entera:</strong> Frank Hitchcock, Harold Kuhn, Edsger Dijkstra, Lester Ford, Delbert Fulkerson, Egon Balas y Ailsa Land.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_04": (
            "Cadena de suministro híbrida (3 plantas, 4 regiones)",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>Costos fijos de apertura:</strong> [150, 140, 130] dólares.</li>
                <li><strong>Capacidad por planta:</strong> 65 unidades cada una.</li>
                <li><strong>Demanda base regional:</strong> [30, 25, 20, 25] (total 100).</li>
              </ul>
            </div>
            """,
        ),
        "lamina_05": (
            "Acoplamiento entre variables binarias y flujo en red",
            """
            <div class="card" style="padding: 36px 44px;">
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Minimizar costos fijos más envíos sujeto a cubrir la demanda regional y a la restricción vinculante Σⱼ xᵢⱼ ≤ 65 · yᵢ, con yᵢ ∈ {0, 1} y xᵢⱼ ≥ 0.
              </p>
            </div>
            """,
        ),
        "lamina_06": (
            "Tres escenarios de demanda evaluados en Python",
            """
            <div class="card" style="padding: 36px 44px;">
              <p style="font-size: 25px; color: #CFCFC2;">
                Comparación reproducible usando SciPy (milp), Pyomo (HiGHS), Google OR-Tools (CBC) y representación de arcos activos con NetworkX.
              </p>
            </div>
            """,
        ),
        "lamina_07": (
            "Robustez del diseño óptimo en los tres escenarios",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Plantas abiertas: {{1, 2}}</h2>
                <ul class="bullet">
                  <li><strong>Bajo (0.85x):</strong> 597.25 dólares.</li>
                  <li><strong>Base (1.00x):</strong> 655.00 dólares.</li>
                  <li><strong>Alto (1.25x):</strong> 758.75 dólares.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Escenarios de demanda" style="width:100%; max-height:540px;" />
              </div>
            </div>
            """,
        ),
        "lamina_08": (
            "¿Cuándo cambia la estructura de red?",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #FD971F;">
              <h2 style="color: #FD971F;">Umbral de capacidad en 130 unidades</h2>
              <p style="font-size: 25px; color: #F8F8F2;">Dos plantas suman 130 unidades de capacidad. Al superar ese límite (como en el escenario 1.40x), se vuelve obligatorio abrir la tercera planta.</p>
            </div>
            """,
        ),
        "lamina_09": (
            "Practica en 16_cierre_integrador.ipynb",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Ejercicios finales con solución</h2>
              <p style="font-size: 25px; color: #CFCFC2;">Evalúa el escenario extremo 1.40x y reduce el costo fijo de la planta 0 de 150 a 80 dólares.</p>
            </div>
            """,
        ),
        "lamina_10": (
            "¡Gracias por completar la temporada!",
            """
            <div class="card" style="padding: 40px 46px; border-left: 6px solid #66D9EF;">
              <h2 style="color: #66D9EF;">Optimización determinista al oído · NonLinear Academy</h2>
              <p style="font-size: 26px; line-height: 1.6; color: #F8F8F2;">
                Rigor matemático, código abierto reproducible y criterio práctico en los dieciséis episodios. Todo el material bajo licencia CC BY 4.0 y MIT.
              </p>
            </div>
            """,
        ),
    }
