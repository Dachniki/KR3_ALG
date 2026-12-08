"""
Рабочая тетрадь №12. Минимакс и альфа-бета-отсечение.
Запуск: python workbook_12.py
"""
from math import inf

def minimax_tree(node, maximizing=True):
    """Рекурсивный минимакс для дерева: число — лист, список — дети."""
    if isinstance(node, (int, float)):
        return node
    values = [minimax_tree(child, not maximizing) for child in node]
    return (max if maximizing else min)(values)

def alphabeta(node, alpha=-inf, beta=inf, maximizing=True, stats=None):
    """Альфа-бета. stats хранит число просмотренных листьев и сообщения об отсечениях."""
    if stats is None:
        stats = {"leaves": 0, "cuts": []}
    if isinstance(node, (int, float)):
        stats["leaves"] += 1
        return node
    if maximizing:
        value = -inf
        for index, child in enumerate(node):
            value = max(value, alphabeta(child, alpha, beta, False, stats))
            alpha = max(alpha, value)
            if alpha >= beta:
                stats["cuts"].append((index + 1, "MAX"))
                break
        return value
    value = inf
    for index, child in enumerate(node):
        value = min(value, alphabeta(child, alpha, beta, True, stats))
        beta = min(beta, value)
        if alpha >= beta:
            stats["cuts"].append((index + 1, "MIN"))
            break
    return value

def minimax_with_move(tree):
    values = [min(branch) for branch in tree]
    best = max(values)
    return best, [i + 1 for i, v in enumerate(values) if v == best], values

def main():
    # Задание 1. Дерево с рисунка: три MIN-узла.
    tree1 = [[5, 7, 2], [9, 4, 6], [3, 8, 1]]
    value, moves, mins = minimax_with_move(tree1)
    print("Задание 1")
    print("Значения MIN:", mins)
    print("Значение корня MAX:", value)
    print("Оптимальные поддеревья MAX:", moves)

    # Задание 2. Дерево с рисунка, обход слева направо.
    tree2 = [[4, 8, 6], [2, 9, 5], [7, 3, 8]]
    plain = minimax_tree(tree2, True)
    stats = {"leaves": 0, "cuts": []}
    pruned = alphabeta(tree2, stats=stats)
    print("\\nЗадание 2")
    print("Минимакс:", plain, "(просмотрено листьев:", 9, ")")
    print("Альфа-бета:", pruned, "(просмотрено листьев:", stats["leaves"], ")")
    print("Отсечённые листья: 2-й и 3-й во 2-й ветви; 3-й в 3-й ветви")
    print("Количество отсечённых листьев:", 9 - stats["leaves"])

    # Задание 3. Дерево крестиков-ноликов с оценками на листьях.
    ttt = [[1, 0, 0], [-1, 1], [0, -1], [0, 1]]
    vals = [min(branch) for branch in ttt]  # O минимизирует
    root = max(vals)                         # X максимизирует
    print("\\nЗадание 3")
    print("Значения ходов X:", vals)
    print("Значение корня:", root, "(0 — ничья при оптимальной игре)")
    print("Оптимальные первые ходы X:", [i + 1 for i, v in enumerate(vals) if v == root])
    print("Один оптимальный путь: X выбирает ветвь 1, O выбирает лист 0 — ничья.")

if __name__ == "__main__":
    main()
