import tkinter as tk
from tkinter import messagebox

def cek():
    t = inp.get()
    if t.strip() == "":
        messagebox.showerror("Error", "Input tidak boleh kosong")
        return

    s = t.replace(" ", "").lower()

    pal = (s == s[::-1])

    vok = "aiueo"
    jv = 0
    jk = 0
    for c in s:
        if c.isalpha():
            if c in vok:
                jv += 1
            else:
                jk += 1

    h = 'Kalimat "' + t + '" '
    if pal:
        h += "termasuk palindrome\n"
    else:
        h += "tidak termasuk palindrome\n"
    h += "Jumlah konsonan: " + str(jk) + "\n"
    h += "Jumlah vokal: " + str(jv)

    out.config(state="normal")
    out.delete("1.0", tk.END)
    out.insert(tk.END, h)
    out.config(state="disabled")

w = tk.Tk()
w.title("Palindrome Checker - Hani Salsabilah")
w.geometry("480x270")

tk.Label(w, text="Masukkan Kalimat:").pack(pady=8)

inp = tk.Entry(w, width=45)
inp.pack()

tk.Button(w, text="Proses", width=18, command=cek).pack(pady=12)

tk.Label(w, text="Hasil:").pack()

out = tk.Text(w, width=55, height=6, state="disabled")
out.pack()

w.mainloop()
