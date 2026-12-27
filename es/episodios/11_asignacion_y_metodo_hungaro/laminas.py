"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 11."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def grafica_miniatura_svg() -> str:
    C = np.array([[9, 2, 7, 8], [6, 4, 3, 7], [5, 8, 1, 8], [7, 6, 9, 4]])
    elegidos = [(0, 1), (1, 0), (2, 2), (3, 3)]
    fig, ax = plt.subplots(figsize=(6.4, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.imshow(C, cmap="magma_r", vmin=0, vmax=11)
    for i in range(4):
        for j in range(4):
            sel = (i, j) in elegidos
            ax.text(j, i, f"{C[i, j]}", ha="center", va="center", fontsize=16,
                    fontweight="bold", color="#272822" if C[i, j] < 5 else "#F8F8F2")
            if sel:
                rect = plt.Rectangle((j - 0.46, i - 0.46), 0.92, 0.92, fill=False, edgecolor="#A6E22E", linewidth=4.0)
                ax.add_patch(rect)
    ax.set_xticks(range(4)); ax.set_xticklabels(["Z0", "Z1", "Z2", "Z3"], color="#F8F8F2", fontsize=12)
    ax.set_yticks(range(4)); ax.set_yticklabels(["B0", "B1", "B2", "B3"], color="#F8F8F2", fontsize=12)
    ax.set_title("Asignación óptima (total = 13 min)", color="#F8F8F2", fontsize=13)
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 11 · Asignación y método húngaro",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 7 (parte 2) · Subtemas 7.6 y 7.7 · Invitado: Harold Kuhn (1925–2014)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Emparejamiento óptimo uno a uno, reducción por filas y columnas, y unimodularidad total.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Caso práctico: cuatro brigadas y cuatro zonas",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Restricciones uno a uno</h2>
                <ul class="bullet">
                  <li>Cada brigada atiende exactamente una zona.</li>
                  <li>Cada zona recibe exactamente una brigada.</li>
                  <li>Minimizar la suma de tiempos de respuesta.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Matriz de asignación" style="width:92%; max-height:520px;" />
              </div>
            </div>
            """,
        ),
        "lamina_03": (
            "Harold Kuhn y el método húngaro de 1955",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Complejidad O(n³) frente a n!</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Restar el mínimo de cada fila y cada columna preserva la asignación óptima y permite hallar ceros independientes en tiempo polinomial.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Unimodularidad total y teorema de Birkhoff-von Neumann",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #66D9EF;">
              <h2 style="color: #66D9EF;">Determinantes en {-1, 0, 1}</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #CFCFC2;">
                Todo vértice del politopo de matrices doblemente estocásticas es una matriz de permutación compuesta exclusivamente por ceros y unos.
              </p>
            </div>
            """,
        ),
        "lamina_05": (
            "La relajación lineal ya es entera",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Consecuencia práctica extraordinaria</h2>
              <p style="font-size: 25px; color: #A6E22E;">
                No hace falta ramificación y acotamiento: resolver el problema continuo entrega directamente la solución binaria óptima.
              </p>
            </div>
            """,
        ),
        "lamina_06": (
            "Método húngaro en SciPy (linear_sum_assignment)",
            """
            <div class="card" style="padding: 36px 44px;">
              <pre><span class="kw">from</span> scipy.optimize <span class="kw">import</span> <span class="fn">linear_sum_assignment</span>
filas, cols = <span class="fn">linear_sum_assignment</span>(C)
<span class="cm"># B0-&gt;Z1 (2), B1-&gt;Z0 (6), B2-&gt;Z2 (1), B3-&gt;Z3 (4)</span>
<span class="cm"># Tiempo total óptimo = 13 minutos</span></pre>
            </div>
            """,
        ),
        "lamina_07": (
            "Verificación continua en SciPy, Pyomo y Google OR-Tools",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>SciPy LP continuo:</strong> valores exactos {0, 1} · tiempo = 13.00.</li>
                <li><strong>Pyomo (HiGHS) continuo:</strong> valores exactos {0, 1} · tiempo = 13.00.</li>
                <li><strong>Google OR-Tools (GLOP):</strong> valores exactos {0, 1} · tiempo = 13.00.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_08": (
            "Síntesis con Harold Kuhn",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Combinatoria y álgebra lineal unidas</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Aprovechar la estructura del problema permite resolver asignaciones enormes en milisegundos.
              </p>
            </div>
            """,
        ),
        "lamina_09": (
            "Practica en 11_asignacion_y_metodo_hungaro.ipynb",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Ejercicios con solución</h2>
              <p style="font-size: 25px; color: #CFCFC2;">Resuelve la variante de maximización y recalcula la asignación bloqueando la ruta (B1, Z0).</p>
            </div>
            """,
        ),
        "lamina_10": (
            "Próximo episodio: redes y camino más corto",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Episodio 12 · Tema 8 (parte 1)</h2>
              <p style="font-size: 25px; color: #66D9EF;">Enrutamiento de vehículos de emergencia junto a Edsger Dijkstra con NetworkX y Pyomo.</p>
            </div>
            """,
        ),
    }
