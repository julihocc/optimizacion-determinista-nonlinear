"""Genera una muestra de audio con acentos diferenciados y glosario fonético."""

from __future__ import annotations

import asyncio
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import edge_tts

REPO_ROOT = Path(__file__).resolve().parent.parent
MAPA_VOCES_PATH = REPO_ROOT / "diseno" / "mapa-de-voces-edge-tts.json"
SALIDA_DIR = Path(r"E:\Grabaciones\NonLinear Academy\optimizacion-determinista\pruebas-voces")

ESCENA_PRUEBA: list[tuple[str, str]] = [
    (
        "rebeca_guber",
        "Bienvenidos a NonLinear Academy. Soy la Doctora Rebeca Guber. Desde "
        "los días de nuestra computadora Clementina hasta hoy, optimizar "
        "siempre ha unido rigor matemático y cómputo reproducible.",
    ),
    (
        "valeria",
        "Antes de abrir la computadora, Doctora, quiero asegurarme de entender "
        "la geometría del problema lineal: por qué los vértices de un poliedro "
        "convexo concentran las soluciones óptimas cuando el conjunto es acotado.",
    ),
    (
        "mateo",
        "Y en cuanto tengamos la formulación lista, yo la paso a Python dentro "
        "de Google Colab. Podemos probar el mismo modelo con SciPy, Pyomo "
        "usando el motor HiGHS, Google OR-Tools y NetworkX para redes.",
    ),
    (
        "george_dantzig",
        "En mil novecientos cuarenta y siete, resolver un tablero simplex nos "
        "tomaba semanas con calculadoras mecánicas. Ver que HiGHS lo resuelve "
        "en milisegundos todavía me parece un pequeño milagro.",
    ),
]


def _cargar_config_personaje(mapa: dict, clave: str) -> dict:
    if clave in mapa["elenco_fijo"]:
        return mapa["elenco_fijo"][clave]
    if clave in mapa["invitados_historicos"]:
        return mapa["invitados_historicos"][clave]
    raise KeyError(f"Personaje no encontrado en mapa de voces: {clave}")


def aplicar_glosario_fonetico(texto: str, glosario: dict[str, str]) -> str:
    """Reemplaza términos técnicos por su adaptación fonética antes de sintetizar."""
    resultado = texto
    for termino in sorted(glosario, key=len, reverse=True):
        patron = rf"(?<!\w){re.escape(termino)}(?!\w)"
        resultado = re.sub(patron, glosario[termino], resultado, flags=re.IGNORECASE)
    return resultado


async def _sintetizar_segmento(
    semaforo: asyncio.Semaphore,
    texto: str,
    voice: str,
    rate: str,
    pitch: str,
    destino: Path,
    reintentos: int = 3,
) -> None:
    async with semaforo:
        ultimo_error: Exception | None = None
        for intento in range(1, reintentos + 1):
            try:
                comunicador = edge_tts.Communicate(
                    text=texto,
                    voice=voice,
                    rate=rate,
                    pitch=pitch,
                )
                await comunicador.save(str(destino))
                return
            except Exception as exc:  # noqa: BLE001
                ultimo_error = exc
                if intento < reintentos:
                    await asyncio.sleep(1.0 * intento)
        raise RuntimeError(f"Fallo al sintetizar con {voice}: {ultimo_error}")


def _concatenar_con_pausas(segmentos: list[Path], salida: Path, pausa_seg: float = 0.35) -> None:
    if not segmentos:
        raise ValueError("No hay segmentos para concatenar.")

    cmd: list[str] = ["ffmpeg", "-y"]
    for seg in segmentos:
        cmd.extend(["-i", str(seg)])

    filtros: list[str] = []
    entradas_concat: list[str] = []
    total = len(segmentos)
    for idx in range(total):
        if idx < total - 1:
            filtros.append(f"[{idx}:a]apad=pad_dur={pausa_seg:.2f}[a{idx}]")
            entradas_concat.append(f"[a{idx}]")
        else:
            entradas_concat.append(f"[{idx}:a]")

    concat_expr = "".join(entradas_concat) + f"concat=n={total}:v=0:a=1[raw]"
    filtros.append(concat_expr)
    filtros.append("[raw]loudnorm=I=-16:TP=-1.5:LRA=11[out]")

    cmd.extend(
        [
            "-filter_complex",
            ";".join(filtros),
            "-map",
            "[out]",
            "-c:a",
            "libmp3lame",
            "-b:a",
            "192k",
            str(salida),
        ]
    )

    resultado = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if resultado.returncode != 0:
        raise RuntimeError(f"ffmpeg falló ({resultado.returncode}): {resultado.stderr}")


async def main() -> None:
    mapa = json.loads(MAPA_VOCES_PATH.read_text(encoding="utf-8"))
    glosario = mapa.get("glosario_fonetico_base", {})
    SALIDA_DIR.mkdir(parents=True, exist_ok=True)

    semaforo = asyncio.Semaphore(int(mapa["politica_voces"]["concurrencia_maxima"]))
    reintentos = int(mapa["politica_voces"]["reintentos_por_segmento"])

    tmp_dir = Path(tempfile.mkdtemp(prefix="nl_voces_"))
    try:
        tareas = []
        rutas_segmentos: list[Path] = []
        for indice, (clave, texto) in enumerate(ESCENA_PRUEBA, start=1):
            cfg = _cargar_config_personaje(mapa, clave)
            texto_fonetico = aplicar_glosario_fonetico(texto, glosario)
            print(f"[{clave} | {cfg['voice']}] {texto_fonetico}")
            seg_path = tmp_dir / f"{indice:02d}_{clave}.mp3"
            rutas_segmentos.append(seg_path)
            tareas.append(
                _sintetizar_segmento(
                    semaforo=semaforo,
                    texto=texto_fonetico,
                    voice=cfg["voice"],
                    rate=cfg["rate"],
                    pitch=cfg["pitch"],
                    destino=seg_path,
                    reintentos=reintentos,
                )
            )
        await asyncio.gather(*tareas)
        salida = SALIDA_DIR / "muestra_voces_acentos.mp3"
        _concatenar_con_pausas(rutas_segmentos, salida)
        print(f"Generado: {salida}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    asyncio.run(main())
