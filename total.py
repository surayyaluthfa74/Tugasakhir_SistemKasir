from Modules.produk import produk

def hitung_total(jumlah_barang):

    total = 0

    for nama, data in jumlah_barang.items():

        jumlah = data["jumlah"]

        harga = produk[nama]

        total += harga * jumlah
        print (total)
    return total