"""Láminas visuales Monokai 1920x1080 y gráfica de miniatura para el Episodio 03."""

from __future__ import annotations

import base64
import io

import matplotlib
import matplotlib.pyplot as plt
import numpy as np

matplotlib.use("Agg")
plt.rcParams["mathtext.fontset"] = "stix"


def _ecuacion_a_svg_data_uri(expresion: str, fontsize: int = 26, color: str = "#F8F8F2") -> str:
    fig = plt.figure(figsize=(8.2, 1.25), dpi=180)
    fig.patch.set_alpha(0.0)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    ax.text(
        0.5,
        0.5,
        f"${expresion}$",
        fontsize=fontsize,
        color=color,
        ha="center",
        va="center",
        transform=ax.transAxes,
    )
    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def grafica_miniatura_svg() -> str:
    alimentos = ["Avena", "Lentejas", "Espinacas", "Queso"]
    sin_cotas = [0.0, 2.1028, 6.5888, 1.0280]
    con_cotas = [0.0, 2.2500, 6.0000, 1.2400]

    fig, ax = plt.subplots(figsize=(6.8, 4.9), dpi=160)
    fig.patch.set_alpha(0.0)
    ax.set_facecolor("#1E1F1C")

    x_pos = np.arange(len(alimentos))
    ancho = 0.36
    ax.bar(x_pos - ancho / 2, sin_cotas, width=ancho, color="#66D9EF", label="Sin cota superior")
    ax.bar(x_pos + ancho / 2, con_cotas, width=ancho, color="#A6E22E", label="Con cota máxima = 6")
    ax.axhline(6.0, color="#F92672", linestyle="--", linewidth=2.0, label="Límite de variedad (6)")

    ax.set_xticks(x_pos)
    ax.set_xticklabels(alimentos, color="#F8F8F2", fontsize=11)
    ax.set_ylabel("Porciones diarias", color="#F8F8F2", fontsize=11.5)
    ax.set_ylim(0.0, 7.6)
    ax.tick_params(colors="#CFCFC2", labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#75715E")
    ax.grid(color="#3E3D32", axis="y", linestyle="--", linewidth=0.7)
    leg = ax.legend(loc="upper left", facecolor="#272822", edgecolor="#75715E", fontsize=9.2)
    for text in leg.get_texts():
        text.set_color("#F8F8F2")

    buf = io.BytesIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    encoded = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/svg+xml;base64,{encoded}"


def construir_laminas() -> dict[str, tuple[str, str]]:
    eq_obj = _ecuacion_a_svg_data_uri(r"\min z = 0.40 x_1 + 0.55 x_2 + 0.45 x_3 + 0.90 x_4", fontsize=24, color="#A6E22E")
    eq_prot = _ecuacion_a_svg_data_uri(r"5 x_1 + 9 x_2 + 3 x_3 + 11 x_4 \geq 50 \quad (\mathrm{prote\acute{i}na})", fontsize=22, color="#66D9EF")
    eq_fib = _ecuacion_a_svg_data_uri(r"4 x_1 + 8 x_2 + 2 x_3 \geq 30 \quad (\mathrm{fibra})", fontsize=22, color="#66D9EF")
    eq_cal = _ecuacion_a_svg_data_uri(r"0.5 x_1 + 0.4 x_2 + x_3 + 2.5 x_4 \geq 10, \quad 0 \leq x_j \leq 6", fontsize=21, color="#FD971F")
    graf = grafica_miniatura_svg()

    return {
        "lamina_01": (
            "Episodio 03 · Los siete pasos para modelar y clásicos de mezcla",
            """
            <div class="card" style="padding: 36px 44px;">
              <h2>Tema 2 (parte 1) · Subtemas 2.1 y 2.2 · Invitado: George Stigler (1911–1991)</h2>
              <p style="font-size: 26px; line-height: 1.5; color: #F8F8F2;">
                Cómo traducir enunciados reales a modelos lineales bien planteados: dieta nutritiva y mezcla industrial.
              </p>
            </div>
            <div class="grid-2">
              <div class="card" style="border-top: 4px solid #66D9EF;">
                <h2 style="color: #66D9EF;">2.1 Metodología de modelación</h2>
                <p style="font-size: 23px; color: #CFCFC2;">Los siete pasos desde la lectura del problema hasta la validación de supuestos.</p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">2.2 Clásicos de mezcla</h2>
                <p style="font-size: 23px; color: #CFCFC2;">Dieta nutritiva de costo mínimo y mezcla industrial con pureza y humedad.</p>
              </div>
            </div>
            """,
        ),
        "lamina_02": (
            "Dos clásicos de la programación lineal en este episodio",
            """
            <div class="grid-2">
              <div class="card" style="border-left: 5px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Caso 1 · Dieta nutritiva</h2>
                <p style="font-size: 24px; line-height: 1.5; color: #CFCFC2;">
                  Elegir porciones diarias de cuatro alimentos para cubrir proteína, fibra y calcio al menor costo posible.
                </p>
              </div>
              <div class="card" style="border-left: 5px solid #66D9EF;">
                <h2 style="color: #66D9EF;">Caso 2 · Mezcla industrial</h2>
                <p style="font-size: 24px; line-height: 1.5; color: #CFCFC2;">
                  Combinar tres insumos para producir 100 kilogramos cumpliendo pureza mínima y humedad máxima.
                </p>
              </div>
            </div>
            """,
        ),
        "lamina_03": (
            "1945 · El problema de la dieta de George Stigler",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #AE81FF;">
              <h2 style="color: #AE81FF;">77 alimentos · 9 nutrientes · Cálculo manual antes del simplex</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #F8F8F2;">
                En 1945, George Stigler obtuvo una dieta anual de 39.93 dólares mediante eliminación heurística.
                Años después, el método simplex halló el óptimo exacto en 39.69 dólares: apenas 24 centavos de diferencia.
              </p>
            </div>
            """,
        ),
        "lamina_04": (
            "Realismo matemático frente a realismo práctico",
            """
            <div class="card" style="padding: 36px 44px; border-left: 6px solid #FD971F;">
              <h2 style="color: #FD971F;">¿Por qué el modelo original resultaba incomible?</h2>
              <p style="font-size: 25px; line-height: 1.6; color: #CFCFC2;">
                Sin cotas de variedad, un modelo lineal concentra el consumo en pocos alimentos de bajo costo.
                Agregar límites superiores por alimento transforma una curiosidad matemática en un plan utilizable.
              </p>
            </div>
            """,
        ),
        "lamina_05": (
            "Subtema 2.1 · Los siete pasos para construir modelos",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Pasos 1 al 4 · Formulación</h2>
                <ul class="bullet">
                  <li><strong>1.</strong> Comprender el problema y sus datos.</li>
                  <li><strong>2.</strong> Definir variables de decisión con unidades claras.</li>
                  <li><strong>3.</strong> Escribir la función objetivo.</li>
                  <li><strong>4.</strong> Redactar todas las restricciones.</li>
                </ul>
              </div>
              <div class="card">
                <h2>Pasos 5 al 7 · Validación</h2>
                <ul class="bullet">
                  <li><strong>5.</strong> Verificar dimensiones y cotas realistas.</li>
                  <li><strong>6.</strong> Resolver en software (SciPy y Pyomo).</li>
                  <li><strong>7.</strong> Interpretar holguras y revisar supuestos.</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_06": (
            "Formulación del caso de dieta con cuatro alimentos",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Costos y metas diarias</h2>
                <ul class="bullet">
                  <li><strong>Alimentos:</strong> avena ($0.40), lentejas ($0.55), espinacas ($0.45), queso fresco ($0.90).</li>
                  <li><strong>Mínimos:</strong> 50 g proteína, 30 g fibra, 10 centenas de miligramos de calcio.</li>
                  <li><strong>Variedad:</strong> máximo 6 porciones por alimento.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; flex-direction:column; gap:14px;">
                <img src="{eq_obj}" alt="Objetivo dieta" style="width:100%;" />
                <img src="{eq_prot}" alt="Proteína" style="width:100%;" />
                <img src="{eq_fib}" alt="Fibra" style="width:100%;" />
                <img src="{eq_cal}" alt="Calcio y cotas" style="width:100%;" />
              </div>
            </div>
            """,
        ),
        "lamina_07": (
            "Comparación en Python: efecto de las cotas de variedad",
            f"""
            <div class="grid-2">
              <div class="card">
                <h2>Resultados en SciPy y Pyomo (HiGHS)</h2>
                <ul class="bullet">
                  <li><strong>Sin cotas:</strong> espinacas = 6.59 porciones · costo = 5.0467 dólares.</li>
                  <li><strong>Con cotas (máximo 6):</strong> lentejas = 2.25, espinacas = 6.00, queso = 1.24 · costo = <strong style="color:#A6E22E;">5.0535 dólares</strong>.</li>
                </ul>
              </div>
              <div class="card" style="display:flex; justify-content:center; align-items:center;">
                <img src="{graf}" alt="Comparación de porciones" style="width:100%; max-height:550px;" />
              </div>
            </div>
            """,
        ),
        "lamina_08": (
            "Excedentes nutricionales en la solución óptima",
            """
            <div class="grid-2">
              <div class="card" style="border-left: 5px solid #F92672;">
                <h2 style="color: #F92672;">Restricciones activas (excedente = 0)</h2>
                <ul class="bullet">
                  <li><strong>Fibra:</strong> 30.00 gramos exactos (excedente 0).</li>
                  <li><strong>Calcio:</strong> 10.00 centenas de miligramos exactos (excedente 0).</li>
                </ul>
              </div>
              <div class="card" style="border-left: 5px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Nutriente con excedente</h2>
                <ul class="bullet">
                  <li><strong>Proteína:</strong> 51.89 gramos alcanzados (excedente de 1.89 gramos sobre el mínimo de 50).</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_09": (
            "Caso complementario: mezcla industrial de cien kilogramos",
            """
            <div class="grid-2">
              <div class="card">
                <h2>Código en SciPy con A_ub y A_eq</h2>
                <pre>res = <span class="fn">linprog</span>(
    c_mezcla,
    A_ub=np.vstack([-pureza, humedad]),
    b_ub=[<span class="num">-85.0</span>, <span class="num">5.0</span>],
    A_eq=[[<span class="num">1.0</span>, <span class="num">1.0</span>, <span class="num">1.0</span>]],
    b_eq=[<span class="num">100.0</span>],
    method=<span class="str">"highs"</span>,
)</pre>
              </div>
              <div class="card">
                <h2>Mezcla óptima verificada</h2>
                <ul class="bullet">
                  <li><strong>Insumo A (95% pureza):</strong> 33.33 kilogramos.</li>
                  <li><strong>Insumo B (80% pureza):</strong> 66.67 kilogramos.</li>
                  <li><strong>Insumo C (60% pureza):</strong> 0.00 kilogramos.</li>
                  <li><strong>Costo total mínimo:</strong> <strong style="color:#A6E22E;">933.33 dólares</strong>.</li>
                </ul>
              </div>
            </div>
            """,
        ),
        "lamina_10": (
            "Cierre y ejercicios en el cuaderno de Google Colab",
            """
            <div class="grid-2">
              <div class="card" style="border-left: 5px solid #AE81FF;">
                <h2 style="color: #AE81FF;">Síntesis con George Stigler</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #F8F8F2;">
                  Un buen modelo combina rigor algebraico, unidades consistentes y cotas realistas que reflejen las condiciones prácticas de quien toma la decisión.
                </p>
              </div>
              <div class="card" style="border-top: 4px solid #A6E22E;">
                <h2 style="color: #A6E22E;">Practica en el cuaderno</h2>
                <p style="font-size: 24px; line-height: 1.55; color: #CFCFC2;">
                  Abre <strong>03_modelacion_siete_pasos_mezcla.ipynb</strong> y resuelve los ejercicios con cota de 4 porciones y pureza mínima del 90 por ciento.
                </p>
              </div>
            </div>
            """,
        ),
    }
