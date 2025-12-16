import tkinter as tk
from tkinter import ttk, messagebox

# =====================
# Fungsi
# =====================
def save_data():
    if nim.get() == "" or nama.get() == "":
        messagebox.showwarning("Warning", "NIM dan Nama wajib diisi!")
        return

    tree.insert("", "end", values=(
        nim.get(),
        nama.get(),
        matkul.get(),
        tgl.get(),
        hp.get()
    ))
    clear_data()

def clear_data():
    nim.set("")
    nama.set("")
    matkul.set("")
    tgl.set("")
    hp.set("")

def delete_data():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Pilih data yang ingin dihapus!")
        return
    tree.delete(selected)

def select_item(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0], "values")
        nim.set(values[0])
        nama.set(values[1])
        matkul.set(values[2])
        tgl.set(values[3])
        hp.set(values[4])

# =====================
# Window
# =====================
root = tk.Tk()
root.title("Data Mahasiswa")
root.geometry("800x500")
root.resizable(False, False)

# =====================
# Variabel
# =====================
nim = tk.StringVar()
nama = tk.StringVar()
matkul = tk.StringVar()
tgl = tk.StringVar()
hp = tk.StringVar()

# =====================
# Form
# =====================
frame_form = tk.Frame(root, padx=20, pady=10)
frame_form.pack(fill="x")

tk.Label(frame_form, text="NIM").grid(row=0, column=0, sticky="w")
tk.Entry(frame_form, textvariable=nim, width=30).grid(row=0, column=1)

tk.Label(frame_form, text="Nama").grid(row=1, column=0, sticky="w")
tk.Entry(frame_form, textvariable=nama, width=30).grid(row=1, column=1)

tk.Label(frame_form, text="Mata Kuliah").grid(row=2, column=0, sticky="w")
tk.Entry(frame_form, textvariable=matkul, width=30).grid(row=2, column=1)

tk.Label(frame_form, text="Tanggal Lahir").grid(row=3, column=0, sticky="w")
tk.Entry(frame_form, textvariable=tgl, width=30).grid(row=3, column=1)

tk.Label(frame_form, text="No. Handphone").grid(row=4, column=0, sticky="w")
tk.Entry(frame_form, textvariable=hp, width=30).grid(row=4, column=1)

# =====================
# Tombol
# =====================
frame_btn = tk.Frame(root, pady=10)
frame_btn.pack()

tk.Button(frame_btn, text="Save", width=10, command=save_data).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="Clear", width=10, command=clear_data).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="Delete", width=10, bg="red", fg="white", command=delete_data).grid(row=0, column=2, padx=5)

# =====================
# Tabel
# =====================
frame_table = tk.Frame(root)
frame_table.pack(fill="both", expand=True, padx=20)

columns = ("NIM", "Nama", "Mata Kuliah", "Tanggal Lahir", "No HP")
tree = ttk.Treeview(frame_table, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=140)

tree.pack(fill="both", expand=True)
tree.bind("<<TreeviewSelect>>", select_item)

root.mainloop()
