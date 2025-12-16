import tkinter as tk

def klik():
    label.config(text="Tombol ditekan!")

root = tk.Tk()
root.title("Contoh Button")
root.geometry("300x200")

label = tk.Label(root, text="Tekan tombol di bawah")
label.pack()

button = tk.Button(root, text="Klik Aku", command=klik)
button.pack()

root.mainloop()
