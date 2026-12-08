"""Sensibilidad del innegociable de la UE (P2): ¿cuánto tendrían que valorarlo las otras delegaciones para que entre al paquete?"""
import copy, json, os
import foro_global as fg


def sensibilidad_p2(salida="resultados"):
    i = fg.IDS.index("P2"); filas = []
    for w in range(0, 11):
        pesos = copy.deepcopy(fg.PESOS); pesos["EEUU"][i] = w; pesos["ONU"][i] = w
        _, paq, u = fg.mejor_paquete(pesos)[0]
        filas.append({"peso_otros": w, "paquete": list(paq), "utilidad_minima": min(u.values()), "incluye_P2": "P2" in paq})
    umbral = next((f["peso_otros"] for f in filas if f["incluye_P2"]), None)
    os.makedirs(salida, exist_ok=True)
    with open(os.path.join(salida, "sensibilidad_p2.json"), "w", encoding="utf8") as f:
        json.dump({"filas": filas, "umbral": umbral}, f, ensure_ascii=False, indent=1)
    return filas, umbral


if __name__ == "__main__":
    filas, umbral = sensibilidad_p2()
    print("P2 entra al paquete cuando las otras delegaciones le dan peso >=", umbral)
