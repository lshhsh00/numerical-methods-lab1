import time
import matplotlib.pyplot as plt
def power_naive(a,y,b):
    result=1
    for _ in range(y):
        result=(result*a)%b
    return result

# print(power_naive(3, 2, 5))   # должно быть 4
# print(power_naive(2, 5, 7))   # должно быть 4
# print(power_naive(0, 0, 7))   # должно быть 1

def count_naive(a, b, c):
    count = 0
    for y in range(b):
        if power_naive(a,y,b) == c:
            count +=1
    return count


# print(count_naive(2, 7, 4))   # 2
# print(count_naive(2, 7, 3))   # 0
# print(count_naive(3, 11, 1))  # 3
# print(count_naive(0, 7, 0))   # 6
# print(count_naive(0, 7, 1))   # 1


def count_fastpow(a, b, c):
    count = 0
    for y in range(b):
        if pow(a,y,b) == c:
            count +=1
    return count

# print(count_fastpow(2,8,5)) #0
# print(count_fastpow(2,7,4)) #2
# print(count_fastpow(3,11,5)) #2
# print(count_fastpow(6,7,3)) #0
# print(count_fastpow(2,3,1)) #2

def count_iter(a, b, c):
    count = 0
    current = 1                  # это a в степени 0
    for y in range(b):
        if current == c:
            count += 1
        current = (current*a)%b           # перейти к следующей степени
    return count


# print(count_iter(2, 7, 4))   # 2
# print(count_iter(2, 7, 3))   # 0
# print(count_iter(3, 11, 1))  # 3
# print(count_iter(0, 7, 0))   # 6
# print(count_iter(0, 7, 1))   # 1

def measure(func, a, b, c):
    start = time.perf_counter()
    func(a, b, c)
    finish = time.perf_counter()
    return finish-start

# print(measure(count_naive, 2, 1000, 1))
# print(measure(count_iter, 2, 1000, 1))


CHECK_TABLE = [
    (2,7,4,2),
    (2,7,3,0),
    (3,11,1,3),
    (0,7,0,6),
    (0,7,1,1),
]
def print_check_table():
    print("a", "b", "c", "ожидается", "naive", "fastpow", "iter", "совпало")
    for a, b, c, expected in CHECK_TABLE:
        n1 = count_naive(a,b,c)
        n2 = count_fastpow(a,b,c)
        n3 = count_iter(a,b,c)
        ok = n1 == n2 == n3 == expected
        print(a, b, c, expected, n1, n2, n3, ok)


print_check_table()

BS = [100, 300, 1000, 3000, 10000]

times_naive = []
for b in BS:
    t = measure(count_naive, 2, b, 1)
    times_naive.append(t)

print(times_naive)

times_iter = []
for b in BS:
    t = measure(count_iter, 2, b, 1)
    times_iter.append(t)

print(times_iter)

times_fastpow = []
for b in BS:
    t = measure(count_fastpow, 2, b, 1)
    times_fastpow.append(t)

print(times_fastpow)

ratio = times_naive[-1] / times_iter[-1]
print("naive медленнее iter в", round(ratio), "раз")

estimate = times_naive[-1] * 100
print("оценка naive при b = 100000:", round(estimate), "с")

plt.loglog(BS, times_naive, marker="o", label="count_naive")
plt.loglog(BS, times_iter, marker="s", label="count_iter")
plt.loglog(BS, times_fastpow, marker="^", label="count_fastpow")


guide1 = []
for b in BS:
    guide1.append(times_iter[-1] * (b / BS[-1]) )
plt.loglog(BS, guide1, linestyle=":", color="black", label="ориентир: наклон 1")

guide2 = []
for b in BS:
    guide2.append(times_naive[-1] * (b / BS[-1]) ** 2)
plt.loglog(BS, guide2, linestyle="--", color="black", label="ориентир: наклон 2")

plt.xlabel("b")
plt.ylabel("время, с")
plt.title("Зависимость времени от b (a = 2, c = 1)")
plt.legend()
plt.grid(True)
plt.savefig("time_loglog.png", dpi=200)
# plt.show()

# for b in [7, 11, 13, 17]:
#     for a in [2, 3, 5]:
#         for c in range(b):
#             n = count_iter(a, b, c)
#             n_next = count_iter(a, b, (c+1)%b)
#             if abs(n_next-n)>=2:
#                 print(a, b, c, n, n_next)

for b in [7, 11, 13, 17]:
    for a in [2, 3, 5]:
        for c in range(b):
            n = count_iter(a, b, c)
            n_c_plus = count_iter(a, b, (c + 1) % b)
            n_a_plus = count_iter((a + 1) % b, b, c)
            n_a_minus = count_iter((a - 1) % b, b, c)
            n_b_plus = count_iter(a % (b + 1), b + 1, c % (b + 1))
            n_b_minus = count_iter(a % (b - 1), b - 1, c % (b - 1))
            print(a, b, c, n, n_c_plus, n_a_plus, n_a_minus, n_b_plus, n_b_minus)

def neighbors(a, b, c):
    yield ((a + 1) % b, b, c)
    yield ((a - 1) % b, b, c)
    yield (a, b, (c + 1) % b)
    yield (a, b, (c - 1) % b)

    for new_b in (b + 1, b - 1):
        if new_b >= 2:
            yield (a % new_b, new_b, c % new_b)


def sensitivity(p, new_p, n, new_n):
    answer_change = abs(new_n - n) / max(n, 1)

    a, b, c = p
    new_a, new_b, new_c = new_p
    input_change = max(
        abs(new_a - a) / max(abs(a), 1),
        abs(new_b - b) / max(abs(b), 1),
        abs(new_c - c) / max(abs(c), 1),
    )

    if input_change == 0:
        return 0.0
    return answer_change / input_change


def kappa_lab(p, count_func=count_iter):
    n = count_func(*p)
    best = 0.0
    for new_p in neighbors(*p):
        new_n = count_func(*new_p)
        best = max(best, sensitivity(p, new_p, n, new_n))
    return best


points = [
    (2, 7, 4), (2, 7, 3), (3, 11, 1), (0, 7, 0), (0, 7, 1),
    (1, 7, 1), (6, 7, 1), (2, 11, 5), (5, 13, 8), (3, 17, 16),
]

print("\na  b  c  N  kappa")
for p in points:
    a, b, c = p
    print(a, b, c, count_iter(*p), f"{kappa_lab(p):.3f}")

best_point = max(points, key=kappa_lab)
print("Максимум среди 10 точек:", best_point, kappa_lab(best_point))

zero_cases = [
    ((2, 7, 3), (2, 7, 4)),
    ((3, 11, 2), (2, 11, 2)),
    ((3, 7, 0), (3, 7, 1)),
]

print("\n7.2.4. Чувствительность при N = 0")
print("p → p' | N → N' | S регуляризованная")

for p, new_p in zero_cases:
    n = count_iter(*p)
    new_n = count_iter(*new_p)
    s = sensitivity(p, new_p, n, new_n)
    print(f"{p} → {new_p} | {n} → {new_n} | {s:.3f}")

all_n = []
shares = []
max_kappa, max_point = -1, None
stable_point = None

for b in range(2, 51):
    changed = 0
    for a in range(b):
        for c in range(b):
            p = (a, b, c)
            all_n.append(count_iter(*p))
            k = kappa_lab(p)

            changed += (k > 0)
            if k > max_kappa:
                max_kappa, max_point = k, p
            if k == 0 and b >= 3 and stable_point is None:
                stable_point = p

    shares.append(changed / b**2)

print("N = 0:", all_n.count(0))
print("N ≥ 2:", sum(n >= 2 for n in all_n))
print("Максимум:", max_kappa, max_point)
print("Устойчивая точка:", stable_point)
plt.figure()
plt.hist(all_n, bins=range(max(all_n) + 2), align="left")
plt.xlabel("Число решений N")
plt.ylabel("Количество точек")
plt.savefig("hist_N.png", dpi=200, bbox_inches="tight")

plt.figure()
plt.plot(range(2, 51), shares)
plt.xlabel("b")
plt.ylabel("Доля точек с изменением N")
plt.savefig("share_changed.png", dpi=200, bbox_inches="tight")

def sparse_y(b):
    return {i * (b - 1) // 499 for i in range(500)}


def count_sp_naive(a, b, c):
    return sum(power_naive(a, y, b) == c for y in sparse_y(b))


def count_sp_fastpow(a, b, c):
    return sum(pow(a, y, b) == c for y in sparse_y(b))


def count_sp_iter(a, b, c):
    ys = sparse_y(b)
    count = 0
    current = 1
    for y in range(b):
        if y in ys and current == c:
            count += 1
        current = (current * a) % b
    return count
print("\na b c | naive fastpow iter")
for b in (100, 1000):
    for a, c in ((2, 1), (1, 1), (0, 0)):
        print(a, b, c, "|", count_sp_naive(a, b, c),
              count_sp_fastpow(a, b, c), count_sp_iter(a, b, c))

naive_base = measure(count_sp_naive, 2, 10**5, 1)
iter_base = measure(count_sp_iter, 2, 10**7, 1)


def time_cell(func, b, base_b, base_time):
    estimate = base_time * (b / base_b)
    if estimate > 60:
        return f"не выполнять (≈ {estimate:.3g} с)"
    if b == base_b:
        return f"{base_time:.6f} с"
    return f"{measure(func, 2, b, 1):.6f} с"


print("\nb | naive | fastpow | iter")
for b in (10**3, 10**5, 10**7, 10**9, 10**12, 10**15):
    naive = time_cell(count_sp_naive, b, 10**5, naive_base)
    fastpow = measure(count_sp_fastpow, 2, b, 1)
    iterative = time_cell(count_sp_iter, b, 10**7, iter_base)
    print(f"{b:.0e} | {naive} | {fastpow:.6f} с | {iterative}")

print("\n8.3.3. b | a | c | N_sp | kappa")
for b in (10**6, 10**9, 10**12):
    for a, c in ((2, 1), (3, 1), (7, 1)):
        p = (a, b, c)
        n = count_sp_fastpow(*p)
        k = kappa_lab(p, count_sp_fastpow)
        print(b, a, c, n, f"{k:.6g}", sep=" | ")
print("\n8.3.4. a | N_sp при b = 10^12, c = 1")
b = 10**12
for a in (2, 1, b - 1):
    print(a, count_sp_fastpow(a, b, 1), sep=" | ")





























