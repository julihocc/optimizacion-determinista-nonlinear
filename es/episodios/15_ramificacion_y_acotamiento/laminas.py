"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 15."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def grafica_miniatura_svg() -> str:
    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    # Arbol sencillo de branch and bound
    nodos = {
        "raiz": (3.0, 3.0, "Nodo raíz (LP)\ny₀=0.571\nLB = 556.90", "#66D9EF"),
        "y0": (1.4, 1.3, "Rama y₀ = 0\nÓptimo entero\n640.00 ✓", "#A6E22E"),
        "y1": (4.6, 1.3, "Rama y₀ = 1\nCosto mayor\nPodada ✗", "#F92672"),
    }
    ax.plot([3.0, 1.4], [2.65, 1.75], color="#CFCFC2", linewidth=2.2)
    ax.plot([3.0, 4.6], [2.65, 1.75], color="#CFCFC2", linewidth=2.2)
    ax.text(1.75, 2.35, "y₀ = 0", color="#A6E22E", fontsize=11, fontweight="bold")
    ax.text(4.0, 2.35, "y₀ = 1", color="#F92672", fontsize=11, fontweight="bold")
    for x, y, txt, col in nodos.values():
        ax.text(x, y, txt, ha="center", va="center", fontsize=10.5, color="#F8F8F2", fontweight="bold",
                bbox={"boxstyle": "round,pad=0.6", "facecolor": "#272822", "edgecolor": col, "linewidth": 2.8})
    ax.set_xlim(0.0, 6.0); ax.set_ylim(0.4, 3.8); ax.axis("off")
    ax.set_title("Brecha LP vs MIP = 12.98 %", color="#F92672", fontsize=13, fontweight="bold")
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 15 · Ramificación y acotamiento",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 9 (parte 2) · Subtema 9.3 · Invitada: Ailsa Land (1927–2021)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Cómo explorar el árbol discreto garantizando optimalidad global en programación entera mixta.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Ailsa Land y Alison Doig (1960)",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #F92672;">
              <h2 style="color: #F92672;">La relajación lineal como cota inferior</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Relajar variables binarias a [0, 1] entrega en milisegundos una cota inferior válida que guía qué ramas explorar y cuáles descartar.
              </p>
            </div>
            """,
        ),
        "lamina_03": (
            "Los tres mecanismos de branch and bound",
            """
            <div class="grid-3">
              <div class="card" style="border-top: 4px solid #66D9EF;"><h2 style="color:#66D9EF;">Ramificar</h2><p style="font-size:22px; color:#CFCFC2;">Partir el problema en y = 0 y y = 1 sobre una variable fraccionaria.</p></div>
              <div class="card" style="border-top: 4px solid #FD971F;"><h2 style="color:#FD971F;">Acotar</h2><p style="font-size:22px; color:#CFCFC2;">Resolver la relajación LP para obtener la cota inferior del subproblema.</p></div>
              <div class="card" style="border-top: 4px solid #A6E22E;"><h2 style="color:#A6E22E;">Podar</h2><p style="font-size:22px; color:#CFCFC2;">Descartar ramas cuya cota sea peor que la mejor solución entera.</p></div>
            </div>
            """,
        ),
        "lamina_04": (
            "Caso práctico: localización de tres centros de acopio",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>Variables binarias (y₀, y₁, y₂):</strong> abrir o no cada centro (costos fijos 120, 100, 110).</li>
                <li><strong>Capacidades:</strong> 70, 60 y 50 toneladas.</li>
                <li><strong>Variables continuas (xᵢⱼ):</strong> envíos hacia zonas con demanda 40, 35 y 25.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_05": (
            "Nodo raíz: la relajación lineal produce fracciones",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>y (LP):</strong> [0.571, 0.583, 0.500] (no implementable).</li>
                <li><strong>Cota inferior:</strong> <strong style="color:#66D9EF;">556.90 dólares</strong>.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_06": (
            "Árbol de ramificación sobre la variable y₀",
            f"""
            <div class="card" style="display:flex; justify-content:center; padding: 24px;">
              <img src="{graf}" alt="Árbol de ramificación y acotamiento" style="width:90%; max-height:560px;" />
            </div>
            """,
        ),
        "lamina_07": (
            "Óptimo entero mixto verificado en tres bibliotecas",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>SciPy (milp):</strong> y* = [0, 1, 1] · costo = <strong style="color:#A6E22E;">640.00 dólares</strong>.</li>
                <li><strong>Pyomo (HiGHS):</strong> y* = [0, 1, 1] · costo = <strong style="color:#A6E22E;">640.00 dólares</strong>.</li>
                <li><strong>Google OR-Tools (CBC):</strong> y* = [0, 1, 1] · costo = <strong style="color:#A6E22E;">640.00 dólares</strong>.</li>
                <li><strong>Brecha de relajación lineal:</strong> 12.98 %.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_08": (
            "Legado de Ailsa Land en los solucionadores modernos",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #F92672;">
              <h2 style="color: #F92672;">66 años impulsando la industria</h2>
              <p style="font-size: 25px; color: #F8F8F2;">La poda por cotas de Land y Doig sigue siendo el motor central detrás de HiGHS, CBC y todos los solucionadores enteros mixtos.</p>
            </div>
            """,
        ),
        "lamina_09": (
            "Practica en 15_ramificacion_y_acotamiento.ipynb",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Ejercicios con solución</h2>
              <p style="font-size: 25px; color: #CFCFC2;">Fija y₀ = 1 para medir el sobrecosto y reduce f₀ de 120 a 40 para observar el cambio de red óptima.</p>
            </div>
            """,
        ),
        "lamina_10": (
            "Próximo episodio: cierre integrador de temporada",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Episodio 16 · Gran final</h2>
              <p style="font-size: 25px; color: #66D9EF;">Cómo elegir entre programación lineal, redes y programación entera sobre un problema híbrido completo.</p>
            </div>
            """,
        ),
    }
