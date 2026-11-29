# %%
import matplotlib.pyplot as plt

a = 1.5
b = 2.0
eps = 0.01

def f(x):
    return x**4 - x**2 - 3*x - 3

def df(x):
    return 4*x**3 - 2*x - 3

def phi(x):
    return (x**2 + 3*x + 3)**0.25

m = df(a)
xs = [a + i / 200 for i in range(101)]
ys = [f(x) for x in xs]
ticks = xs[::20]
tick_labels = [f"{x:g}" for x in ticks]
tick_labels[0] = f"a = {a:g}"
tick_labels[-1] = f"b = {b:g}"

# %%
print("\n")
print("1. Отделение корня")
print(f"f(a) = {f(a):.8f}, f(b) = {f(b):.8f}")

plt.figure()
plt.plot(xs, ys, label="f(x)")
plt.axhline(0, color="black")
plt.plot([a, b], [f(a), f(b)], "o", label="Концы отрезка")
plt.xticks(ticks, tick_labels)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Отделение корня")
plt.grid()
plt.legend()
print()
plt.show()

# %%
print("\n2. Метод половинного деления")
print(f"{'Шаг':>3} {'c':>12} {'f(c)':>12} {'Левый край':>12} {'Правый край':>12} {'Оценка':>12}")

left = a
right = b
step = 0
error = (right - left) / 2

plt.figure()
plt.plot(xs, ys, label="f(x)")
plt.axhline(0, color="black")
plt.axvline(a, color="gray", linestyle="--")
plt.axvline(b, color="gray", linestyle="--")
while error > eps:
    c = (left + right) / 2
    if f(left) * f(c) <= 0:
        right = c
    else:
        left = c

    step += 1
    error = (right - left) / 2
    print(f"{step:>3} {c:>12.8f} {f(c):>12.8f} {left:>12.8f} {right:>12.8f} {error:>12.8f}")

    if step <= 2:
        color = "tab:orange" if step == 1 else "tab:green"
        plt.plot([c, c], [0, f(c)], "o--", color=color, label=f"c{step} = {c:.3f}")
        level = -3 if step == 1 else -3.6
        plt.plot([left, right], [level, level], "o-", color=color,
                 label=f"Отрезок после деления {step}")

root = (left + right) / 2
bisection = ("Половинное деление", root, step, error)

plt.xticks(ticks, tick_labels)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Первые два деления")
plt.grid()
plt.legend()
print()
plt.show()

# %%
print("\n3. Метод простой итерации")
q = 7 / (4 * 9.75**0.75)
print(f"q = {q:.8f}")
print(f"{'Шаг':>3} {'x(k-1)':>12} {'x(k)':>12} {'Оценка':>12}")

x = a
step = 0
while True:
    next_x = phi(x)
    error = q / (1 - q) * abs(next_x - x)
    step += 1
    print(f"{step:>3} {x:>12.8f} {next_x:>12.8f} {error:>12.8f}")
    x = next_x
    if error <= eps:
        break

iteration = ("Простая итерация", x, step, error)

first_x = phi(a)
plt.figure()
plt.plot(xs, xs, label="y = x")
plt.plot(xs, [phi(x) for x in xs], label="y = φ(x)")
plt.plot([a, a, first_x], [a, first_x, first_x], "o--", label="Первый шаг")
plt.xticks(ticks, tick_labels)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Простая итерация")
plt.grid()
plt.legend()
print()
plt.show()

# %%
print("\n4. Метод Ньютона")
print(f"m = {m:.8f}")
print(f"{'Шаг':>3} {'x(k-1)':>12} {'x(k)':>12} {'f(x(k))':>12} {'Оценка':>12}")

x = b
step = 0
while True:
    next_x = x - f(x) / df(x)
    error = abs(f(next_x)) / m
    step += 1
    print(f"{step:>3} {x:>12.8f} {next_x:>12.8f} {f(next_x):>12.8f} {error:>12.8f}")
    if step == 1:
        first_x = next_x
    x = next_x
    if error <= eps:
        break

newton = ("Ньютон", x, step, error)

plt.figure()
plt.plot(xs, ys, label="f(x)")
plt.axhline(0, color="black")
plt.plot([first_x, b], [0, f(b)], "o-", label="Касательная")
plt.xticks(ticks, tick_labels)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Первый шаг метода Ньютона")
plt.grid()
plt.legend()
print()
plt.show()

# %%
print("\n5. Метод хорд с закреплённым концом")
print(f"{'Шаг':>3} {'x(k-1)':>12} {'x(k)':>12} {'f(x(k))':>12} {'Оценка':>12}")

x = a
step = 0
while True:
    next_x = x - f(x) * (b - x) / (f(b) - f(x))
    error = abs(f(next_x)) / m
    step += 1
    print(f"{step:>3} {x:>12.8f} {next_x:>12.8f} {f(next_x):>12.8f} {error:>12.8f}")
    if step == 1:
        first_x = next_x
    x = next_x
    if error <= eps:
        break

chord = ("Хорды с закреплённым концом", x, step, error)

plt.figure()
plt.plot(xs, ys, label="f(x)")
plt.axhline(0, color="black")
plt.plot([a, first_x, b], [f(a), 0, f(b)], "o-", label="Хорда")
plt.xticks(ticks, tick_labels)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Первый шаг метода хорд")
plt.grid()
plt.legend()
print()
plt.show()

# %%
print("\n6. Метод секущих")
print(f"{'Шаг':>3} {'x(k-1)':>12} {'x(k)':>12} {'x(k+1)':>12} {'f(x(k+1))':>12} {'Оценка':>12}")

previous_x = a
x = b
step = 0
while True:
    next_x = x - f(x) * (x - previous_x) / (f(x) - f(previous_x))
    error = abs(f(next_x)) / m
    step += 1
    print(f"{step:>3} {previous_x:>12.8f} {x:>12.8f} {next_x:>12.8f} {f(next_x):>12.8f} {error:>12.8f}")
    if step == 1:
        x2 = next_x
    if step == 2:
        x3 = next_x
    previous_x = x
    x = next_x
    if error <= eps:
        break

secant = ("Секущие", x, step, error)

plt.figure()
plt.plot(xs, ys, label="f(x)")
plt.axhline(0, color="black")
plt.plot([a, x2, b], [f(a), 0, f(b)], "o-", label="Первая секущая")
plt.plot([x2, x3, b], [f(x2), 0, f(b)], "o-", label="Вторая секущая")
plt.xticks(ticks, tick_labels)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Первые два шага метода секущих")
plt.grid()
plt.legend()
print()
plt.show()

# %%
print("\n7. Комбинированный метод")
print(f"{'Шаг':>3} {'Левый край':>12} {'Правый край':>12} {'f(l)':>12} {'f(r)':>12} {'Оценка':>12}")

left = a
right = b
step = 0
error = (right - left) / 2
while error > eps:
    new_left = left - f(left) * (right - left) / (f(right) - f(left))
    new_right = right - f(right) / df(right)
    left = new_left
    right = new_right
    error = (right - left) / 2
    step += 1
    print(f"{step:>3} {left:>12.8f} {right:>12.8f} {f(left):>12.8f} {f(right):>12.8f} {error:>12.8f}")
    if step == 1:
        left1 = left
        right1 = right

root = (left + right) / 2
combined = ("Хорды и касательные", root, step, error)

plt.figure()
plt.plot(xs, ys, label="f(x)")
plt.axhline(0, color="black")
plt.plot([a, left1, b], [f(a), 0, f(b)], "o-", label="Хорда")
plt.plot([right1, b], [0, f(b)], "o-", label="Касательная")
plt.xticks(ticks, tick_labels)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Первый шаг комбинированного метода")
plt.grid()
plt.legend()
print()
plt.show()

# %%
print("\n8. Сравнение методов")
print(f"{'Метод':<28} {'Корень':>12} {'Шаги':>5} {'Верхняя оценка':>15}")
for method, root, steps, error in [bisection, iteration, newton, chord, secant, combined]:
    print(f"{method:<28} {root:>12.8f} {steps:>5} {error:>15.8f}")
print("\n")
