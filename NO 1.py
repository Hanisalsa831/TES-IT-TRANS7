import tkinter as tk
from tkinter import messagebox

def deret_genap(n):
    lst = []
    for i in range(1, n+1):
        lst.append(i*2)
    return lst

def cek_prima(a):
    if a < 2:
        return False
    for i in range(2, int(a**0.5)+1):
        if a % i == 0:
            return False
    return True

def deret_prima(n):
    hasil = []
    x = 2
    while len(hasil) < n:
        if cek_prima(x):
            hasil.append(x)
        x += 1
    return hasil

def deret_fibo(n):
    if n == 1:
        return [1]
    f = [1,1]
    while len(f) < n:
        f.append(f[-1] + f[-2])
    return f

def jalan():
    try:
        n = int(bx.get())
    except:
        messagebox.showerror("Error", "Counter harus angka!")
        return

    e1.delete(0,"end")
    e2.delete(0,"end")
    e3.delete(0,"end")

    e1.insert(0, ",".join(str(i) for i in deret_genap(n)))
    e2.insert(0, ",".join(str(i) for i in deret_prima(n)))
    e3.insert(0, ",".join(str(i) for i in deret_fibo(n)))

root = tk.Tk()
root.title("Deret - Hani Salsabilah")
root.geometry("550x230")

tk.Label(root, text="Counter").grid(row=0,column=0,padx=15,pady=12)
bx = tk.Entry(root, width=10)
bx.grid(row=0,column=1)

tk.Button(root, text="Tampilkan", width=18, command=jalan).grid(row=0,column=2,padx=10)

tk.Label(root, text="Deret Genap").grid(row=1,column=0,sticky="w",padx=15)
e1 = tk.Entry(root, width=60)
e1.grid(row=1,column=1,columnspan=2,pady=4)

tk.Label(root, text="Deret Prima").grid(row=2,column=0,sticky="w",padx=15)
e2 = tk.Entry(root, width=60)
e2.grid(row=2,column=1,columnspan=2,pady=4)

tk.Label(root, text="Fibonacci").grid(row=3,column=0,sticky="w",padx=15)
e3 = tk.Entry(root, width=60)
e3.grid(row=3,column=1,columnspan=2,pady=4)

root.mainloop()
