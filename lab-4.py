# Хижняк Тарас Володимирович, Курс - 3

import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ФУНКЦІЯ, ЯКУ ІНТЕРПОЛЮЄМО (завдання 4.1)
# Можеш змінити її на свою при потребі
def f(x):
    return np.sin(x)

# ФУНКЦІЯ ДЛЯ ОБЧИСЛЕННЯ ПОЛІНОМА ЛАГРАНЖА
def lagrange_polynomial(x, x_nodes, y_nodes):
    """
    Обчислення значення інтерполяційного полінома Лагранжа
    у точці x
    """
    n = len(x_nodes)
    P = 0

    for i in range(n):
        L = 1
        for j in range(n):
            if i != j:
                L *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        P += y_nodes[i] * L

    return P

# ПОБУДОВА ГРАФІКА
def plot_graph():
    a = float(entry_a.get())
    b = float(entry_b.get())

    # Крок інтерполяції
    h = (b - a) / 10

    # Вузли інтерполяції
    x_nodes = np.array([a + i * h for i in range(11)])
    y_nodes = f(x_nodes)

    # Точки для гладкого графіка
    x_plot = np.linspace(a, b, 400)
    y_func = f(x_plot)
    y_lagrange = [lagrange_polynomial(x, x_nodes, y_nodes) for x in x_plot]

    # Очищення попереднього графіка
    ax.clear()

    # Побудова графіків
    ax.plot(x_plot, y_func, label="f(x)", linewidth=2)
    ax.plot(x_plot, y_lagrange, "--", label="Поліном Лагранжа")
    ax.scatter(x_nodes, y_nodes, color="red", label="Вузли інтерполяції")

    ax.set_title("Інтерполяція поліномом Лагранжа")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend()
    ax.grid(True)

    canvas.draw()

# ГРАФІЧНИЙ ІНТЕРФЕЙС (Tkinter)
root = tk.Tk()
root.title("Інтерполяція поліномом Лагранжа")

# Ввід меж інтервалу
frame_input = ttk.Frame(root)
frame_input.pack(pady=10)

ttk.Label(frame_input, text="a =").grid(row=0, column=0, padx=5)
entry_a = ttk.Entry(frame_input, width=10)
entry_a.insert(0, "0")
entry_a.grid(row=0, column=1)

ttk.Label(frame_input, text="b =").grid(row=0, column=2, padx=5)
entry_b = ttk.Entry(frame_input, width=10)
entry_b.insert(0, "6.28")
entry_b.grid(row=0, column=3)

ttk.Button(frame_input, text="Побудувати графік", command=plot_graph)\
    .grid(row=0, column=4, padx=10)

# Область для графіка
fig, ax = plt.subplots(figsize=(7, 5))
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

root.mainloop()