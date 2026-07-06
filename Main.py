import tkinter as tk

from Modules.produk import produk
from Modules.tambah import tambah
from Modules.kurang import kurang
from Modules.update import update_tampilan

root = tk.Tk()

root.title("Sistem Kasir")
root.geometry("700x550")
root.configure(bg="#f0f0f0")

jumlah_barang = {}

judul = tk.Label(
    root,
    text="SISTEM KASIR",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0"
)

judul.pack(pady=10)

frame_produk = tk.Frame(
    root,
    bg="#f0f0f0"
)

frame_produk.pack()

label_keranjang = tk.Label(
    root,
    text="Keranjang",
    font=("Arial", 14, "bold"),
    bg="#f0f0f0"
)

label_keranjang.pack(pady=10)

listbox = tk.Listbox(
    root,
    width=45,
    height=6,
    font=("Arial", 10)
)

listbox.pack()

label_total = tk.Label(
    root,
    text="Total : Rp0",
    font=("Arial", 14, "bold"),
    bg="#f0f0f0"
)

label_total.pack(pady=10)

row = 0
col = 0

for nama, harga in produk.items():

    card = tk.Frame(
        frame_produk,
        bg="white",
        bd=1,
        relief="solid",
        padx=10,
        pady=10
    )

    card.grid(
        row=row,
        column=col,
        padx=10,
        pady=10
    )

    label_nama = tk.Label(
        card,
        text=nama,
        font=("Arial", 11, "bold"),
        bg="white"
    )

    label_nama.pack()

    label_harga = tk.Label(
        card,
        text=f"Harga : Rp{harga}",
        font=("Arial", 9),
        bg="white"
    )

    label_harga.pack()

    frame_tombol = tk.Frame(
        card,
        bg="white"
    )

    frame_tombol.pack(pady=5)

    label_jumlah = tk.Label(
        frame_tombol,
        text="0",
        width=4,
        bg="white",
        font=("Arial", 10)
    )

    label_jumlah.pack(side="left")

    jumlah_barang[nama] = {
        "jumlah": 0,
        "label": label_jumlah
    }

    btn_kurang = tk.Button(
        frame_tombol,
        text="-",
        width=3,
        command=lambda n=nama:
        [
            kurang(jumlah_barang, n),

            jumlah_barang[n]["label"].config(
                text=jumlah_barang[n]["jumlah"]
            ),

            update_tampilan(
                listbox,
                jumlah_barang,
                label_total
            )
        ]
    )

    btn_kurang.pack(side="left")

    btn_tambah = tk.Button(
        frame_tombol,
        text="+",
        width=3,
        command=lambda n=nama:
        [
            tambah(jumlah_barang, n),

            jumlah_barang[n]["label"].config(
                text=jumlah_barang[n]["jumlah"]
            ),

            update_tampilan(
                listbox,
                jumlah_barang,
                label_total
            )
        ]
    )

    btn_tambah.pack(side="left")

    col += 1

    if col > 2:
        col = 0
        row += 1

root.mainloop()