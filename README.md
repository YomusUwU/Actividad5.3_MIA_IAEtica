# Foro Global de IA — simulación de negociación (Actividad 5.3)

Simulación sencilla del ejercicio «Foro Global» del Tema 5.3 (Marcos legales y normativas internacionales de la IA).
Tres delegaciones —**UE** (AI Act), **EE. UU.** (NIST AI RMF) y **UNESCO/ONU**— negocian tres principios comunes para una hipotética «Ley Global de IA».

Autor: José Antonio Santos Alejandre · Rol asignado en la simulación: **Equipo A: Unión Europea (AI Act)** · Materia: Inteligencia Artificial y su Ética (MIA, Tecnológico Nacional de México, Tijuana)

> Los pesos de cada delegación son una interpretación de los autores a partir de los documentos del tema; no son datos oficiales.

## Cómo funciona
1. Ocho principios candidatos (P1–P8). Cada delegación les asigna un peso de 0 a 10.
2. Un paquete de tres principios da a cada delegación una utilidad (suma de pesos del paquete / suma de sus tres pesos máximos).
3. Se elige el paquete que **maximiza la utilidad mínima** (maximin); se comparan las reglas de Nash y utilitaria.
4. Se estima la robustez perturbando los pesos ±20 % (2 000 repeticiones) y se evalúa qué pasa si una delegación no participa.

## Instalación y ejecución (local)
```bash
git clone https://github.com/YomusUwU/Actividad5.3_MIA_IAEtica.git
cd Actividad5.3_MIA_IAEtica
python -m venv .venv && source .venv/bin/activate      # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python foro_global.py --rol UE --salida resultados
python -m pytest -q                                      # pruebas
```
La salida se guarda en `resultados/resultado_UE.json`. Opciones de `--rol`: `UE`, `EEUU`, `ONU`.

## Despliegue con Docker
```bash
docker build -t foro-global-ia .
docker run --rm -v "$PWD/resultados:/app/resultados" foro-global-ia --rol UE
```

## Publicación en GitHub
```bash
git init && git add . && git commit -m "Foro Global de IA: simulación de negociación"
git branch -M main
git remote add origin https://github.com/YomusUwU/Actividad5.3_MIA_IAEtica.git
git push -u origin main
```
El flujo `.github/workflows/ci.yml` ejecuta las pruebas en cada `push`.

## Estructura
- `foro_global.py`: modelo de negociación, robustez y análisis contrafactual.
- `test_foro.py`: pruebas automáticas.
- `resultados/`: salida de la simulación (JSON) y gráfica.
- `Dockerfile`, `requirements.txt`, `.github/workflows/ci.yml`: despliegue y pruebas.

## Análisis adicional del rol
`python analisis_ue.py` calcula con qué peso tendrían que valorar el principio P2 las otras delegaciones para que entre al paquete; escribe `resultados/sensibilidad_p2.json`.
