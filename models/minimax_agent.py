"""
Módulo del agente inteligente Minimax con Backtracking y Heurística.


- Exploración recursiva del árbol de decisiones.
- Mecanismo de Backtracking garantizado con GameModel.undo_move().
- Agente de alto rendimiento / imbatible (evaluación heurística).
"""

import math
from typing import Any, Dict, List, Optional, Tuple, Union

import os
import sys
try:
    from arbolBinario.ClaseArbolBinario import ArbolBinario
    from arbolBinario.Jugada import Jugada
    from .game_model import GameModel
except ImportError:
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    sys.path.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "arbolBinario"))
    from arbolBinario.ClaseArbolBinario import ArbolBinario
    from arbolBinario.Jugada import Jugada
    from models.game_model import GameModel



class MinimaxAgent:
    """
    Agente que utiliza Búsqueda Exhaustiva con Backtracking y Árbol Binario.

    Atributos:
        nodes_evaluated (int): Contador de estados evaluados en el turno.
        arbol_decisiones (Optional[ArbolBinario]): Estructura tradicional.
    """

    def __init__(self) -> None:
        self.nodes_evaluated: int = 0
        self.arbol_decisiones: Optional[ArbolBinario] = None
        self.last_board: Optional[List[int]] = None

    def get_best_move(
        self, board: List[int], depth: int = 3
    ) -> Tuple[Optional[int], int]:
        """
        Calcula la mejor columna e inserta jugadas en el ArbolBinario.

        Args:
            board (List[int]): Tablero de 36 posiciones.
            depth (int, optional): Profundidad de búsqueda. Por defecto 3.

        Returns:
            Tuple[Optional[int], int]: Columna óptima y nodos evaluados.
        """
        self.nodes_evaluated = 0
        self.last_board = list(board)
        valid_moves: List[int] = GameModel.get_valid_moves(board)

        if not valid_moves:
            return None, 0

        self.arbol_decisiones = ArbolBinario()

        # Priorizar columnas centrales (2 y 3 tienen mayor potencial táctico)
        valid_moves.sort(key=lambda c: abs(c - 2.5))

        # Construcción del Árbol Binario evaluando todas las posibles jugadas
        for col in valid_moves:
            # 1. Victoria inmediata para IA (2)
            GameModel.drop_piece(board, col, 2)
            if GameModel.check_win(board, 2):
                score = 1000.0
                GameModel.undo_move(board, col)
                self.nodes_evaluated += 1
            else:
                GameModel.undo_move(board, col)
                # 2. Bloqueo inmediato del rival (1)
                GameModel.drop_piece(board, col, 1)
                if GameModel.check_win(board, 1):
                    score = 900.0
                    GameModel.undo_move(board, col)
                    self.nodes_evaluated += 1
                else:
                    GameModel.undo_move(board, col)
                    # 3. Búsqueda Minimax con Backtracking
                    GameModel.drop_piece(board, col, 2)
                    score = float(self.minimax(board, depth - 1, False))
                    GameModel.undo_move(board, col)  # Backtracking

            # Insertar en el Árbol Binario tradicional
            jugada = Jugada(puntaje=score, columna=col)
            self.arbol_decisiones.insertar(jugada)

        # Obtener el máximo del Árbol Binario de Búsqueda
        mejor: Optional[Jugada] = self.arbol_decisiones.obtenerMayor()
        best_col: int = mejor.columna if mejor is not None else valid_moves[0]

        return best_col, self.nodes_evaluated

    def get_game_tree(
        self, board: List[int], best_col: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Construye el Árbol de Juego Minimax visual (Game Tree) con mini tableros 6x6,
        niveles MAX/MIN y evaluaciones visuales idéntico a los visualizadores de árboles de juego.
        """
        valid_moves_root = GameModel.get_valid_moves(board)

        level_1_children = []
        best_score = -math.inf

        for c1 in valid_moves_root:
            b1 = list(board)
            GameModel.drop_piece(b1, c1, 2)
            is_win_1 = GameModel.check_win(b1, 2)
            is_draw_1 = GameModel.is_draw(b1)

            if is_win_1:
                s1 = 1000.0
            else:
                b1_temp = list(board)
                GameModel.drop_piece(b1_temp, c1, 1)
                if GameModel.check_win(b1_temp, 1):
                    s1 = 900.0
                else:
                    s1 = float(self.minimax(list(b1), depth=2, is_maximizing=False))

            best_score = max(best_score, s1)

            # Nivel 2 (MIN: Posibles respuestas del jugador humano)
            level_2_children = []
            if not is_win_1 and not is_draw_1:
                valid_moves_c1 = GameModel.get_valid_moves(b1)
                for c2 in valid_moves_c1:
                    b2 = list(b1)
                    GameModel.drop_piece(b2, c2, 1)
                    is_win_2 = GameModel.check_win(b2, 1)
                    if is_win_2:
                        s2 = -1000.0
                    else:
                        s2 = float(self.evaluate_board(b2))

                    level_2_children.append({
                        "id": f"n_{c1}_{c2}",
                        "depth": 2,
                        "level_name": "MAX",
                        "player": 1,
                        "col": c2,
                        "score": round(s2, 1),
                        "badge": "+" if s2 > 0 else ("-" if s2 < 0 else "="),
                        "board": b2,
                        "is_best": False,
                        "children": [],
                    })

                if level_2_children:
                    min_child = min(level_2_children, key=lambda n: n["score"])
                    min_child["is_best"] = True

            level_1_children.append({
                "id": f"n_{c1}",
                "depth": 1,
                "level_name": "MIN",
                "player": 2,
                "col": c1,
                "score": round(s1, 1),
                "badge": "+" if s1 > 0 else ("-" if s1 < 0 else "="),
                "board": b1,
                "is_best": (c1 == best_col),
                "children": level_2_children,
            })

        level_1_children.sort(key=lambda n: n["col"])

        root_node = {
            "id": "root",
            "depth": 0,
            "level_name": "MAX",
            "player": None,
            "col": None,
            "score": round(best_score if best_score != -math.inf else 0.0, 1),
            "badge": "+" if best_score > 0 else ("-" if best_score < 0 else "="),
            "board": list(board),
            "is_best": True,
            "children": level_1_children,
        }

        total_game_nodes = 1 + len(level_1_children) + sum(len(c["children"]) for c in level_1_children)

        return {
            "tree": root_node,
            "total_nodes": total_game_nodes,
            "depth": 2,
            "best_col": best_col,
        }

    def get_tree_info(
        self, best_col: Optional[int] = None, board: Optional[List[int]] = None
    ) -> Dict[str, Any]:
        """
        Retorna la representación jerárquica y estadísticas del ArbolBinario
        y el Árbol de Juego Minimax para su visualización gráfica en el frontend.
        """
        curr_board = board if board is not None else (self.last_board or GameModel.get_initial_board())

        if self.arbol_decisiones is None or self.arbol_decisiones.isVacio():
            return {
                "root": None,
                "altura": 0,
                "cantidad_nodos": 0,
                "in_orden": [],
                "amplitud": [],
                "mejor_col": None,
                "jugadas": [],
                "game_tree": self.get_game_tree(curr_board, best_col),
            }

        def serialize_node(nodo: Any) -> Optional[Dict[str, Any]]:
            if nodo is None:
                return None
            jugada: Jugada = nodo.getValor()
            return {
                "columna": jugada.columna,
                "puntaje": round(float(jugada.puntaje), 2),
                "es_mejor": (jugada.columna == best_col),
                "izq": serialize_node(nodo.getHijoIzquierdo()),
                "der": serialize_node(nodo.getHijoDerecho()),
            }

        in_orden_jugadas = self.arbol_decisiones.inOrden()
        amplitud_jugadas = self.arbol_decisiones.amplitud()

        jugadas_list = [
            {
                "columna": j.columna,
                "puntaje": round(float(j.puntaje), 2),
                "es_mejor": (j.columna == best_col),
            }
            for j in in_orden_jugadas
        ]

        return {
            "root": serialize_node(self.arbol_decisiones.getRaiz()),
            "altura": self.arbol_decisiones.altura(),
            "cantidad_nodos": self.arbol_decisiones.cantidadNodos(),
            "in_orden": [
                {"col": j.columna, "pts": round(float(j.puntaje), 1)}
                for j in in_orden_jugadas
            ],
            "amplitud": [
                {"col": j.columna, "pts": round(float(j.puntaje), 1)}
                for j in amplitud_jugadas
            ],
            "mejor_col": best_col,
            "jugadas": jugadas_list,
            "game_tree": self.get_game_tree(curr_board, best_col),
        }

    def trace_backtracking(self, board: List[int], depth: int = 2) -> None:
        """
        Imprime en consola la traza de llamadas recursivas y backtracking.
        (Recomendación metodológica de la Semana 2 del docente).
        """
        print("\n" + "=" * 70)
        print(
            f"--- TRAZA DE RECURSIÓN Y BACKTRACKING (Prof: {depth}) ---")
        print("=" * 70)

        def _rec_trace(
            current_board: List[int], d: int, is_max: bool, indent: str = ""
        ) -> float:
            player_name = "IA" if is_max else "Humano"
            piece = 2 if is_max else 1

            if GameModel.check_win(current_board, 2):
                print(f"{indent}[TERMINAL] IA gana (+1000). Retornando.")
                return 1000.0 + d
            if GameModel.check_win(current_board, 1):
                print(f"{indent}[TERMINAL] Humano gana (-1000). Retornando.")
                return -1000.0 - d
            if GameModel.is_draw(current_board):
                print(f"{indent}[TERMINAL] Empate (0).")
                return 0.0
            if d == 0:
                h = float(self.evaluate_board(current_board))
                print(f"{indent}[HOJA] Profundidad 0 -> Heurística: {h}")
                return h

            valid = GameModel.get_valid_moves(current_board)
            best = -math.inf if is_max else math.inf

            for c in valid:
                print(f"{indent}--> [{player_name}] drop_piece(col={c})")
                GameModel.drop_piece(current_board, c, piece)

                score = _rec_trace(
                    current_board, d - 1, not is_max, indent + "    ")

                print(
                    f"{indent}<-- [BACKTRACKING] undo({c}): Score={score}")
                GameModel.undo_move(current_board, c)

                if is_max:
                    best = max(best, score)
                else:
                    best = min(best, score)

            print(f"{indent}<= Subárbol para {player_name}: Puntaje = {best}")
            return best

        _rec_trace(list(board), depth, True, "")
        print("=" * 70)

    def evaluate_window(self, window: List[int], piece: int) -> int:
        """
        Evalúa un segmento de 4 casillas asignando puntuaciones tácticas.
        """
        score = 0
        opp_piece = 1 if piece == 2 else 2

        count_piece = window.count(piece)
        count_empty = window.count(0)
        count_opp = window.count(opp_piece)

        if count_piece == 4:
            score += 100
        elif count_piece == 3 and count_empty == 1:
            score += 10
        elif count_piece == 2 and count_empty == 2:
            score += 2

        if count_opp == 3 and count_empty == 1:
            score -= 8  # Penalizar fuertemente amenazas del rival

        return score

    def evaluate_board(self, board: List[int]) -> int:
        """
        Heurística de evaluación posicional completa para tablero 6x6.
        """
        score = 0
        cols = GameModel.COLS
        rows = GameModel.ROWS

        # Ponderación de control central
        for r in range(rows):
            for c in [2, 3]:
                if board[r * cols + c] == 2:
                    score += 3
                elif board[r * cols + c] == 1:
                    score -= 3

        # Ventanas Horizontales
        for r in range(rows):
            for c in range(cols - 3):
                window = [board[r * cols + c + i] for i in range(4)]
                score += self.evaluate_window(window, 2)

        # Ventanas Verticales
        for r in range(rows - 3):
            for c in range(cols):
                window = [board[(r + i) * cols + c] for i in range(4)]
                score += self.evaluate_window(window, 2)

        # Ventanas Diagonales (\)
        for r in range(rows - 3):
            for c in range(cols - 3):
                window = [board[(r + i) * cols + c + i] for i in range(4)]
                score += self.evaluate_window(window, 2)

        # Ventanas Diagonales (/)
        for r in range(rows - 3):
            for c in range(3, cols):
                window = [board[(r + i) * cols + c - i] for i in range(4)]
                score += self.evaluate_window(window, 2)

        return score

    def minimax(
        self, board: List[int], depth: int, is_maximizing: bool
    ) -> Union[int, float]:
        """
        Minimax tradicional con Backtracking y evaluación heurística.
        """
        self.nodes_evaluated += 1

        if GameModel.check_win(board, 2):
            return 1000 + depth
        if GameModel.check_win(board, 1):
            return -1000 - depth
        if GameModel.is_draw(board):
            return 0
        if depth == 0:
            return self.evaluate_board(board)

        valid_moves: List[int] = GameModel.get_valid_moves(board)

        if is_maximizing:
            best_score: float = -math.inf
            for col in valid_moves:
                GameModel.drop_piece(board, col, 2)
                score = self.minimax(board, depth - 1, False)
                GameModel.undo_move(board, col)  # Backtracking
                best_score = max(best_score, score)
            return best_score
        else:
            best_score = math.inf
            for col in valid_moves:
                GameModel.drop_piece(board, col, 1)
                score = self.minimax(board, depth - 1, True)
                GameModel.undo_move(board, col)  # Backtracking
                best_score = min(best_score, score)
            return best_score

