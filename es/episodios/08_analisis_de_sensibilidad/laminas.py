"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 08."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def grafica_miniatura_svg() -> str:
    xv = np.linspace(0.0, 50.0, 200)
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    ax.axvline(40.0, linestyle="--", color="#A6E22E", linewidth=2.0, label=r"$x_1 \leq 40$ (precio 0)")
    ax.axhline(60.0, linestyle="--", color="#FD971F", linewidth=2.0, label=r"$2x_2 \leq 120$ (precio 15)")
    ax.plot(xv, (180.0 - 3.0 * xv) / 2.0, color="#66D9EF", linewidth=2.4, label=r"$3x_1 + 2x_2 = 180$")
    ax.plot(xv, (190.0 - 3.0 * xv) / 2.0, color="#F92672", linestyle=":", linewidth=2.5, label=r"$3x_1 + 2x_2 = 190$")
    ax.scatter([20.0], [60.0], color="#66D9EF", s=110, zorder=6)
    ax.scatter([23.33], [60.0], color="#F92672", s=120, zorder=6)
    ax.set_xlim(0.0, 48.0)
    ax.set_ylim(0.0, 72.0)
    ax.set_xlabel(r"$x_1$", color="#F8F8F2", fontsize=12)
    ax.set_ylabel(r"$x_2$", color="#F8F8F2", fontsize=12)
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
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 08 · Análisis de sensibilidad y precios sombra",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 5 · Subtemas 5.1 al 5.6 · Invitado: Tjalling Koopmans (1910–1985)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Rangos de optimalidad, costos reducidos, rangos de lado derecho, precios sombra y signos duales.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Las preguntas clave después de obtener el óptimo",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Cambios en la función objetivo</h2>
                <p style="font-size: 24px; color: #CFCFC2;">¿Cuánto puede variar el margen antes de que cambie la mezcla óptima?</p>
              </div>
              <div class="card">
                <h2>Cambios en las capacidades</h2>
                <p style="font-size: 24px; color: #CFCFC2;">¿Cuánto vale cada unidad adicional de un recurso restringido?</p>
              </div>
            </div>
            """,
        ),
        "lamina_03": (
            "Tjalling Koopmans y los precios implícitos internos",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">El valor marginal de cada restricción</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                El precio sombra cuantifica el cambio exacto en la función objetivo por cada unidad extra de recurso dentro del rango donde la base óptima permanece vigente.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Subtemas 5.2, 5.3 y 5.4 · Rangos y costos reducidos",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>Rango en objetivo:</strong> mantiene fijo el vértice óptimo actual.</li>
                <li><strong>Costo reducido:</strong> cuánto debería mejorar una variable en cero para convenir.</li>
                <li><strong>Rango en lado derecho:</strong> intervalo donde el precio sombra sigue siendo constante.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_05": (
            "Subtemas 5.5 y 5.6 · Signos de los precios duales",
            """
            <div class="grid-2">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">Restricción con holgura &gt; 0</h2>
                <p style="font-size: 24px; color: #CFCFC2;">Su precio sombra siempre vale cero: el recurso sobra.</p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Restricción activa en maximización</h2>
                <p style="font-size: 24px; color: #CFCFC2;">Relajar un ≤ nunca reduce el óptimo: precio sombra ≥ 0.</p>
              </div>
            </div>
            """,
        ),
        "lamina_06": (
            "Micro-red eléctrica: modelo y óptimo base",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Max 30 x₁ + 50 x₂</h2>
              <ul class="bullet">
                <li><strong>Planta 1:</strong> x₁ ≤ 40 (holgura = 20).</li>
                <li><strong>Planta 2:</strong> 2 x₂ ≤ 120 (activa).</li>
                <li><strong>Red compartida:</strong> 3 x₁ + 2 x₂ ≤ 180 (activa).</li>
                <li><strong>Óptimo:</strong> x* = (20, 60) · <strong style="color:#A6E22E;">z* = 3,600 dólares</strong>.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_07": (
            "Precios sombra en SciPy y sufijo dual en Pyomo",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>¡Atención a la convención de signo!</h2>
              <pre><span class="cm"># SciPy minimiza -z: ineqlin.marginals = [0, -15, -10]</span>
precios_sombra = -res.ineqlin.marginals  <span class="cm"># [0, 15, 10]</span>

<span class="cm"># Pyomo (maximize) con Suffix IMPORT:</span>
<span class="cm"># Planta 1: 0.00 | Planta 2: 15.00 | Red: 10.00</span></pre>
            </div>
            """,
        ),
        "lamina_08": (
            "Verificación gráfica: b₃ de 180 a 190 (+100 dólares)",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Predicción exacta del precio sombra</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #F8F8F2;">
                  Δb₃ = +10 unidades × 10 dólares/unidad = <strong style="color:#A6E22E;">+100 dólares</strong> (z* sube de 3,600 a 3,700).
                </p>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Sensibilidad b3" style="width:100%; max-height:540px;" />
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "Síntesis económica con Tjalling Koopmans",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Dónde conviene invertir cada dólar</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Planta 1 tiene holgura (precio 0), Red vale 10 dólares por unidad adicional y Planta 2 vale 15 dólares por unidad adicional.
              </p>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Practica en 08_analisis_de_sensibilidad.ipynb</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                Comprueba el incremento exacto al ampliar la Planta 2 y encuentra en qué valor de c₁ cambia el vértice óptimo.
              </p>
            </div>
            """,
        ),
    }
