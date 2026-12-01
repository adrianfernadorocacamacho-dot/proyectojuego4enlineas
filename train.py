"""
Script de entrenamiento para el agente de Machine Learning (DecisionTreeClassifier).
Ejecutar en la terminal con:
    python train.py [número_de_partidas]
Ejemplo:
    python train.py 2000
"""

import sys
import time
from models.ml_agent import MLAgent


def main() -> None:
    num_partidas: int = 2000
    if len(sys.argv) > 1:
        try:
            num_partidas = int(sys.argv[1])
        except ValueError:
            print("Número de partidas no válido, usando 2000 por defecto.")

    print("=" * 65)
    print("   ENTRENAMIENTO DEL MODELO MACHINE LEARNING (4 EN LÍNEA 6x6)")
    print("=" * 65)
    print(f"Generando dataset con {num_partidas} simulaciones automáticas...")

    t0: float = time.time()
    agent: MLAgent = MLAgent()
    agent.train_model(num_games=num_partidas)
    duracion: float = round(time.time() - t0, 2)

    print("-" * 65)
    print(f"Entrenamiento completado con éxito en {duracion} segundos.")
    print(f"Archivo generado: {agent.model_path}")
    print("=" * 65)
    print("\nPrimeros niveles del Árbol de Decisión (DecisionTreeClassifier):")
    print(agent.get_rules_text(max_depth=3))


if __name__ == "__main__":
    main()
