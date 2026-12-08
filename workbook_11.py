# Практическое занятие № 11. Игра Ним: теория и практика
# Щеглов Никита, группа ЭФБО-12-25

def xor_all(heaps):
    """Вычисляет XOR размеров всех кучек."""
    result = 0
    for heap in heaps:
        result ^= heap
    return result


def all_winning_moves(heaps):
    """Все выигрышные ходы: (номер кучки, сколько убрать, остаток)."""
    nim_sum = xor_all(heaps)
    moves = []
    if nim_sum == 0:
        return moves
    for i, heap in enumerate(heaps):
        target = heap ^ nim_sum
        if target < heap:
            moves.append((i + 1, heap - target, target))
    return moves


def first_optimal_move(heaps):
    """Один ход, переводящий позицию с XOR != 0 в XOR = 0."""
    nim_sum = xor_all(heaps)
    if nim_sum == 0:
        return None
    for i, heap in enumerate(heaps):
        target = heap ^ nim_sum
        if target < heap:
            return i, heap - target
    return None


def make_optimal_or_legal_move(heaps):
    """При XOR != 0 делает выигрышный ход; при XOR = 0 — любой законный."""
    move = first_optimal_move(heaps)
    if move is not None:
        return move
    for i, heap in enumerate(heaps):
        if heap > 0:
            return i, 1
    return None


def simulate_normal_nim(start):
    """Компьютер против компьютера; оба используют XOR-стратегию."""
    heaps = list(start)
    player = 1
    history = []
    while any(heaps):
        move = make_optimal_or_legal_move(heaps)
        if move is None:
            break
        index, take = move
        before = tuple(heaps)
        heaps[index] -= take
        history.append((player, before, index + 1, take,
                        tuple(heaps), xor_all(heaps)))
        player = 3 - player
    return history, 3 - player


def misere_nim_winner(heaps):
    """Победитель Misere Nim при оптимальной игре."""
    positive = [h for h in heaps if h > 0]
    if not positive:
        return "Второй"
    if all(h == 1 for h in positive):
        return "Первый" if len(positive) % 2 == 0 else "Второй"
    return "Первый" if xor_all(positive) != 0 else "Второй"


# Задание 1. Анализ позиции (1, 3, 5)
position1 = [1, 3, 5]
print("ЗАДАНИЕ 1")
print("Позиция:", tuple(position1))
print("Двоичный вид: 001 XOR 011 XOR 101 = 111")
print("XOR =", xor_all(position1))
print("Все выигрышные ходы (кучка, убрать, останется):",
      all_winning_moves(position1))
move = first_optimal_move(position1)
print("Первый найденный ход (кучка, убрать):", (move[0] + 1, move[1]))


# Задание 2. Игра с четырьмя кучками (2, 3, 4, 5)
position2 = [2, 3, 4, 5]
print("\nЗАДАНИЕ 2")
print("Позиция:", tuple(position2))
print("XOR =", xor_all(position2))
print("Проверка всех возможных первых ходов:")
for i, heap in enumerate(position2):
    for take in range(1, heap + 1):
        next_position = position2.copy()
        next_position[i] -= take
        print(f"Кучка {i + 1}, убрать {take}: "
              f"{tuple(next_position)}, XOR={xor_all(next_position)}")

history, winner = simulate_normal_nim(position2)
print("Симуляция оптимальной игры:")
for player, before, heap_no, take, after, nim_sum in history:
    print(f"Игрок {player}: {before} -> кучка {heap_no}, "
          f"убрать {take} -> {after}; XOR={nim_sum}")
print("Победитель симуляции:", f"{winner}-й игрок")


# Задание 3. Misere Nim и позиция (7, 7, 7)
position3 = [7, 7, 7]
print("\nЗАДАНИЕ 3")
print("Позиция:", tuple(position3))
print("Normal Nim: XOR =", xor_all(position3))
print("Выигрышные ходы (кучка, убрать, останется):",
      all_winning_moves(position3))
print("Победитель в Misere Nim:", misere_nim_winner(position3))

tests = [(1, 1, 1), (1, 1), (2, 2), (3, 4, 5), (1, 2, 3)]
print("Проверка misere_nim_winner:")
for test in tests:
    print(f"{test} -> {misere_nim_winner(test)}")
