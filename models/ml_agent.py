"""
Módulo del Agente de Machine Learning (DecisionTreeClassifier).

Reemplaza archivos compilados (.pkl) por código fuente Python puro (.py):
1. Generación de dataset mediante simulaciones automáticas en 6x6.
2. Entrenamiento de DecisionTreeClassifier.
3. Exportación del Árbol de Decisión a código fuente Python (models/arbol_decision_modelo.py)
   100% legible, auditable y explicable ante el docente.
"""

import importlib
import os
import random
import sys
from typing import Callable, List, Optional, Tuple

from sklearn.tree import DecisionTreeClassifier, export_text

try:
    from .game_model import GameModel
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from models.game_model import GameModel


class MLAgent:
    """
    Agente de Machine Learning con Árbol de Decisión expresado en código Python (.py).

    Atributos:
        model_path (str): Ruta hacia el archivo de código Python generado (.py).
        model (Optional[DecisionTreeClassifier]): Clasificador entrenado.
        predict_fn (Optional[Callable[[List[int]], int]]): Función en código Python puro.
    """

    def __init__(
        self, model_path: str = "models/arbol_decision_modelo.py"
    ) -> None:
        self.model_path: str = model_path
        self.model: Optional[DecisionTreeClassifier] = None
        self.predict_fn: Optional[Callable[[List[int]], int]] = None
        self.load_or_train()

    def generate_data(
        self, num_games: int = 1500
    ) -> Tuple[List[List[int]], List[int]]:
        """
        Genera dataset sintético mediante simulaciones en el tablero 6x6.
        Recopila los estados y columnas ganadoras de la IA.
        """
        X: List[List[int]] = []
        y: List[int] = []

        for _ in range(num_games):
            board: List[int] = GameModel.get_initial_board()
            history: List[Tuple[List[int], int]] = []
            turn: int = 1

            while True:
                moves: List[int] = GameModel.get_valid_moves(board)
                if not moves:
                    break

                col: int = random.choice(moves)

                # Si es el turno de la IA (2), registrar estado previo
                if turn == 2:
                    history.append((list(board), col))

                GameModel.drop_piece(board, col, turn)

                # Si la IA gana, guardar historial de jugadas exitosas
                if GameModel.check_win(board, turn):
                    if turn == 2:
                        for b, m in history:
                            X.append(b)
                            y.append(m)
                    break

                # Alternar turno (1 <-> 2)
                turn = 3 - turn

        return X, y

    def export_tree_to_python(
        self, clf: DecisionTreeClassifier, filepath: str, num_samples: int
    ) -> None:
        """
        Exporta el Árbol de Decisión directamente a un archivo de código Python (.py).
        Permite al estudiante abrir el archivo, ver las condiciones if-else
        y explicar la toma de decisiones al docente línea por línea.
        """
        tree_ = clf.tree_

        lines = [
            '"""',
            '====================================================================',
            'ÁRBOL DE DECISIÓN DE MACHINE LEARNING EN CÓDIGO PYTHON PURO (.py)',
            '====================================================================',
            f'Entrenado con {num_samples} muestras obtenidas de partidas simuladas en 6x6.',
            'Este archivo es código Python 100% legible y auditable.',
            'Cada bifurcación representa una decisión táctica según el estado del tablero.',
            '"""',
            '',
            'from typing import List',
            '',
            '',
            'def predecir_jugada_ml(tablero: List[int]) -> int:',
            '    """',
            '    Evalúa el tablero de 36 casillas a través de las ramas del Árbol de Decisión',
            '    y retorna la columna óptima (0 a 5) donde soltar la ficha.',
            '    """',
        ]

        def recurse(node: int, depth: int) -> None:
            indent = "    " * (depth + 1)
            if tree_.feature[node] != -2:  # Nodo interno de decisión
                feat = int(tree_.feature[node])
                thresh = round(float(tree_.threshold[node]), 2)
                col = feat % 6
                fila = feat // 6
                lines.append(f"{indent}# Evaluar Casilla {feat} (Columna {col}, Fila {fila})")
                lines.append(f"{indent}if tablero[{feat}] <= {thresh}:")
                recurse(int(tree_.children_left[node]), depth + 1)
                lines.append(f"{indent}else:")
                recurse(int(tree_.children_right[node]), depth + 1)
            else:  # Nodo hoja con la decisión final
                val = tree_.value[node][0]
                pred_col = int(val.argmax())
                total_votes = int(val.sum())
                confianza = round(float(val[pred_col] / total_votes) * 100, 1) if total_votes > 0 else 100.0
                lines.append(
                    f"{indent}return {pred_col}  # Decisión: Columna {pred_col} "
                    f"(Confianza: {confianza}%, Muestras: {int(val[pred_col])}/{total_votes})"
                )

        recurse(0, 0)

        lines.append('')
        lines.append('__all__ = ["predecir_jugada_ml"]')
        lines.append('')

        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    def train_model(self, num_games: int = 1500) -> None:
        """
        Entrena el DecisionTreeClassifier y genera el archivo de código Python (.py).
        """
        print(f"Simulando {num_games} partidas en tablero 6x6...")
        X, y = self.generate_data(num_games)

        if not X:
            X = [[0] * GameModel.BOARD_SIZE]
            y = [0]

        print(f"Dataset generado: {len(X)} muestras. Entrenando Árbol de Decisión...")
        # Profundidad 6 para un árbol claro, legible y explicable ante el docente
        self.model = DecisionTreeClassifier(max_depth=6, random_state=42)
        self.model.fit(X, y)

        # Exportar directamente a código fuente Python (.py)
        self.export_tree_to_python(self.model, self.model_path, len(X))
        print(f"Código Python del Árbol generado con éxito en: {self.model_path}")

        self._load_python_module()

    def _load_python_module(self) -> None:
        """
        Carga la función predecir_jugada_ml directamente desde el archivo .py generado.
        """
        if os.path.exists(self.model_path):
            try:
                module_name = "models.arbol_decision_modelo"
                if module_name in sys.modules:
                    mod = importlib.reload(sys.modules[module_name])
                else:
                    mod = importlib.import_module(module_name)
                self.predict_fn = getattr(mod, "predecir_jugada_ml", None)
            except Exception as e:
                print(f"Aviso al cargar módulo Python de decisiones: {e}")
                self.predict_fn = None

    def load_or_train(self) -> None:
        """
        Carga el archivo .py del modelo si existe, o ejecuta el entrenamiento.
        """
        if os.path.exists(self.model_path):
            self._load_python_module()
        else:
            self.train_model()

    def get_move(self, board: List[int]) -> Optional[int]:
        """
        Predice la columna óptima en tiempo O(1) ejecutando el código del Árbol (.py).
        """
        valid_moves: List[int] = GameModel.get_valid_moves(board)
        if not valid_moves:
            return None

        # 1. Usar el código Python del árbol generado
        if self.predict_fn is not None:
            try:
                pred = int(self.predict_fn(board))
                if pred in valid_moves:
                    return pred
            except Exception:
                pass

        # 2. Respaldo usando el modelo en memoria si está disponible
        if self.model is not None:
            try:
                pred_model = int(self.model.predict([board])[0])
                if pred_model in valid_moves:
                    return pred_model
            except Exception:
                pass

        return random.choice(valid_moves)

    def get_rules_text(self, max_depth: int = 4) -> str:
        """
        Visualización de reglas del DecisionTreeClassifier en texto.
        """
        if self.model is None:
            return "El modelo está cargado desde el código fuente Python: models/arbol_decision_modelo.py"

        feature_names = [f"Casilla_{i}" for i in range(GameModel.BOARD_SIZE)]
        return export_text(
            self.model,
            feature_names=feature_names,
            max_depth=max_depth,
        )
