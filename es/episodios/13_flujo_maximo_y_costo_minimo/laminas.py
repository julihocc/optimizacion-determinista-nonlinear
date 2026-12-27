"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 13."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def grafica_miniatura_svg() -> str:
    pos = {0: (0.0, 1.0), 1: (1.8, 2.0), 2: (1.8, 0.0), 3: (4.0, 2.0), 4: (4.0, 0.0), 5: (5.8, 1.0)}
    arcos = [(0,1,16),(0,2,13),(1,2,10),(1,3,12),(2,1,4),(2,4,14),(3,2,9),(3,5,20),(4,3,7),(4,5,4)]
    corte = {(1,3),(4,3),(4,5)}

    fig, ax = plt.subplots(figsize=(6.9, 4.5), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    for u, v, cap in arcos:
        x1, y1 = pos[u]; x2, y2 = pos[v]
        en_corte = (u, v) in corte
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops={"arrowstyle": "-|>", "color": "#F92672" if en_corte else "#66D9EF",
                                "lw": 3.0 if en_corte else 1.7, "shrinkA": 18, "shrinkB": 18})
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        if (u, v) == (1, 2): mx -= 0.25
        if (u, v) == (2, 1): mx += 0.25
        ax.text(mx, my + 0.12, str(cap), color="#F92672" if en_corte else "#F8F8F2",
                fontsize=10.5, ha="center", va="center", fontweight="bold" if en_corte else "normal")
    ax.axvline(3.15, color="#FD971F", linestyle="--", linewidth=2.0, label="Corte mínimo = 23")
    for n, (x, y) in pos.items():
        col = "#A6E22E" if n in (0, 5) else "#AE81FF"
        ax.scatter([x], [y], s=660, color=col, zorder=5, edgecolors="#F8F8F2", linewidths=1.8)
        ax.text(x, y, str(n), color="#272822", fontsize=13, fontweight="bold", ha="center", va="center", zorder=6)
    ax.set_xlim(-0.7, 6.5); ax.set_ylim(-0.6, 2.7); ax.axis("off")
    ax.set_title("Flujo máximo = Corte mínimo = 23", color="#F8F8F2", fontsize=13)
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 13 · Flujo máximo, costo mínimo y simplex de redes",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 8 (parte 2) · Subtemas 8.3, 8.4 y 8.5 · Lester Ford y Delbert Fulkerson</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Caminos aumentantes, teorema de flujo máximo y corte mínimo, y despacho de costo mínimo.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Red hidráulica de seis nodos (capacidades en tuberías)",
            f"""
            <div class="card" style="display:flex; justify-content:center; padding: 24px;">
              <img src="{graf}" alt="Red de flujo máximo" style="width:94%; max-height:580px;" />
            </div>
            """,
        ),
        "lamina_03": (
            "Lester Ford y los caminos aumentantes (1956)",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Empujar flujo mientras exista holgura residual</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                El algoritmo termina cuando ya no hay camino aumentante de la fuente al sumidero en la red residual.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Delbert Fulkerson: dualidad entre flujo y corte",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #66D9EF;">
              <h2 style="color: #66D9EF;">Flujo máximo = Capacidad del corte mínimo</h2>
              <p style="font-size: 25px; color: #CFCFC2;">El cuello de botella más estrecho que separa origen y destino determina el máximo flujo posible.</p>
            </div>
            """,
        ),
        "lamina_05": (
            "Resultados de flujo máximo en NetworkX y Google OR-Tools",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>NetworkX maximum_flow:</strong> 23 unidades.</li>
                <li><strong>NetworkX minimum_cut:</strong> 23 unidades ({0, 1, 2, 4} vs {3, 5}).</li>
                <li><strong>Google OR-Tools SimpleMaxFlow:</strong> 23 unidades.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_06": (
            "Subtema 8.5 · Intuición del método simplex para redes",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Bases como árboles generadores</h2>
              <p style="font-size: 25px; color: #CFCFC2;">Cada pivote agrega un arco formando un ciclo único en el árbol base y actualiza flujos con sumas y restas puras, sin invertir matrices densas.</p>
            </div>
            """,
        ),
        "lamina_07": (
            "Flujo de costo mínimo (18 unidades): concordancia exacta",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>NetworkX network_simplex:</strong> costo mínimo = <strong style="color:#A6E22E;">160</strong>.</li>
                <li><strong>Google OR-Tools SimpleMinCostFlow:</strong> costo mínimo = <strong style="color:#A6E22E;">160</strong>.</li>
                <li><strong>Pyomo (HiGHS):</strong> costo mínimo = <strong style="color:#A6E22E;">160.00</strong>.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_08": (
            "Síntesis de Lester Ford y Delbert Fulkerson",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Identificar el cuello de botella</h2>
              <p style="font-size: 25px; color: #F8F8F2;">Conocer los arcos del corte mínimo señala exactamente dónde invertir para ampliar la capacidad global de la red.</p>
            </div>
            """,
        ),
        "lamina_09": (
            "Practica en 13_flujo_maximo_y_costo_minimo.ipynb",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Ejercicios con solución</h2>
              <p style="font-size: 25px; color: #CFCFC2;">Amplía la capacidad del arco (4, 5) de 4 a 10 y calcula el costo mínimo de enviar las 23 unidades completas.</p>
            </div>
            """,
        ),
        "lamina_10": (
            "Próximo episodio: programación entera y planos cortantes",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Episodio 14 · Tema 9 (parte 1)</h2>
              <p style="font-size: 25px; color: #66D9EF;">Variables binarias, restricciones lógicas y cortes junto a Egon Balas.</p>
            </div>
            """,
        ),
    }
