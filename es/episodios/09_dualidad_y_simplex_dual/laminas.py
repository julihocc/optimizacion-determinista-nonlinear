"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 09."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def _ecuacion_a_svg_data_uri(expresion: str, fontsize: int = 24, color: str = "#F8F8F2") -> str:
    fig = plt.figure(figsize=(8.2, 1.25), dpi=180)
    fig.patch.set_alpha(0.0)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    ax.text(0.5, 0.5, f"${expresion}$", fontsize=fontsize, color=color, ha="center", va="center", transform=ax.transAxes)
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def grafica_miniatura_svg() -> str:
    xv = np.linspace(0.0, 55.0, 250)
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    ax.plot(xv, 100.0 - 2.0 * xv, color="#66D9EF", linewidth=2.3, label=r"$2x_1 + x_2 \leq 100$")
    ax.plot(xv, (80.0 - xv) / 2.0, color="#A6E22E", linewidth=2.3, label=r"$x_1 + 2x_2 \leq 80$")
    ax.plot(xv, 45.0 - xv, color="#F92672", linestyle="--", linewidth=2.5, label=r"Corte $x_1 + x_2 \leq 45$")
    ax.scatter([40.0], [20.0], color="#66D9EF", s=120, zorder=6, label="Previo (40, 20), z=280")
    ax.scatter([45.0], [0.0], color="#F92672", s=125, zorder=6, label="Nuevo (45, 0), z=225")
    ax.set_xlim(0.0, 55.0)
    ax.set_ylim(0.0, 55.0)
    ax.set_xlabel(r"$x_1$", color="#F8F8F2", fontsize=12)
    ax.set_ylabel(r"$x_2$", color="#F8F8F2", fontsize=12)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="upper right", facecolor="#272822", edgecolor="#75715E", fontsize=9.0)
    for text in leg.get_texts():
        text.set_color("#F8F8F2")
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    eq_p = _ecuacion_a_svg_data_uri(r"\max \; 5x_1 + 4x_2 \quad \mathrm{s.a.} \quad A x \leq b, \; x \geq 0", 23, "#66D9EF")
    eq_d = _ecuacion_a_svg_data_uri(r"\min \; 100y_1 + 80y_2 \quad \mathrm{s.a.} \quad A^T y \geq c, \; y \geq 0", 23, "#A6E22E")
    eq_hc = _ecuacion_a_svg_data_uri(r"y_i (b - A x)_i = 0, \qquad x_j (A^T y - c)_j = 0", 24, "#FD971F")
    graf = grafica_miniatura_svg()

    return {
        "lamina_01": (
            "Episodio 09 · Dualidad, holgura complementaria y simplex dual",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 6 · Subtemas 6.1 al 6.5 · Invitado: John von Neumann (1903–1957)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                La simetría fundamental entre asignación óptima de actividades y valoración óptima de recursos.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "John von Neumann y el puente con teoría de juegos",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">1947 · Teorema minimax y dualidad</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Mientras el problema primal maximiza la producción con recursos escasos, el dual minimiza la valoración de esos recursos respetando el margen de cada producto.
              </p>
            </div>
            """,
        ),
        "lamina_03": (
            "Subtema 6.1 · Problema primal (cooperativa logística)",
            f"""
            <div class="card" style="display:flex; flex-direction:column; gap:20px; align-items:center;">
              <img src="{eq_p}" alt="Primal" style="width:90%;" />
              <p style="font-size: 23px; color: #CFCFC2;">2x₁ + x₂ ≤ 100 (camiones) · x₁ + 2x₂ ≤ 80 (almacén).</p>
            </div>
            """,
        ),
        "lamina_04": (
            "Subtemas 6.1 y 6.2 · Problema dual espejo",
            f"""
            <div class="card" style="display:flex; flex-direction:column; gap:20px; align-items:center;">
              <img src="{eq_d}" alt="Dual" style="width:90%;" />
              <p style="font-size: 23px; color: #CFCFC2;">2y₁ + y₂ ≥ 5 · y₁ + 2y₂ ≥ 4 · y₁, y₂ ≥ 0.</p>
            </div>
            """,
        ),
        "lamina_05": (
            "Subtema 6.3 · Teoremas de dualidad débil y fuerte",
            """
            <div class="grid-2">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">Dualidad débil</h2>
                <p style="font-size: 24px; color: #CFCFC2;">Para todo x factible primal y todo y factible dual: cᵀx ≤ bᵀy.</p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Dualidad fuerte</h2>
                <p style="font-size: 24px; color: #CFCFC2;">Si ambos son factibles, en el óptimo se cumple cᵀx* = bᵀy*.</p>
              </div>
            </div>
            """,
        ),
        "lamina_06": (
            "Verificación exacta en SciPy y Pyomo (HiGHS)",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>Primal:</strong> x* = (40, 20) · <strong style="color:#66D9EF;">z_P* = 280.00</strong>.</li>
                <li><strong>Dual:</strong> y* = (2, 1) · <strong style="color:#A6E22E;">w_D* = 280.00</strong>.</li>
                <li><strong>Certificado de optimalidad:</strong> z_P* = w_D* sin brecha.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_07": (
            "Subtema 6.4 · Condiciones de holgura complementaria",
            f"""
            <div class="card" style="display:flex; flex-direction:column; gap:20px; align-items:center;">
              <img src="{eq_hc}" alt="Holgura complementaria" style="width:88%;" />
              <p style="font-size: 23px; color: #CFCFC2;">Ambos productos vectoriales verifican exactamente 0.0 en Python.</p>
            </div>
            """,
        ),
        "lamina_08": (
            "Subtema 6.5 · Intuición del algoritmo simplex dual",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Nueva restricción x₁ + x₂ ≤ 45</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #F8F8F2;">
                  Corta al óptimo previo (40, 20). El simplex dual restaura factibilidad primal manteniendo optimalidad dual y aterriza en (45, 0), z* = 225.
                </p>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Simplex dual" style="width:100%; max-height:540px;" />
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "Certificado de von Neumann",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Una igualdad irrefutable</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Comprobar factibilidad en ambos lados e igualdad en el valor objetivo certifica que ninguna otra solución puede superar el resultado hallado.
              </p>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Practica en 09_dualidad_y_simplex_dual.ipynb</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                Verifica la desigualdad de dualidad débil y prueba un corte intermedio con x₁ + x₂ ≤ 50.
              </p>
            </div>
            """,
        ),
    }
