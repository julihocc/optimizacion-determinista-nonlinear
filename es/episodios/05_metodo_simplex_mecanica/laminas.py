"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 05."""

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
    x_vals = np.linspace(0.0, 55.0, 300)
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    ax.plot(x_vals, 80.0 - 2.0 * x_vals, color="#66D9EF", linewidth=2.3, label=r"$2x_1 + x_2 \leq 80$")
    ax.plot(x_vals, (100.0 - x_vals) / 2.0, color="#A6E22E", linewidth=2.3, label=r"$x_1 + 2x_2 \leq 100$")
    verts = np.array([[0.0, 0.0], [40.0, 0.0], [20.0, 40.0], [0.0, 50.0]])
    ax.fill(verts[:, 0], verts[:, 1], color="#66D9EF", alpha=0.16)
    ruta = np.array([[0.0, 0.0], [0.0, 50.0], [20.0, 40.0]])
    ax.plot(ruta[:, 0], ruta[:, 1], color="#F92672", marker="o", markersize=9, linewidth=2.8, label="Ruta simplex")
    ax.set_xlim(0.0, 50.0)
    ax.set_ylim(0.0, 60.0)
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


def construir_laminas() -> dict[str, tuple[str, str]]:
    eq_std = _ecuacion_a_svg_data_uri(r"2x_1 + x_2 + s_1 = 80, \quad x_1 + 2x_2 + s_2 = 100", 23, "#66D9EF")
    eq_part = _ecuacion_a_svg_data_uri(r"A x = B x_B + N x_N = b \quad \Longrightarrow \quad x_B = B^{-1} b", 23, "#A6E22E")
    graf = grafica_miniatura_svg()

    return {
        "lamina_01": (
            "Episodio 05 · El método simplex por dentro",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 3 (parte 1) · Subtemas 3.1 al 3.6 · Invitado: George Dantzig (1914–2005)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Forma estándar, tablero simplex, partición en base y no base, criterio de optimalidad y pivoteo.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Modelo de ejemplo en dos talleres manufactureros",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Problema en forma canónica</h2>
              <ul class="bullet">
                <li><strong>Objetivo:</strong> maximizar z = 30 x₁ + 40 x₂.</li>
                <li><strong>Corte:</strong> 2 x₁ + x₂ menor o igual que 80.</li>
                <li><strong>Ensamble:</strong> x₁ + 2 x₂ menor o igual que 100, con x₁, x₂ mayores o iguales que 0.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_03": (
            "George Dantzig y la caminata por las aristas del poliedro",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">1947 · De vértice a vértice mejorando el objetivo</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                En lugar de enumerar todos los vértices, el método simplex salta únicamente hacia un vértice adyacente que mejore la función objetivo.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Subtema 3.1 · Forma estándar con variables de holgura",
            f"""
            <div class="card" style="display:flex; flex-direction:column; gap:22px; align-items:center;">
              <h2>Conversión a sistema de igualdades</h2>
              <img src="{eq_std}" alt="Forma estándar" style="width:88%;" />
              <p style="font-size: 23px; color: #CFCFC2;">Cuatro variables (x₁, x₂, s₁, s₂) y dos ecuaciones lineales.</p>
            </div>
            """,
        ),
        "lamina_05": (
            "Subtemas 3.2 y 3.3 · Variables básicas y no básicas",
            f"""
            <div class="card" style="display:flex; flex-direction:column; gap:22px; align-items:center;">
              <h2>Partición de columnas en base B y no base N</h2>
              <img src="{eq_part}" alt="Partición de base" style="width:88%;" />
              <p style="font-size: 23px; color: #CFCFC2;">Base inicial: s₁ = 80, s₂ = 100; no básicas: x₁ = 0, x₂ = 0.</p>
            </div>
            """,
        ),
        "lamina_06": (
            "Subtemas 3.4 al 3.6 · Criterio de entrada y cociente mínimo",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Variable de entrada</h2>
                <p style="font-size: 24px; line-height: 1.5; color: #CFCFC2;">
                  En el renglón objetivo (-30, -40, 0, 0), el valor más negativo corresponde a x₂ (-40). Entra x₂.
                </p>
              </div>
              <div class="card">
                <h2>Variable de salida</h2>
                <p style="font-size: 24px; line-height: 1.5; color: #CFCFC2;">
                  Cocientes: 80/1 = 80 (s₁) y 100/2 = 50 (s₂). El menor cociente positivo es 50. Sale s₂.
                </p>
              </div>
            </div>
            """,
        ),
        "lamina_07": (
            "Traza del algoritmo simplex en NumPy",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Secuencia de iteraciones</h2>
              <ul class="bullet">
                <li><strong>Iteración 0:</strong> Base [s₁, s₂] · vértice (0, 0) · z = 0.</li>
                <li><strong>Iteración 1:</strong> Base [s₁, x₂] · vértice (0, 50) · z = 2,000.</li>
                <li><strong>Iteración 2:</strong> Base [x₁, x₂] · vértice (20, 40) · <strong style="color:#A6E22E;">z = 2,200 (óptimo)</strong>.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_08": (
            "Trayectoria geométrica verificada con SciPy (HiGHS)",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Verificación exacta</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #F8F8F2;">
                  (0, 0) → (0, 50) → (20, 40) con z* = 2,200. Todos los costos reducidos son mayores o iguales que cero.
                </p>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Ruta simplex" style="width:100%; max-height:550px;" />
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "Del tablero manual al motor HiGHS",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">George Dantzig</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                El mismo álgebra de bases invertibles y pivotes que trazamos en instancias pequeñas impulsa los solucionadores industriales modernos.
              </p>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Practica en 05_metodo_simplex_mecanica.ipynb</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                Ejecuta la función simplex en NumPy cambiando los coeficientes objetivo a (50, 10) y agrega una tercera restricción de capacidad.
              </p>
            </div>
            """,
        ),
    }
