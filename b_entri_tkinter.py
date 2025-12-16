import tkinter as tk

def tampilkan():
    nama = entry.get()
    label_hasil.config(text=f"Halo, {nama}")

root = tk.Tk()
root.title("Input Tkinter")

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Submit", command=tampilkan)
button.pack()

label_hasil = tk.Label(root, text="")
label_hasil.pack()

root.mainloop()
