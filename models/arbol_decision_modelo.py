"""
====================================================================
ÁRBOL DE DECISIÓN DE MACHINE LEARNING EN CÓDIGO PYTHON PURO (.py)
====================================================================
Entrenado con 9446 muestras obtenidas de partidas simuladas en 6x6.
Este archivo es código Python 100% legible y auditable.
Cada bifurcación representa una decisión táctica según el estado del tablero.
"""

from typing import List


def predecir_jugada_ml(tablero: List[int]) -> int:
    """
    Evalúa el tablero de 36 casillas a través de las ramas del Árbol de Decisión
    y retorna la columna óptima (0 a 5) donde soltar la ficha.
    """
    # Evaluar Casilla 3 (Columna 3, Fila 0)
    if tablero[3] <= 0.5:
        # Evaluar Casilla 4 (Columna 4, Fila 0)
        if tablero[4] <= 0.5:
            # Evaluar Casilla 2 (Columna 2, Fila 0)
            if tablero[2] <= 0.5:
                # Evaluar Casilla 1 (Columna 1, Fila 0)
                if tablero[1] <= 0.5:
                    # Evaluar Casilla 0 (Columna 0, Fila 0)
                    if tablero[0] <= 0.5:
                        # Evaluar Casilla 5 (Columna 5, Fila 0)
                        if tablero[5] <= 0.5:
                            return 2  # Decisión: Columna 2 (Confianza: 18.5%, Muestras: 1411/7631)
                        else:
                            return 2  # Decisión: Columna 2 (Confianza: 22.9%, Muestras: 41/179)
                    else:
                        # Evaluar Casilla 9 (Columna 3, Fila 1)
                        if tablero[9] <= 0.5:
                            return 3  # Decisión: Columna 3 (Confianza: 29.4%, Muestras: 50/170)
                        else:
                            return 4  # Decisión: Columna 4 (Confianza: 33.3%, Muestras: 12/36)
                else:
                    # Evaluar Casilla 5 (Columna 5, Fila 0)
                    if tablero[5] <= 0.5:
                        # Evaluar Casilla 13 (Columna 1, Fila 2)
                        if tablero[13] <= 1.5:
                            return 3  # Decisión: Columna 3 (Confianza: 27.4%, Muestras: 34/124)
                        else:
                            return 4  # Decisión: Columna 4 (Confianza: 26.8%, Muestras: 26/97)
                    else:
                        # Evaluar Casilla 5 (Columna 5, Fila 0)
                        if tablero[5] <= 1.5:
                            return 3  # Decisión: Columna 3 (Confianza: 66.7%, Muestras: 12/18)
                        else:
                            return 4  # Decisión: Columna 4 (Confianza: 50.0%, Muestras: 3/6)
            else:
                # Evaluar Casilla 10 (Columna 4, Fila 1)
                if tablero[10] <= 0.5:
                    # Evaluar Casilla 30 (Columna 0, Fila 5)
                    if tablero[30] <= 1.5:
                        # Evaluar Casilla 0 (Columna 0, Fila 0)
                        if tablero[0] <= 1.5:
                            return 4  # Decisión: Columna 4 (Confianza: 34.7%, Muestras: 35/101)
                        else:
                            return 4  # Decisión: Columna 4 (Confianza: 77.8%, Muestras: 7/9)
                    else:
                        # Evaluar Casilla 0 (Columna 0, Fila 0)
                        if tablero[0] <= 0.5:
                            return 0  # Decisión: Columna 0 (Confianza: 25.3%, Muestras: 24/95)
                        else:
                            return 3  # Decisión: Columna 3 (Confianza: 50.0%, Muestras: 5/10)
                else:
                    # Evaluar Casilla 33 (Columna 3, Fila 5)
                    if tablero[33] <= 1.5:
                        # Evaluar Casilla 7 (Columna 1, Fila 1)
                        if tablero[7] <= 0.5:
                            return 1  # Decisión: Columna 1 (Confianza: 66.7%, Muestras: 10/15)
                        else:
                            return 0  # Decisión: Columna 0 (Confianza: 30.8%, Muestras: 4/13)
                    else:
                        # Evaluar Casilla 14 (Columna 2, Fila 2)
                        if tablero[14] <= 1.5:
                            return 1  # Decisión: Columna 1 (Confianza: 33.3%, Muestras: 4/12)
                        else:
                            return 3  # Decisión: Columna 3 (Confianza: 83.3%, Muestras: 10/12)
        else:
            # Evaluar Casilla 5 (Columna 5, Fila 0)
            if tablero[5] <= 0.5:
                # Evaluar Casilla 8 (Columna 2, Fila 1)
                if tablero[8] <= 0.5:
                    # Evaluar Casilla 7 (Columna 1, Fila 1)
                    if tablero[7] <= 0.5:
                        # Evaluar Casilla 10 (Columna 4, Fila 1)
                        if tablero[10] <= 1.5:
                            return 3  # Decisión: Columna 3 (Confianza: 27.7%, Muestras: 26/94)
                        else:
                            return 2  # Decisión: Columna 2 (Confianza: 34.2%, Muestras: 25/73)
                    else:
                        # Evaluar Casilla 0 (Columna 0, Fila 0)
                        if tablero[0] <= 0.5:
                            return 0  # Decisión: Columna 0 (Confianza: 30.2%, Muestras: 19/63)
                        else:
                            return 2  # Decisión: Columna 2 (Confianza: 44.4%, Muestras: 8/18)
                else:
                    # Evaluar Casilla 15 (Columna 3, Fila 2)
                    if tablero[15] <= 0.5:
                        # Evaluar Casilla 23 (Columna 5, Fila 3)
                        if tablero[23] <= 1.5:
                            return 5  # Decisión: Columna 5 (Confianza: 34.6%, Muestras: 18/52)
                        else:
                            return 3  # Decisión: Columna 3 (Confianza: 47.8%, Muestras: 11/23)
                    else:
                        # Evaluar Casilla 9 (Columna 3, Fila 1)
                        if tablero[9] <= 1.5:
                            return 5  # Decisión: Columna 5 (Confianza: 71.4%, Muestras: 10/14)
                        else:
                            return 1  # Decisión: Columna 1 (Confianza: 57.1%, Muestras: 4/7)
            else:
                # Evaluar Casilla 2 (Columna 2, Fila 0)
                if tablero[2] <= 0.5:
                    # Evaluar Casilla 1 (Columna 1, Fila 0)
                    if tablero[1] <= 0.5:
                        # Evaluar Casilla 13 (Columna 1, Fila 2)
                        if tablero[13] <= 1.5:
                            return 1  # Decisión: Columna 1 (Confianza: 50.0%, Muestras: 12/24)
                        else:
                            return 3  # Decisión: Columna 3 (Confianza: 55.6%, Muestras: 5/9)
                    else:
                        # Evaluar Casilla 20 (Columna 2, Fila 3)
                        if tablero[20] <= 0.5:
                            return 2  # Decisión: Columna 2 (Confianza: 75.0%, Muestras: 6/8)
                        else:
                            return 3  # Decisión: Columna 3 (Confianza: 63.6%, Muestras: 7/11)
                else:
                    # Evaluar Casilla 9 (Columna 3, Fila 1)
                    if tablero[9] <= 1.5:
                        # Evaluar Casilla 32 (Columna 2, Fila 5)
                        if tablero[32] <= 1.5:
                            return 3  # Decisión: Columna 3 (Confianza: 75.0%, Muestras: 6/8)
                        else:
                            return 3  # Decisión: Columna 3 (Confianza: 100.0%, Muestras: 15/15)
                    else:
                        return 1  # Decisión: Columna 1 (Confianza: 100.0%, Muestras: 1/1)
    else:
        # Evaluar Casilla 0 (Columna 0, Fila 0)
        if tablero[0] <= 0.5:
            # Evaluar Casilla 4 (Columna 4, Fila 0)
            if tablero[4] <= 0.5:
                # Evaluar Casilla 5 (Columna 5, Fila 0)
                if tablero[5] <= 0.5:
                    # Evaluar Casilla 1 (Columna 1, Fila 0)
                    if tablero[1] <= 0.5:
                        # Evaluar Casilla 20 (Columna 2, Fila 3)
                        if tablero[20] <= 0.5:
                            return 1  # Decisión: Columna 1 (Confianza: 28.6%, Muestras: 30/105)
                        else:
                            return 5  # Decisión: Columna 5 (Confianza: 25.2%, Muestras: 29/115)
                    else:
                        # Evaluar Casilla 31 (Columna 1, Fila 5)
                        if tablero[31] <= 1.5:
                            return 5  # Decisión: Columna 5 (Confianza: 38.5%, Muestras: 5/13)
                        else:
                            return 0  # Decisión: Columna 0 (Confianza: 62.5%, Muestras: 15/24)
                else:
                    # Evaluar Casilla 32 (Columna 2, Fila 5)
                    if tablero[32] <= 0.5:
                        return 1  # Decisión: Columna 1 (Confianza: 100.0%, Muestras: 2/2)
                    else:
                        # Evaluar Casilla 32 (Columna 2, Fila 5)
                        if tablero[32] <= 1.5:
                            return 4  # Decisión: Columna 4 (Confianza: 58.3%, Muestras: 14/24)
                        else:
                            return 0  # Decisión: Columna 0 (Confianza: 31.6%, Muestras: 12/38)
            else:
                # Evaluar Casilla 2 (Columna 2, Fila 0)
                if tablero[2] <= 0.5:
                    # Evaluar Casilla 24 (Columna 0, Fila 4)
                    if tablero[24] <= 1.5:
                        # Evaluar Casilla 5 (Columna 5, Fila 0)
                        if tablero[5] <= 0.5:
                            return 0  # Decisión: Columna 0 (Confianza: 40.0%, Muestras: 6/15)
                        else:
                            return 2  # Decisión: Columna 2 (Confianza: 100.0%, Muestras: 4/4)
                    else:
                        # Evaluar Casilla 27 (Columna 3, Fila 4)
                        if tablero[27] <= 1.5:
                            return 0  # Decisión: Columna 0 (Confianza: 50.0%, Muestras: 4/8)
                        else:
                            return 0  # Decisión: Columna 0 (Confianza: 100.0%, Muestras: 7/7)
                else:
                    # Evaluar Casilla 13 (Columna 1, Fila 2)
                    if tablero[13] <= 0.5:
                        # Evaluar Casilla 18 (Columna 0, Fila 3)
                        if tablero[18] <= 1.5:
                            return 0  # Decisión: Columna 0 (Confianza: 57.1%, Muestras: 4/7)
                        else:
                            return 1  # Decisión: Columna 1 (Confianza: 100.0%, Muestras: 3/3)
                    else:
                        return 0  # Decisión: Columna 0 (Confianza: 100.0%, Muestras: 3/3)
        else:
            # Evaluar Casilla 5 (Columna 5, Fila 0)
            if tablero[5] <= 0.5:
                # Evaluar Casilla 22 (Columna 4, Fila 3)
                if tablero[22] <= 0.5:
                    # Evaluar Casilla 34 (Columna 4, Fila 5)
                    if tablero[34] <= 0.5:
                        return 2  # Decisión: Columna 2 (Confianza: 100.0%, Muestras: 1/1)
                    else:
                        # Evaluar Casilla 26 (Columna 2, Fila 4)
                        if tablero[26] <= 0.5:
                            return 5  # Decisión: Columna 5 (Confianza: 50.0%, Muestras: 2/4)
                        else:
                            return 4  # Decisión: Columna 4 (Confianza: 75.0%, Muestras: 6/8)
                else:
                    # Evaluar Casilla 17 (Columna 5, Fila 2)
                    if tablero[17] <= 0.5:
                        # Evaluar Casilla 13 (Columna 1, Fila 2)
                        if tablero[13] <= 1.5:
                            return 1  # Decisión: Columna 1 (Confianza: 37.9%, Muestras: 11/29)
                        else:
                            return 5  # Decisión: Columna 5 (Confianza: 77.8%, Muestras: 7/9)
                    else:
                        # Evaluar Casilla 2 (Columna 2, Fila 0)
                        if tablero[2] <= 1.0:
                            return 2  # Decisión: Columna 2 (Confianza: 47.8%, Muestras: 11/23)
                        else:
                            return 5  # Decisión: Columna 5 (Confianza: 100.0%, Muestras: 3/3)
            else:
                # Evaluar Casilla 10 (Columna 4, Fila 1)
                if tablero[10] <= 0.5:
                    # Evaluar Casilla 19 (Columna 1, Fila 3)
                    if tablero[19] <= 1.5:
                        # Evaluar Casilla 22 (Columna 4, Fila 3)
                        if tablero[22] <= 1.5:
                            return 4  # Decisión: Columna 4 (Confianza: 100.0%, Muestras: 7/7)
                        else:
                            return 4  # Decisión: Columna 4 (Confianza: 66.7%, Muestras: 4/6)
                    else:
                        # Evaluar Casilla 2 (Columna 2, Fila 0)
                        if tablero[2] <= 0.5:
                            return 2  # Decisión: Columna 2 (Confianza: 70.0%, Muestras: 7/10)
                        else:
                            return 4  # Decisión: Columna 4 (Confianza: 100.0%, Muestras: 3/3)
                else:
                    # Evaluar Casilla 2 (Columna 2, Fila 0)
                    if tablero[2] <= 0.5:
                        # Evaluar Casilla 25 (Columna 1, Fila 4)
                        if tablero[25] <= 0.5:
                            return 1  # Decisión: Columna 1 (Confianza: 50.0%, Muestras: 1/2)
                        else:
                            return 2  # Decisión: Columna 2 (Confianza: 90.5%, Muestras: 19/21)
                    else:
                        return 1  # Decisión: Columna 1 (Confianza: 100.0%, Muestras: 4/4)

__all__ = ["predecir_jugada_ml"]
