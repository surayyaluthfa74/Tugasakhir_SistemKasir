from Modules.produk import produk
from Modules.total import hitung_total

def update_tampilan(listbox, jumlah_barang, label_total):

    listbox.delete(0, "end")

    for nama, data in jumlah_barang.items():

        jumlah = data["jumlah"]

        harga = produk[nama]

        if jumlah > 0:

            subtotal = harga * jumlah

            listbox.insert(
                "end",
                f"{nama} x{jumlah} = Rp{subtotal}"
            )

    total = hitung_total(jumlah_barang)

    label_total.config(
        text=f"Total : Rp{total}"
    )