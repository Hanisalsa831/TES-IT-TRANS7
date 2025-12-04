import tkinter as tk
from tkinter import messagebox

def fibonacci(n):
    fib = [1, 1]
    for i in range(2, n):
        fib.append(fib[-1] + fib[-2])
    return fib

def run_fibo():
    try:
        baris = int(entry_baris.get())
        if baris <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Input harus angka dan lebih dari 0!")
        return

    total = baris * (baris + 1) // 2

    fib = fibonacci(total)

    output = ""
    index = 0
    for i in range(1, baris + 1):
        row = fib[index:index + i]
        output += " ".join(map(str, row)) + "\n"
        index += i

    text_hasil.config(state="normal")
    text_hasil.delete(1.0, tk.END)
    text_hasil.insert(tk.END, output)
    text_hasil.config(state="disabled")

root = tk.Tk()
root.title("Deret Fibonacci Bertingkat - Hani Salsabilah")
root.geometry("500x350")

tk.Label(root, text="Jumlah Baris:", font=("Arial", 11)).pack(pady=10)
entry_baris = tk.Entry(root, width=10, font=("Arial", 12))
entry_baris.pack()

btn = tk.Button(root, text="Run", font=("Arial", 11), width=20, command=run_fibo)
btn.pack(pady=15)

tk.Label(root, text="Hasil:", font=("Arial", 11)).pack()
text_hasil = tk.Text(root, width=50, height=12, font=("Consolas", 11), state="disabled")
text_hasil.pack()

root.mainloop()
