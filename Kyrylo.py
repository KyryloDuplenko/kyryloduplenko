import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


def generate():
    try:
        N = int(entry_n.get())
        S = int(entry_s.get())
    except ValueError:
        messagebox.showerror("Chyba", "N a S musia byť celé čísla.")
        return

    if N <= 0 or S <= 0:
        messagebox.showerror("Chyba", "N a S musia byť väčšie ako 0.")
        return


    nums = [i * S for i in range(N)]
    nums_within = [x for x in nums if 0 <= x <= 1000]


    if len(nums_within) < N:
        label_info.config(text=f"Poznámka: len {len(nums_within)} hodn. v rozsahu 0–1000 z požadovaných {N}.")
    else:
        label_info.config(text="")

    if not nums_within:
        messagebox.showinfo("Výsledok", "Žiadne čísla v rozsahu 0–1000.")
        label_min.config(text="Min: -")
        label_max.config(text="Max: -")
        label_diff.config(text="Rozdiel: -")
        clear_plot()
        return

    minimum = min(nums_within)
    maximum = max(nums_within)
    diff = maximum - minimum

    label_min.config(text=f"Min: {minimum}")
    label_max.config(text=f"Max: {maximum}")
    label_diff.config(text=f"Rozdiel: {diff}")

    plot_numbers(nums_within)

def plot_numbers(data):
    fig.clear()
    ax = fig.add_subplot(111)
    ax.plot(range(1, len(data)+1), data, marker='o')
    ax.set_title("Generované čísla (poradie vs hodnota)")
    ax.set_xlabel("Poradie")
    ax.set_ylabel("Hodnota")
    ax.grid(True)
    canvas.draw()

def clear_plot():
    fig.clear()
    canvas.draw()


root = tk.Tk()
root.title("Generátor čísel 0–1000 s krokom S")

frm = ttk.Frame(root, padding=12)
frm.grid(row=0, column=0, sticky="nsew")

ttk.Label(frm, text="N (počet):").grid(row=0, column=0, sticky="w")
entry_n = ttk.Entry(frm, width=12)
entry_n.grid(row=0, column=1, sticky="w")
entry_n.insert(0, "10")

ttk.Label(frm, text="S (krok):").grid(row=1, column=0, sticky="w")
entry_s = ttk.Entry(frm, width=12)
entry_s.grid(row=1, column=1, sticky="w")
entry_s.insert(0, "50")

btn_generate = ttk.Button(frm, text="Generovať", command=generate)
btn_generate.grid(row=2, column=0, columnspan=2, pady=8, sticky="ew")

label_min = ttk.Label(frm, text="Min: -")
label_min.grid(row=3, column=0, sticky="w", pady=(6,0))
label_max = ttk.Label(frm, text="Max: -")
label_max.grid(row=3, column=1, sticky="w", pady=(6,0))
label_diff = ttk.Label(frm, text="Rozdiel: -")
label_diff.grid(row=4, column=0, sticky="w")

label_info = ttk.Label(frm, text="", foreground="orange")
label_info.grid(row=5, column=0, columnspan=2, sticky="w", pady=(6,0))

fig = Figure(figsize=(6,3), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().grid(row=1, column=0, sticky="nsew", padx=12, pady=(0,12))

root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)

root.mainloop()
