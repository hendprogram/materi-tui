import tkinter as tk

root = tk.Tk()
root.title("Program Pertama Tkinter")
root.geometry("300x200")

label = tk.Label(root, text="Halo, ini Tkinter!")
label.pack()

root.mainloop()
