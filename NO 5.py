import tkinter as tk

vk = ['a','i','u','e','o']
pr = [2,3,5,7,11,13,17,19]

def enkrip(t):
    out = ""
    c = 0
    for x in t:
        if x in vk:
            idx = vk.index(x)
            sh = pr[c % len(pr)]
            out += vk[(idx + sh) % 5]
            c += 1
        else:
            out += x
    return out

def dek(t):
    out = ""
    c = 0
    for x in t:
        if x in vk:
            idx = vk.index(x)
            sh = pr[c % len(pr)]
            out += vk[(idx - sh) % 5]
            c += 1
        else:
            out += x
    return out

def go_enc():
    h.delete(0,"end")
    d = a.get().lower()
    h.insert(0, enkrip(d))

def go_dec():
    h2.delete(0,"end")
    d = b.get().lower()
    h2.insert(0, dek(d))

w = tk.Tk()
w.title("Encrypt Decrypt - Hani Salsabilah")
w.geometry("360x240")

tk.Label(w, text="Encrypt").pack()

f = tk.Frame(w)
f.pack()
tk.Label(f, text="String ").grid(row=0,column=0)
a = tk.Entry(f, width=28)
a.grid(row=0,column=1)
tk.Button(f, text="encrypt", command=go_enc).grid(row=0,column=2)

tk.Label(f, text="hasil :").grid(row=1,column=0)
h = tk.Entry(f, width=28)
h.grid(row=1,column=1)

tk.Label(w, text="\nDecrypt").pack()

g = tk.Frame(w)
g.pack()
tk.Label(g, text="String ").grid(row=0,column=0)
b = tk.Entry(g, width=28)
b.grid(row=0,column=1)
tk.Button(g, text="decrypt", command=go_dec).grid(row=0,column=2)

tk.Label(g, text="hasil :").grid(row=1,column=0)
h2 = tk.Entry(g, width=28)
h2.grid(row=1,column=1)

w.mainloop()
