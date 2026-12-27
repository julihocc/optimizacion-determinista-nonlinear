"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 14."""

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
    xv = np.linspace(0.0, 5.8, 200)
    ax.plot(xv, 5.5 - xv, color="#66D9EF", linewidth=2.2, label=r"$x_1 + x_2 \leq 5.5$")
    ax.plot(xv, (40.0 - 9.0 * xv) / 5.0, color="#A6E22E", linewidth=2.2, label=r"$9x_1 + 5x_2 \leq 40$")
    ax.plot(xv, 5.0 - xv, color="#F92672", linestyle="--", linewidth=2.8, label=r"Corte válido $x_1 + x_2 \leq 5$")
    for i in range(6):
        for j in range(6):
            if i + j <= 5.5 and 9 * i + 5 * j <= 40:
                ax.scatter([i], [j], color="#F8F8F2", s=55, zorder=4)
    ax.scatter([3.125], [2.375], color="#FD971F", s=135, marker="X", zorder=6, label="LP (3.125, 2.375)")
    ax.scatter([3.0], [2.0], color="#A6E22E", s=135, zorder=6, label="Entero (3, 2), z=23")
    ax.set_xlim(-0.2, 5.6); ax.set_ylim(-0.2, 5.8)
    ax.set_xlabel(r"$x_1$", color="#F8F8F2", fontsize=12); ax.set_ylabel(r"$x_2$", color="#F8F8F2", fontsize=12)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values(): spine.set_color("#75715E")
    ax.grid(color="#3E3D32", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="lower left", facecolor="#272822", edgecolor="#75715E", fontsize=9.0)
    for text in leg.get_texts(): text.set_color("#F8F8F2")
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 14 · Programación entera y planos cortantes",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 9 (parte 1) · Subtemas 9.1 y 9.2 · Invitado: Egon Balas (1922–2019)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Variables binarias, restricciones lógicas y cómo los planos cortantes eliminan vértices fraccionarios.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Por qué la divisibilidad continua no siempre aplica",
            """
            <div class="card" style="padding: 36px 44px;">
              <p style="font-size: 26px; line-height: 1.55; color: #F8F8F2;">
                Aprobar un proyecto, abrir una planta o encender una turbina son decisiones discretas: x ∈ {0, 1}.
              </p>
            </div>
            """,
        ),
        "lamina_03": (
            "Egon Balas y la idea de los planos cortantes",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Esculpir el poliedro sin perder enteros</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Un plano cortante agrega una restricción lineal que descarta el óptimo fraccionario de la relajación continua pero conserva intactos todos los puntos enteros factibles.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Subtema 9.1 · Caso A: selección binaria con dependencia",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>Beneficios:</strong> [14, 12, 9, 11, 7] · <strong>Costos:</strong> [5, 4, 4, 5, 3].</li>
                <li><strong>Presupuesto:</strong> máximo 12 unidades.</li>
                <li><strong>Dependencia lógica:</strong> x₁ ≤ x₀ (no se ejecuta 1 sin 0).</li>
              </ul>
            </div>
            """,
        ),
        "lamina_05": (
            "Solución del Caso A en SciPy, Pyomo y Google OR-Tools",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>SciPy (milp):</strong> proyectos {0, 1, 4} · beneficio = <strong style="color:#A6E22E;">33.0</strong>.</li>
                <li><strong>Pyomo (HiGHS):</strong> proyectos {0, 1, 4} · beneficio = <strong style="color:#A6E22E;">33.0</strong>.</li>
                <li><strong>Google OR-Tools (CBC):</strong> proyectos {0, 1, 4} · beneficio = <strong style="color:#A6E22E;">33.0</strong>.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_06": (
            "Subtema 9.2 · Caso B: brecha entre LP y entero",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Max 5 x₁ + 4 x₂</h2>
              <ul class="bullet">
                <li>x₁ + x₂ ≤ 5.5 y 9 x₁ + 5 x₂ ≤ 40, con x₁, x₂ enteros ≥ 0.</li>
                <li><strong>Relajación LP:</strong> (3.125, 2.375) · z = 25.125.</li>
                <li><strong>Entero exacto:</strong> (3, 2) · z = 23.0.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_07": (
            "Corte válido x₁ + x₂ ≤ 5 eliminando la región fraccionaria",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Geometría del corte</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #F8F8F2;">
                  Como x₁ + x₂ es entero, ser ≤ 5.5 implica ser ≤ 5. El corte elimina (3.125, 2.375) sin tocar ningún punto entero.
                </p>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Planos cortantes" style="width:100%; max-height:540px;" />
              </div>
            </div>
            """,
        ),
        "lamina_08": (
            "Síntesis con Egon Balas",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Cortes + búsqueda en árbol</h2>
              <p style="font-size: 25px; color: #F8F8F2;">Los solucionadores actuales combinan cortes automáticos con ramificación y acotamiento (branch-and-cut).</p>
            </div>
            """,
        ),
        "lamina_09": (
            "Practica en 14_programacion_entera_planos_cortantes.ipynb",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Ejercicios con solución</h2>
              <p style="font-size: 25px; color: #CFCFC2;">Agrega exclusión mutua x₂ + x₃ ≤ 1 y compara la relajación lineal cuando el presupuesto baja a 10.</p>
            </div>
            """,
        ),
        "lamina_10": (
            "Próximo episodio: ramificación y acotamiento con Ailsa Land",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Episodio 15 · Tema 9 (parte 2)</h2>
              <p style="font-size: 25px; color: #F92672;">Localización de centros de acopio y árbol de decisión junto a Ailsa Land (1927–2021).</p>
            </div>
            """,
        ),
    }
