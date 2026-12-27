"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 04."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def _ecuacion_a_svg_data_uri(expresion: str, fontsize: int = 24, color: str = "#F8F8F2") -> str:
    fig = plt.figure(figsize=(8.4, 1.3), dpi=180)
    fig.patch.set_alpha(0.0)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    ax.text(0.5, 0.5, f"${expresion}$", fontsize=fontsize, color=color, ha="center", va="center", transform=ax.transAxes)
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def grafica_miniatura_svg() -> str:
    meses = np.array([1, 2, 3, 4, 5, 6])
    prod_p1 = np.array([120, 130, 120, 130, 110, 140])
    prod_p2 = np.array([80, 90, 110, 100, 120, 90])
    cap = np.array([220, 220, 230, 240, 230, 240])
    inv_p1 = np.array([20, 30, 0, 0, 0, 0])

    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")
    ax.bar(meses, prod_p1, color="#66D9EF", label="Producción P1")
    ax.bar(meses, prod_p2, bottom=prod_p1, color="#A6E22E", label="Producción P2")
    ax.plot(meses, cap, color="#F92672", marker="o", linewidth=2.2, label="Capacidad mensual")
    ax.plot(meses, inv_p1, color="#FD971F", marker="s", linestyle="--", linewidth=2.2, label="Inventario P1")
    ax.set_xlabel("Mes", color="#F8F8F2", fontsize=11.5)
    ax.set_ylabel("Unidades", color="#F8F8F2", fontsize=11.5)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", axis="y", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="upper left", facecolor="#272822", edgecolor="#75715E", fontsize=9.0)
    for text in leg.get_texts():
        text.set_color("#F8F8F2")
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return f"data:image/svg+xml;base64,{base64.b64encode(buf.getvalue()).decode('ascii')}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    eq_obj = _ecuacion_a_svg_data_uri(r"\min \sum_{p=1}^{2}\sum_{t=1}^{6} (c_p^{\mathrm{prod}} x_{p,t} + c_p^{\mathrm{inv}} s_{p,t})", 23, "#A6E22E")
    eq_bal = _ecuacion_a_svg_data_uri(r"s_{p,t-1} + x_{p,t} - s_{p,t} = d_{p,t}, \quad \forall p, t", 23, "#66D9EF")
    eq_cap = _ecuacion_a_svg_data_uri(r"\sum_{p=1}^{2} x_{p,t} \leq K_t, \quad x_{p,t}, s_{p,t} \geq 0", 23, "#FD971F")
    graf = grafica_miniatura_svg()

    return {
        "lamina_01": (
            "Episodio 04 · Escalamiento multi-índice y planeación multiperiodo",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 2 (parte 2) · Subtema 2.2 · Invitado: Leonid Kantorovich (1912–1986)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Cómo pasar de variables sueltas a modelos algebraicos indexados por producto y periodo.
              </p>
            </div>
            """,
        ),
        "lamina_02": (
            "El problema de seis meses con pico de demanda en el mes tres",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Demanda por mes</h2>
                <ul class="bullet">
                  <li><strong>Producto 1:</strong> 100, 120, <strong>150</strong>, 130, 110, 140.</li>
                  <li><strong>Producto 2:</strong> 80, 90, <strong>110</strong>, 100, 120, 90.</li>
                </ul>
              </div>
              <div class="card">
                <h2>Capacidad y costos</h2>
                <ul class="bullet">
                  <li><strong>Mes 3:</strong> demanda 260 unidades frente a capacidad de 230.</li>
                  <li><strong>Costos:</strong> producción (20 y 30) e inventario (2 y 3).</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_03": (
            "Leonid Kantorovich y la planeación óptima en el tiempo",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">1939 · El inventario como puente temporal</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Cuando un periodo futuro excede la capacidad disponible, producir con anticipación en periodos con holgura permite absorber el pico al menor costo combinado.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Conservación de flujo en el tiempo",
            f"""
            <div class="card" style="display:flex; flex-direction:column; gap:20px; align-items:center;">
              <h2>Ecuación de balance mensual</h2>
              <img src="{eq_bal}" alt="Balance de inventario" style="width:85%;" />
              <p style="font-size: 23px; color: #CFCFC2;">
                Inventario inicial del mes + Producción del mes - Inventario final = Demanda del mes.
              </p>
            </div>
            """,
        ),
        "lamina_05": (
            "Formulación multi-índice completa en pizarra",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Conjuntos y variables</h2>
                <ul class="bullet">
                  <li><strong>Productos:</strong> p en {{1, 2}}.</li>
                  <li><strong>Meses:</strong> t en {{1, 2, 3, 4, 5, 6}}.</li>
                  <li><strong>24 variables:</strong> 12 de producción y 12 de inventario.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; flex-direction:column; gap:14px;">
                <img src="{eq_obj}" alt="Objetivo" style="width:100%;" />
                <img src="{eq_bal}" alt="Balance" style="width:100%;" />
                <img src="{eq_cap}" alt="Capacidad" style="width:100%;" />
              </div>
            </div>
            """,
        ),
        "lamina_06": (
            "Forma matricial en SciPy frente a modelación declarativa",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>¿Por qué escalar a Pyomo y Google OR-Tools?</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                En SciPy un modelo multiperiodo exige indexar manualmente una matriz de 12 por 24.
                En Pyomo y Google OR-Tools escribimos directamente sumatorias y reglas sobre conjuntos P y T.
              </p>
            </div>
            """,
        ),
        "lamina_07": (
            "Código declarativo en Pyomo y Google OR-Tools",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Pyomo con HiGHS</h2>
                <pre>m.bal = pyo.<span class="fn">Constraint</span>(
    m.P, m.T,
    rule=<span class="kw">lambda</span> m, p, t:
      (m.s[p,t-<span class="num">1</span>] <span class="kw">if</span> t&gt;<span class="num">0</span> <span class="kw">else</span> <span class="num">0</span>)
      + m.x[p,t] - m.s[p,t] == demanda[p,t]
)</pre>
              </div>
              <div class="card">
                <h2>Resultado unificado</h2>
                <ul class="bullet">
                  <li><strong>SciPy (HiGHS):</strong> 32,800.00 dólares</li>
                  <li><strong>Pyomo (HiGHS):</strong> 32,800.00 dólares</li>
                  <li><strong>Google OR-Tools:</strong> 32,800.00 dólares</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_08": (
            "Plan óptimo de producción e inventario",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Lectura económica</h2>
                <ul class="bullet">
                  <li><strong>Producto 1:</strong> guarda 20 unidades en mes 1 y 30 en mes 2 (cuesta 2 dólares/mes).</li>
                  <li><strong>Producto 2:</strong> inventario 0 en todos los meses (almacenarlo cuesta 3 dólares/mes).</li>
                </ul>
              </div>
              <div class="card" style="display:flex; justify-content:center;">
                <img src="{graf}" alt="Plan multiperiodo" style="width:100%; max-height:550px;" />
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "De las calculadoras de 1939 a tres motores modernos",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">Leonid Kantorovich</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                Veinticuatro variables y dieciocho restricciones acopladas en el tiempo resueltas en milisegundos con total concordancia entre SciPy, Pyomo y Google OR-Tools.
              </p>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="card" style="padding: 36px 44px; border-top: 4px solid #A6E22E;">
              <h2 style="color: #A6E22E;">Practica en 04_modelacion_multiindice_multiperiodo.ipynb</h2>
              <p style="font-size: 25px; line-height: 1.55; color: #CFCFC2;">
                Comprueba qué ocurre si el almacenamiento del Producto 1 sube a 4 dólares o si agregas un inventario mínimo de seguridad de 10 unidades al cierre del mes 2.
              </p>
            </div>
            """,
        ),
    }
