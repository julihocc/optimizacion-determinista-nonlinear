"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 12."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def grafica_miniatura_svg() -> str:
    pos = {0: (0.0, 1.0), 1: (1.6, 2.0), 2: (1.6, 0.0), 3: (3.4, 2.0), 4: (3.6, 0.2), 5: (5.2, 1.8), 6: (6.7, 1.0)}
    arcos = [(0,1,4),(0,2,2),(1,2,1),(1,3,5),(2,3,8),(2,4,10),(3,4,2),(3,5,6),(4,5,3),(4,6,7),(5,6,2)]
    opt = {(0,1),(1,3),(3,4),(4,5),(5,6)}

    fig, ax = plt.subplots(figsize=(7.0, 4.4), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    for u, v, w in arcos:
        x1, y1 = pos[u]; x2, y2 = pos[v]
        en_opt = (u, v) in opt
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops={"arrowstyle": "-|>", "color": "#A6E22E" if en_opt else "#75715E",
                                "lw": 3.2 if en_opt else 1.5, "shrinkA": 18, "shrinkB": 18})
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mx, my + 0.13, str(w), color="#A6E22E" if en_opt else "#CFCFC2", fontsize=10.5,
                ha="center", va="center", fontweight="bold" if en_opt else "normal")
    for n, (x, y) in pos.items():
        col = "#F92672" if n in (0, 6) else "#66D9EF"
        ax.scatter([x], [y], s=680, color=col, zorder=5, edgecolors="#F8F8F2", linewidths=1.8)
        ax.text(x, y, str(n), color="#272822", fontsize=13, fontweight="bold", ha="center", va="center", zorder=6)
    ax.set_xlim(-0.7, 7.4); ax.set_ylim(-0.6, 2.7); ax.axis("off")
    ax.set_title("Camino más corto: 0 → 1 → 3 → 4 → 5 → 6 (16 min)", color="#F8F8F2", fontsize=12.5)
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    graf = grafica_miniatura_svg()
    return {
        "lamina_01": (
            "Episodio 12 · Redes y camino más corto",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 8 (parte 1) · Subtemas 8.1 y 8.2 · Invitado: Edsger Dijkstra (1930–2002)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Definiciones básicas de grafos y redes, matriz de incidencia nodo-arco y algoritmo de Dijkstra.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "Caso práctico: enrutamiento de emergencia (7 nodos, 11 arcos)",
            f"""
            <div class="card" style="display:flex; justify-content:center; padding: 24px;">
              <img src="{graf}" alt="Red vial de siete nodos" style="width:94%; max-height:580px;" />
            </div>
            """,
        ),
        "lamina_03": (
            "Edsger Dijkstra y el principio voraz con pesos no negativos",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">1956 · Relajación de aristas sin retroceder</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Si todos los costos son no negativos, el nodo no visitado con menor distancia acumulada ya alcanzó su distancia mínima definitiva.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Subtema 8.1 · Elementos de una red",
            """
            <div class="grid-3">
              <div class="card" style="border-top: 4px solid #66D9EF;"><h2 style="color:#66D9EF;">Nodos</h2><p style="font-size:22px; color:#CFCFC2;">Intersecciones, estaciones o depósitos.</p></div>
              <div class="card" style="border-top: 4px solid #FD971F;"><h2 style="color:#FD971F;">Arcos</h2><p style="font-size:22px; color:#CFCFC2;">Conexiones dirigidas con origen y destino.</p></div>
              <div class="card" style="border-top: 4px solid #A6E22E;"><h2 style="color:#A6E22E;">Pesos</h2><p style="font-size:22px; color:#CFCFC2;">Tiempos, distancias o costos unitarios.</p></div>
            </div>
            """,
        ),
        "lamina_05": (
            "Subtema 8.2 · Equivalencia con programación lineal",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Conservación de una unidad de flujo</h2>
              <ul class="bullet">
                <li><strong>Origen (nodo 0):</strong> salida - entrada = +1.</li>
                <li><strong>Nodos intermedios (1 a 5):</strong> salida - entrada = 0.</li>
                <li><strong>Destino (nodo 6):</strong> salida - entrada = -1.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_06": (
            "Solución en NetworkX con dijkstra_path",
            """
            <div class="card" style="padding: 36px 44px;">
              <pre><span class="kw">import</span> networkx <span class="kw">as</span> nx
ruta = nx.<span class="fn">dijkstra_path</span>(G, <span class="num">0</span>, <span class="num">6</span>)
tiempo = nx.<span class="fn">dijkstra_path_length</span>(G, <span class="num">0</span>, <span class="num">6</span>)
<span class="cm"># ruta = [0, 1, 3, 4, 5, 6] | tiempo = 16 minutos</span></pre>
            </div>
            """,
        ),
        "lamina_07": (
            "Concordancia total entre NetworkX, SciPy y Pyomo",
            """
            <div class="card" style="padding: 36px 44px;">
              <ul class="bullet">
                <li><strong>NetworkX (Dijkstra):</strong> 0 → 1 → 3 → 4 → 5 → 6 · 16 minutos.</li>
                <li><strong>SciPy (matriz de incidencia):</strong> mismos 5 arcos · 16.00 minutos.</li>
                <li><strong>Pyomo (HiGHS):</strong> mismos 5 arcos · 16.00 minutos.</li>
              </ul>
            </div>
            """,
        ),
        "lamina_08": (
            "Advertencia clave de Edsger Dijkstra",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #F92672;">
              <h2 style="color: #F92672;">¿Qué pasa si hay pesos negativos?</h2>
              <p style="font-size: 25px; color: #CFCFC2;">El algoritmo de Dijkstra exige pesos no negativos. Con costos negativos se utilizan Bellman-Ford o formulación general en red.</p>
            </div>
            """,
        ),
        "lamina_09": (
            "Practica en 12_redes_y_camino_mas_corto.ipynb",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Ejercicios con solución</h2>
              <p style="font-size: 25px; color: #CFCFC2;">Aumenta el peso del arco (3, 4) de 2 a 10 minutos y calcula las distancias mínimas hacia todos los nodos.</p>
            </div>
            """,
        ),
        "lamina_10": (
            "Próximo episodio: flujo máximo y costo mínimo",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Episodio 13 · Tema 8 (parte 2)</h2>
              <p style="font-size: 25px; color: #66D9EF;">Lester Ford y Delbert Fulkerson en una red de agua con NetworkX, Google OR-Tools y Pyomo.</p>
            </div>
            """,
        ),
    }
