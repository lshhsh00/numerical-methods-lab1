# Лабораторная работа № 2. Поиск минимума без производной

# Запуск: python3 lab2.py

# Зависимости: matplotlib, pandas

# 2. Реализация методов поиска минимума

def f(x):
    return (x - 0.37) ** 2

print("Проверка:", f(0.37))

# 2.1. Сеточный поиск

def grid_search(f, a, b, n, eps):
    h = (b - a) / n
    points = [a + i * h for i in range(n)] + [b]
    values = {a: f(a), b: f(b)}
    history = []
    best = 0

    for i, x in enumerate(points):
        if x not in values:
            values[x] = f(x)
        history.append((x, values[x]))
        if values[x] < values[points[best]]:
            best = i

    left = points[max(0, best - 1)]
    right = points[min(n, best + 1)]
    x_hat = (left + right) / 2

    if x_hat not in values:
        values[x_hat] = f(x_hat)

    if right - left <= 2 * eps:
        reason = "достигнута точность"
    else:
        reason = "сетка пройдена, точность не достигнута"

    return x_hat, values[x_hat], (left, right), len(values), history, reason

x_hat, y_hat, interval, n_f, history, reason = grid_search(f, -2, 2, 64, 0.1)

print("Приближённый ответ:", x_hat)
print("Итоговый отрезок:", interval)
print("Число проверенных узлов:", len(history))
print("Число вычислений функции:", n_f)
print("Причина остановки:", reason)

# 2.2. Метод дихотомии

def dichotomy(f, a, b, eps):
    delta = eps / 10
    values = {a: f(a), b: f(b)}
    history = []
    reason = "достигнута точность"

    while b - a > 2 * eps:
        mid = (a + b) / 2
        c = mid - delta
        d = mid + delta

        if not (a < c < d < b):
            reason = "округление мешает выбрать пробные точки"
            break

        if c not in values:
            values[c] = f(c)
        if d not in values:
            values[d] = f(d)

        history.append((a, b, c, d))

        if values[c] > values[d]:
            a = c
        else:
            b = d

    x_hat = (a + b) / 2
    if x_hat not in values:
        values[x_hat] = f(x_hat)

    return x_hat, values[x_hat], (a, b), len(values), history, reason

x_hat, y_hat, interval, n_f, history, reason = dichotomy(f, -2, 2, 0.1)

print("Приближённый ответ:", x_hat)
print("Итоговый отрезок:", interval)
print("Число шагов:", len(history))
print("Число вычислений функции:", n_f)
print("Причина остановки:", reason)

# 2.3. Метод золотого сечения

def golden_section(f, a, b, eps):
    q = (5 ** 0.5 - 1) / 2
    values = {a: f(a), b: f(b)}
    history = []
    reason = "достигнута точность"

    c = b - q * (b - a)
    d = a + q * (b - a)

    while b - a > 2 * eps:
        if not (a < c < d < b):
            reason = "округление мешает выбрать пробные точки"
            break

        if c not in values:
            values[c] = f(c)
        if d not in values:
            values[d] = f(d)

        history.append((a, b, c, d))

        if values[c] > values[d]:
            a = c
            c = d
            d = a + q * (b - a)
        else:
            b = d
            d = c
            c = b - q * (b - a)

    x_hat = (a + b) / 2
    if x_hat not in values:
        values[x_hat] = f(x_hat)

    return x_hat, values[x_hat], (a, b), len(values), history, reason

x_hat, y_hat, interval, n_f, history, reason = golden_section(f, -2, 2, 0.1)

print("Приближённый ответ:", x_hat)
print("Итоговый отрезок:", interval)
print("Число шагов:", len(history))
print("Число вычислений функции:", n_f)
print("Причина остановки:", reason)

# 2.4. Метод Фибоначчи

def fibonacci_search(f, a, b, eps):
    values = {a: f(a), b: f(b)}
    history = []
    reason = "достигнута точность"

    if b - a > 2 * eps:
        fib = [0, 1, 1, 2, 3]
        while (b - a) / fib[-1] >= 2 * eps:
            fib.append(fib[-1] + fib[-2])

        n = len(fib) - 1
        c = a + (b - a) * fib[n - 2] / fib[n]
        d = a + (b - a) * fib[n - 1] / fib[n]

        for m in range(n, 3, -1):
            if not (a < c < d < b):
                reason = "округление мешает выбрать пробные точки"
                break

            if c not in values:
                values[c] = f(c)
            if d not in values:
                values[d] = f(d)

            history.append((a, b, c, d))

            if values[c] > values[d]:
                a = c
                c = d
                d = a + (b - a) * fib[m - 2] / fib[m - 1]
            else:
                b = d
                d = c
                c = a + (b - a) * fib[m - 3] / fib[m - 1]

        if reason == "достигнута точность" and b - a > 2 * eps:
            c = (a + b) / 2
            slack = 2 * eps - (b - a) / 2
            shift = min(eps / 10, slack / 2)
            d = c + shift

            if a < c < d < b:
                if c not in values:
                    values[c] = f(c)
                if d not in values:
                    values[d] = f(d)

                history.append((a, b, c, d))

                if values[c] > values[d]:
                    a = c
                else:
                    b = d

    if b - a > 2 * eps and reason == "достигнута точность":
        reason = "точность не достигнута на последнем шаге"

    x_hat = (a + b) / 2
    if x_hat not in values:
        values[x_hat] = f(x_hat)

    return x_hat, values[x_hat], (a, b), len(values), history, reason

x_hat, y_hat, interval, n_f, history, reason = fibonacci_search(f, -2, 2, 0.1)

left, right = interval
print("Приближённый ответ:", x_hat)
print("Итоговый отрезок:", interval)
print("Длина отрезка:", right - left)
print("Число шагов:", len(history))
print("Число вычислений функции:", n_f)
print("Причина остановки:", reason)

# 3. Как меняется длина отрезка поиска

import matplotlib.pyplot as plt

eps = 0.1
methods = [
    ("Дихотомия", dichotomy),
    ("Золотое сечение", golden_section),
    ("Метод Фибоначчи", fibonacci_search),
]

for name, search in methods:
    x_hat, y_hat, interval, n_f, history, reason = search(f, -2, 2, eps)

    lengths = []
    for a, b, c, d in history:
        lengths.append(b - a)

    left, right = interval
    lengths.append(right - left)

    steps = range(len(lengths))
    plt.plot(steps, lengths, marker="o", label=name)

plt.xlabel("Число сужений отрезка")
plt.ylabel("Длина отрезка")
plt.legend()
plt.grid()
plt.show()

for name, search in methods:
    x_hat, y_hat, interval, n_f, history, reason = search(f, -2, 2, eps)

    lengths = []
    for a, b, c, d in history:
        lengths.append(b - a)

    left, right = interval
    lengths.append(right - left)

    ratios = []
    for k in range(len(lengths) - 1):
        ratios.append(lengths[k + 1] / lengths[k])

    plt.plot(range(1, len(ratios) + 1), ratios, marker="o", label=name)

plt.xlabel("Номер сужения")
plt.ylabel("Доля оставшейся длины")
plt.legend()
plt.grid()
plt.show()

# Что видно по графикам

# 4. Сравнение методов на разных функциях

def f1(x):
    return x

def f2(x):
    return -x

f3 = f

def f4(x):
    return abs(x - 0.37)

def f5(x):
    return (x - 0.37) ** 4

def f6(x):
    distance = abs(x - 0.37)
    return max(distance - 0.4, 0) ** 2

print("Проверка в точке 0.37:", f1(0.37), f2(0.37), f3(0.37),
      f4(0.37), f5(0.37), f6(0.37))

problems = [
    ("f1", f1, (-2, -2), -2),
    ("f2", f2, (2, 2), -2),
    ("f3", f3, (0.37, 0.37), 0),
    ("f4", f4, (0.37, 0.37), 0),
    ("f5", f5, (0.37, 0.37), 0),
    ("f6", f6, (-0.03, 0.77), 0),
]


def errors(x_hat, y_hat, minimum_interval, minimum_value):
    left, right = minimum_interval
    error_x = max(left - x_hat, 0, x_hat - right)
    error_f = abs(y_hat - minimum_value)
    return error_x, error_f


print("Проверка для f6:", errors(0.5, f6(0.5), (-0.03, 0.77), 0))

# 4.2. Сравнение при заданной точности

import math
import pandas as pd

a, b = -2, 2
tolerances = [1e-2, 1e-4, 1e-6]
comparison_methods = [("Сеточный поиск", grid_search)] + methods
rows = []

for function_name, func, minimum_interval, minimum_value in problems:
    for eps_x in tolerances:
        for method_name, search in comparison_methods:
            row = {
                "Функция": function_name,
                "Метод": method_name,
                "Точность": eps_x,
            }

            if search is grid_search:
                n = math.ceil((b - a) / eps_x)
                nodes = n + 1

                if nodes + 1 > 100_000:
                    row["Причина остановки"] = f"превышен лимит ({nodes} узлов)"
                    rows.append(row)
                    continue

                result = search(func, a, b, n, eps_x)
            else:
                result = search(func, a, b, eps_x)

            x_hat, y_hat, interval, n_f, history, reason = result
            error_x, error_f = errors(
                x_hat, y_hat, minimum_interval, minimum_value
            )

            row.update({
                "Nf": n_f,
                "Длина отрезка": interval[1] - interval[0],
                "x_hat": x_hat,
                "Ex": error_x,
                "Ef": error_f,
                "Причина остановки": reason,
            })
            rows.append(row)

accuracy_table = pd.DataFrame(rows)

with pd.option_context("display.max_rows", 80):
    print(accuracy_table.to_string(index=False))

def constant(x):
    return 1


def right_minimum(x):
    return (x - 2) ** 2


for name, func in [
    ("Постоянная функция", constant),
    ("Минимум на правой границе", right_minimum),
]:
    x_hat, y_hat, interval, n_f, history, reason = dichotomy(
        func, -2, 2, 0.0001
    )

    print(name)
    print("Найденная точка:", x_hat)
    print("Значение функции:", y_hat)
    print("Итоговый отрезок:", interval)
    print()

# Сколько вычислений нужно для заданной точности

f3_rows = accuracy_table[accuracy_table["Функция"] == "f3"]

for name, group in f3_rows.groupby("Метод"):
    group = group.dropna(subset=["Nf"])
    plt.plot(group["Точность"], group["Nf"], marker="o", label=name)

plt.xscale("log")
plt.yscale("log")
plt.xlabel("Требуемая точность")
plt.ylabel("Число вычислений функции")
plt.legend()
plt.grid()
plt.show()

# 4.3. Поиск при заданном бюджете

budgets = [10, 20, 40]
budget_rows = []

for function_name, func, minimum_interval, minimum_value in [problems[2], problems[5]]:
    for budget in budgets:
        n = budget - 2
        x_hat, y_hat, interval, n_f, history, _ = grid_search(func, -2, 2, n, 0)
        error_x, error_f = errors(x_hat, y_hat, minimum_interval, minimum_value)

        budget_rows.append({
            "Функция": function_name,
            "Метод": "Сеточный поиск",
            "Бюджет": budget,
            "Nf": n_f,
            "Длина отрезка": interval[1] - interval[0],
            "x_hat": x_hat,
            "Ex": error_x,
            "Ef": error_f,
            "Причина остановки": "сетка пройдена в рамках бюджета",
        })

print(pd.DataFrame(budget_rows).to_string(index=False))

def dichotomy_budget(f, a, b, budget):
    delta = 0.00001
    values = {a: f(a), b: f(b)}
    reason = "достигнут предел бюджета"

    while True:
        mid = (a + b) / 2
        c = mid - delta
        d = mid + delta

        if not (a < c < d < b):
            reason = "пробные точки совпали или вышли за границы"
            break

        needed = int(c not in values) + int(d not in values)
        if len(values) + needed > budget - 1:
            break

        if c not in values:
            values[c] = f(c)
        if d not in values:
            values[d] = f(d)

        if values[c] > values[d]:
            a = c
        else:
            b = d

    x_hat = (a + b) / 2
    if x_hat not in values:
        values[x_hat] = f(x_hat)

    return x_hat, values[x_hat], (a, b), len(values), reason

x_hat, y_hat, interval, n_f, reason = dichotomy_budget(f3, -2, 2, 10)

print("Отрезок:", interval)
print("Число вычислений:", n_f)
print("Причина остановки:", reason)

def golden_section_budget(f, a, b, budget):
    q = (5 ** 0.5 - 1) / 2
    values = {a: f(a), b: f(b)}
    reason = "достигнут предел бюджета"

    c = b - q * (b - a)
    d = a + q * (b - a)

    while True:
        if not (a < c < d < b):
            reason = "пробные точки совпали или вышли за границы"
            break

        needed = int(c not in values) + int(d not in values)
        if len(values) + needed > budget - 1:
            break

        if c not in values:
            values[c] = f(c)
        if d not in values:
            values[d] = f(d)

        if values[c] > values[d]:
            a = c
            c = d
            d = a + q * (b - a)
        else:
            b = d
            d = c
            c = b - q * (b - a)

    x_hat = (a + b) / 2
    if x_hat not in values:
        values[x_hat] = f(x_hat)

    return x_hat, values[x_hat], (a, b), len(values), reason

x_hat, y_hat, interval, n_f, reason = golden_section_budget(f3, -2, 2, 10)

print("Отрезок:", interval)
print("Число вычислений:", n_f)
print("Причина остановки:", reason)

def fibonacci_budget(f, a, b, budget):
    n = budget - 2
    fib = [0, 1]
    while len(fib) <= n:
        fib.append(fib[-1] + fib[-2])

    values = {a: f(a), b: f(b)}
    reason = "выполнены шаги по бюджету"

    c = a + (b - a) * fib[n - 2] / fib[n]
    d = a + (b - a) * fib[n - 1] / fib[n]

    for m in range(n, 2, -1):
        if m == 3:
            d = c + (b - a) * 0.01

        if not (a < c < d < b):
            reason = "пробные точки совпали или вышли за границы"
            break

        needed = int(c not in values) + int(d not in values)
        if len(values) + needed > budget - 1:
            reason = "достигнут предел бюджета"
            break

        if c not in values:
            values[c] = f(c)
        if d not in values:
            values[d] = f(d)

        if values[c] > values[d]:
            a = c
            c = d
            if m > 4:
                d = a + (b - a) * fib[m - 2] / fib[m - 1]
        else:
            b = d
            d = c
            if m > 4:
                c = a + (b - a) * fib[m - 3] / fib[m - 1]

    x_hat = (a + b) / 2
    if x_hat not in values:
        values[x_hat] = f(x_hat)

    return x_hat, values[x_hat], (a, b), len(values), reason

x_hat, y_hat, interval, n_f, reason = fibonacci_budget(f3, -2, 2, 10)

print("Отрезок:", interval)
print("Число вычислений:", n_f)
print("Причина остановки:", reason)

budget_methods = [
    ("Дихотомия", dichotomy_budget),
    ("Золотое сечение", golden_section_budget),
    ("Метод Фибоначчи", fibonacci_budget),
]

all_budget_rows = budget_rows.copy()

for function_name, func, minimum_interval, minimum_value in [problems[2], problems[5]]:
    for budget in budgets:
        for method_name, search in budget_methods:
            x_hat, y_hat, interval, n_f, reason = search(func, -2, 2, budget)
            error_x, error_f = errors(
                x_hat, y_hat, minimum_interval, minimum_value
            )

            all_budget_rows.append({
                "Функция": function_name,
                "Метод": method_name,
                "Бюджет": budget,
                "Nf": n_f,
                "Длина отрезка": interval[1] - interval[0],
                "x_hat": x_hat,
                "Ex": error_x,
                "Ef": error_f,
                "Причина остановки": reason,
            })

budget_table = pd.DataFrame(all_budget_rows)
budget_table = budget_table.sort_values(["Функция", "Бюджет", "Метод"])

print(budget_table.to_string(index=False))
print("Число строк:", len(budget_table))
print("Все уложились в бюджет:", (budget_table["Nf"] <= budget_table["Бюджет"]).all())

# Как результат зависит от числа вычислений

metrics = ["Длина отрезка", "Ex", "Ef"]
fig, axes = plt.subplots(2, 3, figsize=(13, 7))

for i, function_name in enumerate(["f3", "f6"]):
    function_rows = budget_table[budget_table["Функция"] == function_name]

    for j, metric in enumerate(metrics):
        ax = axes[i, j]

        for method_name, group in function_rows.groupby("Метод"):
            group = group.sort_values("Nf")
            ax.plot(group["Nf"], group[metric], marker="o", label=method_name)

        ax.set_title(f"{function_name} — {metric}")
        ax.set_xlabel("Число вычислений Nf")
        ax.grid()

axes[0, 0].legend()
fig.tight_layout()
plt.show()

# Вывод

# 5. Поиск минимума у функции с двумя впадинами

def g(x):
    right_valley = (x - 1.2) ** 2
    left_valley = (x + 0.8) ** 2 + 0.15
    return min(right_valley, left_valley)


fig, axes = plt.subplots(1, 2, figsize=(10, 4))

for ax, (a, b) in zip(axes, [(-2, 2), (0.5, 2)]):
    xs = [a + (b - a) * i / 400 for i in range(401)]
    ys = [g(x) for x in xs]
    ax.plot(xs, ys)
    ax.set_title(f"Отрезок [{a}, {b}]")
    ax.set_xlabel("x")
    ax.set_ylabel("g(x)")
    ax.grid()

fig.tight_layout()
plt.show()

g_rows = []
eps_g = 1e-4

for a, b in [(-2, 2), (0.5, 2)]:
    for method_name, search in comparison_methods:
        if search is grid_search:
            n = math.ceil((b - a) / eps_g)
            result = search(g, a, b, n, eps_g)
        else:
            result = search(g, a, b, eps_g)

        x_hat, y_hat, interval, n_f, history, reason = result
        error_x, error_f = errors(x_hat, y_hat, (1.2, 1.2), 0)

        g_rows.append({
            "Начальный отрезок": str((a, b)),
            "Метод": method_name,
            "x_hat": x_hat,
            "Длина отрезка": interval[1] - interval[0],
            "Глобальный минимум внутри": interval[0] <= 1.2 <= interval[1],
            "Ex": error_x,
            "Ef": error_f,
        })

g_table = pd.DataFrame(g_rows)
print(g_table.to_string(index=False))

for name, search in methods:
    x_hat, y_hat, interval, n_f, history, reason = search(g, -2, 2, eps_g)

    intervals = [(a, b) for a, b, c, d in history]
    intervals.append(interval)

    print(name)
    for step, (left, right) in enumerate(intervals[1:], start=1):
        if not (left <= 1.2 <= right):
            a, b, c, d = history[step - 1]
            print("Первый шаг, где потеряли минимум:", step)
            print("Было:", (a, b), "стало:", (left, right))
            print("Сравнили g(c) и g(d):", g(c), g(d))
            break
    else:
        print("Минимум остался внутри всех отрезков")

interval_rows = []

for a, b in [(-2, 2), (0.5, 2)]:
    for name, search in methods:
        x_hat, y_hat, interval, n_f, history, reason = search(g, a, b, 1e-4)

        bounds = [(left, right) for left, right, c, d in history]
        bounds.append(interval)

        for step, (left, right) in enumerate(bounds):
            interval_rows.append({
                "Начальный отрезок": str((a, b)),
                "Метод": name,
                "Шаг": step,
                "Левая граница": left,
                "Правая граница": right,
                "Точка 1.2 внутри": left <= 1.2 <= right,
            })

with pd.option_context("display.max_rows", None):
    print(pd.DataFrame(interval_rows).to_string(index=False))

# 6. Что меняется при масштабировании

scaling_rows = []

for name, func in [("f3", f3), ("f5", f5)]:
    for A in [1e-12, 1, 1e12]:
        for B in [0, 1e16]:
            def scaled(x):
                return A * func(x) + B

            x_hat, y_hat, interval, n_f, history, reason = golden_section(
                scaled, -2, 2, 1e-6
            )

            scaling_rows.append({
                "Функция": name,
                "A": A,
                "B": B,
                "x_hat": x_hat,
                "Итоговый отрезок": interval,
                "Nf": n_f,
                "Ex": abs(x_hat - 0.37),
                "Ef на исходной функции": func(x_hat),
            })

scaling_table = pd.DataFrame(scaling_rows)
print(scaling_table.to_string(index=False))

q = (5 ** 0.5 - 1) / 2
c = 2 - 4 * q
d = -2 + 4 * q

fc = f3(c)
fd = f3(d)

print("До добавления B:", fc, fd)
print("Слева выше?", fc > fd)

fc_shifted = fc + 1e16
fd_shifted = fd + 1e16

print("После добавления B:", fc_shifted, fd_shifted)
print("Слева выше?", fc_shifted > fd_shifted)

# 7. Метод Брента

def parabola_vertex(x0, y0, x1, y1, x2, y2):
    if x0 == x1 or x0 == x2 or x1 == x2:
        return None

    s01 = (y1 - y0) / (x1 - x0)
    s12 = (y2 - y1) / (x2 - x1)
    A = (s12 - s01) / (x2 - x0)

    if A <= 0:
        return None

    B = s01 - A * (x0 + x1)
    return -B / (2 * A)


print("Вершина:", parabola_vertex(-1, f3(-1), 0, f3(0), 1, f3(1)))

def brent_search(f, a, b, eps):
    q = (3 - 5 ** 0.5) / 2
    values = {a: f(a), b: f(b)}
    history = []
    reason = "достигнута точность"

    x = (a + b) / 2
    values[x] = f(x)
    w = v = x
    last_step = b - a

    while b - a > 2 * eps:
        u = parabola_vertex(x, values[x], w, values[w], v, values[v])
        margin = 0.05 * (b - a)

        if (
            u is not None
            and a + margin < u < b - margin
            and eps / 10 <= abs(u - x) <= last_step / 2
        ):
            step_type = "парабола"
        else:
            if b - x > x - a:
                u = x + q * (b - x)
            else:
                u = x - q * (x - a)
            step_type = "золотое сечение"

        if not (a < u < b) or u == x:
            reason = "округление мешает выбрать новую точку"
            break

        if u not in values:
            values[u] = f(u)

        history.append((a, b, u, step_type))
        last_step = abs(u - x)

        if values[u] <= values[x]:
            if u < x:
                b = x
            else:
                a = x
            v, w, x = w, x, u
        else:
            if u < x:
                a = u
            else:
                b = u
            if w == x or values[u] <= values[w]:
                v, w = w, u
            elif v == x or v == w or values[u] <= values[v]:
                v = u

    x_hat = (a + b) / 2
    if x_hat not in values:
        values[x_hat] = f(x_hat)

    return x_hat, values[x_hat], (a, b), len(values), history, reason

x_hat, y_hat, interval, n_f, history, reason = brent_search(f3, -2, 2, 1e-4)

print("Ответ:", x_hat)
print("Число вычислений:", n_f)
print("Причина остановки:", reason)
print("Первые шаги:", [step[3] for step in history[:5]])

# Сравнение Брента и золотого сечения

brent_rows = []

for name, func in [("f3", f3), ("f4", f4), ("f5", f5)]:
    for eps_x in [1e-4, 1e-6]:
        for method_name, search in [
            ("Брент", brent_search),
            ("Золотое сечение", golden_section),
        ]:
            x_hat, y_hat, interval, n_f, history, reason = search(
                func, -2, 2, eps_x
            )

            brent_rows.append({
                "Функция": name,
                "Метод": method_name,
                "Точность": eps_x,
                "Nf": n_f,
                "Длина отрезка": interval[1] - interval[0],
                "x_hat": x_hat,
                "Ex": abs(x_hat - 0.37),
                "Ef": y_hat,
                "Причина остановки": reason,
            })

brent_table = pd.DataFrame(brent_rows)
print(brent_table.to_string(index=False))

# Вывод
