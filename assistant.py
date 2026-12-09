"""Interpreta resultados sintéticos de TrendScope en lenguaje cotidiano."""

import argparse
import json
import re
import unicodedata
from pathlib import Path


def responder(pregunta, analisis):
    normalizada = unicodedata.normalize("NFKD", pregunta.casefold())
    sin_tildes = "".join(letra for letra in normalizada if not unicodedata.combining(letra))
    palabras = set(re.findall(r"\w+", sin_tildes))
    variables = analisis["variables"]
    elegidas = [nombre for nombre in variables if nombre in palabras]
    if not elegidas:
        return "Consultá por temperatura o precipitación."

    alfa = analisis["alfa"]
    respuestas = []
    for nombre in elegidas:
        resultado = variables[nombre]
        pendiente = resultado["pendiente"]
        p = resultado["valor_p"]
        etiqueta = "precipitación" if nombre == "precipitacion" else nombre
        tendencia = "aumentó" if pendiente > 0 else "disminuyó"
        cambio = (
            f"{tendencia} a razón de {abs(pendiente):g} {resultado['unidad']}"
            if pendiente else "tuvo una pendiente estimada igual a cero"
        )
        evidencia = (
            "El resultado supera el umbral de significancia."
            if p < alfa else "La evidencia no alcanza el umbral de significancia."
        )
        respuestas.append(
            f"En {analisis['region']} ({analisis['periodo']}), {etiqueta} {cambio}. "
            f"{evidencia} (p = {p:g}, alfa = {alfa:g})."
        )
    return "\n".join(respuestas)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pregunta", help="Consulta sobre temperatura o precipitación")
    args = parser.parse_args()
    archivo = Path(__file__).with_name("analisis.json")
    analisis = json.loads(archivo.read_text(encoding="utf-8"))
    print("Demostración con datos sintéticos.")
    print(responder(args.pregunta, analisis))


if __name__ == "__main__":
    main()
