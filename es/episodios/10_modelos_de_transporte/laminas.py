"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 10."""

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
    metodos = ["Esquina\nnoroeste", "Método de\nVogel", "Óptimo exacto\n(HiGHS)"]
    valores = [925.0, 810.0, 810.0]
    colores = ["#FD971F", "#66D9EF", "#A6E22E"]
    barras = ax.bar(metodos, valores, color=colores, width=0.58)
    for b, v in zip(barras, valores):
        ax.text(b.get_x() + b.get_width() / 2, v + 18, f"${v:.0f}", color="#F8F8F2", ha="center", fontsize=13, fontweight="bold")
    ax.set_ylim(0, 1080)
    ax.set_ylabel("Costo total de envío (dólares)", color="#F8F8F2", fontsize=11.5)
    ax.tick_params(colors="#CFCFC2", labelsize=10.5)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", axis="y", linestyle="--", linewidth=0.7)
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 10 · El problema de transporte",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 7 (parte 1) · Subtemas 7.1 al 7.5 · Invitado: Frank Lauren Hitchcock (1875–1957)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Formulación de transporte, esquina noroeste, método de aproximación de Vogel y simplex de transporte.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Caso práctico: insumos médicos (3 almacenes, 4 clínicas)",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Ofertas y demandas</h2>
                <ul class="bullet">
                  <li><strong>Almacenes:</strong> 30, 40 y 30 cajas (total 100).</li>
                  <li><strong>Clínicas:</strong> 20, 30, 25 y 25 cajas (total 100).</li>
                </ul>
              </div>
              <div class="card">
                <h2>Costos unitarios</h2>
                <pre>A1: [  8,   6,  10,   9 ]
A2: [  9,  12,  13,   7 ]
A3: [ 14,   9,  16,   5 ]</pre>
              </div>
            </div>
            """,
        ),
        "lamina_03": (
            "Frank Lauren Hitchcock y la estructura especial de 1941",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Soluciones enteras automáticas</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Cada variable xᵢⱼ aparece exactamente en una ecuación de oferta y una de demanda, garantizando soluciones básicas enteras cuando los datos son enteros.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Subtema 7.2 · Número de variables básicas",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Regla m + n - 1</h2>
              <p style="font-size: 26px; line-height: 1.55; color: #66D9EF;">
                Con m = 3 almacenes y n = 4 clínicas, una base no degenerada contiene exactamente 3 + 4 - 1 = 6 rutas activas.
              </p>
            </div>
            """,
        ),
        "lamina_05": (
            "Subtema 7.3 · Método de la esquina noroeste",
            """
            <div class="card" style="padding: 36px 44px; border-left: 5px solid #FD971F;">
              <h2 style="color: #FD971F;">Simple pero ciego a los costos</h2>
              <p style="font-size: 25px; color: #CFCFC2;">Asigna el máximo posible empezando en (1, 1) y avanzando a la derecha o abajo. Resultado en nuestro caso: <strong>925 dólares</strong>.</p>
            </div>
            """,
        ),
        "lamina_06": (
            "Subtema 7.4 · Método de aproximación de Vogel",
            """
            <div class="card" style="padding: 36px 44px; border-left: 5px solid #66D9EF;">
              <h2 style="color: #66D9EF;">Penalización por costo de oportunidad</h2>
              <p style="font-size: 25px; color: #F8F8F2;">En cada fila y columna calcula la diferencia entre los dos menores costos y prioriza la penalización más alta. Resultado: <strong>810 dólares</strong>.</p>
            </div>
            """,
        ),
        "lamina_07": (
            "Comparación de costos: ahorro de 115 dólares",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Resumen numérico</h2>
                <ul class="bullet">
                  <li><strong>Esquina noroeste:</strong> 925.00 dólares.</li>
                  <li><strong>Método de Vogel:</strong> 810.00 dólares.</li>
                  <li><strong>Óptimo exacto:</strong> <strong style="color:#A6E22E;">810.00 dólares</strong>.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Comparación transporte" style="width:100%; max-height:530px;" />
              </div>
            </div>
            """,
        ),
        "lamina_08": (
            "Asignación óptima verificada en tres bibliotecas",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>SciPy, Pyomo (HiGHS) y Google OR-Tools</h2>
              <pre>Almacén 1 -&gt; [  0,  25,   5,   0 ]
Almacén 2 -&gt; [ 20,   0,  20,   0 ]
Almacén 3 -&gt; [  0,   5,   0,  25 ]
<span class="cm"># Costo óptimo global = 810.00 dólares</span></pre>
            </div>
            """,
        ),
        "lamina_09": (
            "Síntesis con Frank Lauren Hitchcock",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Elegir bien la base inicial acelera todo</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                El método de Vogel incorpora información de costos desde el primer paso y reduce drásticamente el trabajo del simplex de transporte.
              </p>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Practica en 10_modelos_de_transporte.ipynb</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                Bloquea una ruta con costo 999 y resuelve un sistema desbalanceado añadiendo un destino ficticio de costo cero.
              </p>
            </div>
            """,
        ),
    }
