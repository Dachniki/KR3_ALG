"""
Рабочая тетрадь №13. Равновесие Нэша и смешанные стратегии.
Зависимость для полного поиска смешанных равновесий: pip install nashpy numpy
Запуск: python workbook_13.py
"""
import numpy as np

def pure_nash(A, B):
    """Возвращает индексы всех чистых равновесий Нэша (нумерация с 1)."""
    A, B = np.asarray(A, float), np.asarray(B, float)
    result = []
    for i in range(A.shape[0]):
        for j in range(A.shape[1]):
            best_a = A[i, j] >= A[:, j].max()
            best_b = B[i, j] >= B[i, :].max()
            if best_a and best_b:
                result.append((i + 1, j + 1, (A[i, j], B[i, j])))
    return result

def dominated_rows(A):
    """Строго доминируемые чистые стратегии игрока A."""
    A = np.asarray(A, float)
    return [i + 1 for i in range(A.shape[0])
            if any(np.all(A[k] > A[i]) for k in range(A.shape[0]) if k != i)]

def dominated_columns(B):
    """Строго доминируемые чистые стратегии игрока B."""
    B = np.asarray(B, float)
    return [j + 1 for j in range(B.shape[1])
            if any(np.all(B[:, k] > B[:, j]) for k in range(B.shape[1]) if k != j)]

def mixed_2x2(A, B):
    """Смешанное равновесие 2x2 через безразличие; возвращает p(A1), q(B1)."""
    A, B = np.asarray(A, float), np.asarray(B, float)
    a, b, c, d = A[0,0], A[0,1], A[1,0], A[1,1]
    e, f, g, h = B[0,0], B[0,1], B[1,0], B[1,1]
    den_q = a - b - c + d
    den_p = e - f - g + h
    if abs(den_q) < 1e-12 or abs(den_p) < 1e-12:
        return None
    q = (d - c) / den_q
    p = (h - f) / den_p
    if 0 < p < 1 and 0 < q < 1:
        return p, 1-p, q, 1-q
    return None

def main():
    print("Задание 1. Матрица из рисунка")
    A1 = [[4, 1], [3, 2]]
    B1 = [[3, 4], [1, 2]]
    print("Чистые NE:", pure_nash(A1, B1))
    print("Доминируемые строки A:", dominated_rows(A1))
    print("Доминируемые столбцы B:", dominated_columns(B1))
    print("Полностью смешанного NE нет: у B второй столбец строго доминирует первый.")

    print("\\nЗадание 2. Матрица из рисунка")
    A2 = [[3, 0], [5, 1]]
    B2 = [[3, 5], [0, 1]]
    print("Чистые NE:", pure_nash(A2, B2))
    print("Доминируемые строки A:", dominated_rows(A2))
    print("Доминируемые столбцы B:", dominated_columns(B2))
    print("Обе стороны выбирают вторую стратегию; исход NE (1,1) не Парето-оптимален.")

    print("\\nЗадание 3. Игра 3x3 из рисунка")
    A3 = [[5, 0, 4], [3, 4, 1], [2, 5, 3]]
    B3 = [[5, 3, 2], [0, 4, 5], [4, 1, 3]]
    print("Чистые NE:", pure_nash(A3, B3))
    print("Строго доминируемые строки A:", dominated_rows(A3))
    print("Строго доминируемые столбцы B:", dominated_columns(B3))
    try:
        import nashpy as nash
        game = nash.Game(np.array(A3, float), np.array(B3, float))
        print("Равновесия (поддержки):")
        for p, q in game.support_enumeration():
            u1 = float(p @ np.array(A3) @ q)
            u2 = float(p @ np.array(B3) @ q)
            print("p =", np.round(p, 4), "q =", np.round(q, 4),
                  "ожидаемые выигрыши =", round(u1, 4), round(u2, 4))
    except ImportError:
        print("Для смешанных равновесий установите nashpy: pip install nashpy")
        print("Одно полностью смешанное NE: p=q=(0.55, 0.35, 0.10), выигрыши (3.15, 3.15).")

if __name__ == "__main__":
    main()
