"""
Рабочая тетрадь №14. Аукционы, торги, кооперативные игры.
Для графиков: pip install matplotlib
Запуск: python workbook_14.py
"""
from itertools import combinations
from math import factorial
import matplotlib.pyplot as plt

def vickrey(bids):
    ranked = sorted(bids.items(), key=lambda x: x[1], reverse=True)
    return ranked[0][0], ranked[1][1], ranked[0][1] - ranked[1][1]

def first_price(bids):
    winner = max(bids, key=bids.get)
    return winner, bids[winner]

def nash_bargaining(M, d):
    d1, d2 = d
    if d1 + d2 > M:
        raise ValueError("Точка разногласия недостижима при данном M")
    return (M + d1 - d2) / 2, (M - d1 + d2) / 2

def shapley_value(players, values):
    n = len(players)
    result = {}
    for player in players:
        total = 0.0
        others = [p for p in players if p != player]
        for r in range(n):
            for subset in combinations(others, r):
                S = frozenset(subset)
                weight = factorial(r) * factorial(n-r-1) / factorial(n)
                total += weight * (values[S | {player}] - values[S])
        result[player] = total
    return result

def main():
    print("Задание 1. Аукционы")
    bids = {"A": 120, "B": 150, "C": 90, "D": 175}
    print("Английский: D, цена около 151 тыс. руб. (чуть выше второй оценки 150)")
    print("Голландский с шагом 25: D, принимает цену 175 тыс. руб. (первый порог покупки)")
    print("Закрытый первый: D, платит 175 тыс. руб. при ставках по оценкам")
    print("Викри:", vickrey(bids), "(победитель, цена, излишек)")
    print("Викри: B при правдивой ставке 150 не выигрывает, его излишек 0.")
    print("Если B ставит 200, он выигрывает и платит 175; излишек 150-175=-25 тыс. руб.")
    print("Эквивалентность доходов: при iid Uniform[0,200] E[2-я максимальная из 4]=80 тыс.")
    print("Одинаковый ожидаемый доход 80 тыс. в стандартных равновесиях четырёх форматов.")

    print("\\nЗадание 2. Торг")
    for d in [(1, 1), (2, 2), (3, 1)]:
        print(f"M=8, d={d} -> решение Нэша {nash_bargaining(8, d)}")
    x = [0, 8]
    y = [8, 0]
    plt.figure()
    plt.fill([0, 8, 0], [0, 0, 8], alpha=0.15, label="Переговорное множество")
    plt.plot(x, y, label="Граница Парето u1+u2=8")
    plt.scatter([1], [1], label="Точка разногласия (1,1)")
    plt.scatter([4], [4], label="Решение Нэша (4,4)")
    plt.xlabel("Выигрыш игрока 1"); plt.ylabel("Выигрыш игрока 2")
    plt.title("Задача торга: переговорное множество")
    plt.grid(True); plt.legend(); plt.tight_layout()
    plt.savefig("bargaining.png", dpi=160); plt.close()

    print("\\nЗадание 3. Значение Шепли и ядро")
    P = "ABCD"
    V = {
        frozenset(): 0,
        frozenset("A"): 5, frozenset("B"): 3, frozenset("C"): 2, frozenset("D"): 1,
        frozenset("AB"): 10, frozenset("AC"): 9, frozenset("AD"): 8,
        frozenset("BC"): 6, frozenset("BD"): 5, frozenset("CD"): 4,
        frozenset("ABC"): 14, frozenset("ABD"): 13, frozenset("ACD"): 12,
        frozenset("BCD"): 11, frozenset("ABCD"): 20
    }
    phi = shapley_value(P, V)
    print("Значения Шепли:", {k: round(v, 2) for k, v in phi.items()})
    print("Сумма:", sum(phi.values()), "эффективность:", sum(phi.values()) == 20)
    violations = []
    for r in range(1, len(P)):
        for S in combinations(P, r):
            S = frozenset(S)
            if sum(phi[p] for p in S) + 1e-9 < V[S]:
                violations.append((tuple(sorted(S)), sum(phi[p] for p in S), V[S]))
    print("Нарушения условий ядра:", violations if violations else "нет; распределение в ядре")
    plt.figure()
    plt.bar(list(phi), list(phi.values()))
    plt.ylabel("Значение Шепли"); plt.title("Распределение общего выигрыша")
    plt.tight_layout(); plt.savefig("shapley.png", dpi=160); plt.close()

if __name__ == "__main__":
    main()
