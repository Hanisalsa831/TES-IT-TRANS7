import tkinter as tk
from tkinter import messagebox

def tampilkan():
    try:
        jumlah = int(input_n.get())
        if jumlah <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Isi jumlah dengan angka yang benar.")
        return

    hasil = []
    angka = 1
    hitung = 0

    while hitung < jumlah:
        teks = str(angka)
        a = (angka % 3 == 0)
        b = ("3" in teks)

        if a and b:
            hasil.append("SEVEN")
        elif a or b:
            hasil.append("TRANS")
        else:
            hasil.append(teks)

        angka += 2
        hitung += 1

    area_hasil.config(state="normal")
    area_hasil.delete(1.0, tk.END)

    for item in hasil:
        area_hasil.insert(tk.END, item + "\n")

    area_hasil.config(state="disabled")

root = tk.Tk()
root.title("Deret Bilangan Ganjil - Hani Salsabilah ")
root.geometry("450x300")

tk.Label(root, text="Masukkan jumlah deret:").pack(pady=10)
input_n = tk.Entry(root, width=10)
input_n.pack()

tk.Button(root, text="Proses", width=15, command=tampilkan).pack(pady=15)

tk.Label(root, text="Hasil:").pack()
area_hasil = tk.Text(root, width=40, height=10, state="disabled")
area_hasil.pack()

root.mainloop()
