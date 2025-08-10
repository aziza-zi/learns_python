pilihan="y"
while pilihan=="y":
    print("""
    ========================
       **aziza cafee**
    ========================
    List Menu Minuman
    ------------------------
    a. Americano : Rp 25.000
    b. Capuchino : Rp 20.000
    c. Latte     : Rp 30.000
    d. Jus buah  : Rp 15.000

    List Menu Makanan
    ------------------------
    e. French fries : Rp 20.000
    f. Pizza        : Rp 45.000
    g. Chips        : Rp 25.000
    h. Donat gula   : Rp 15.000
    ========================"""
    )

    print("Identitas Pelanggan")
    namapelanggan = input("Masukkan nama pelanggan = ")
    alamatpelanggan = input("Masukkan alamat pelanggan = ")
    jeniskelamin = input("Masukkan jenis kelamin pelanggan = ")

    pesanminum = input("Masukkan list abjad menu Minuman = ")
    jmlpesanminum = int(input("Masukkan Jumlah Pesanan Minuman = "))
    pesanmakan = input("Masukkan list abjad menu Makanan = ")
    jmlpesanmakan = int(input("Masukkan Jumlah Pesanan Makanan = "))

    diskonminum = 0
    ket_diskon_minum = ""
    diskonmakan = 0
    ket_diskon_makan = ""

    # Proses Minuman
    if pesanminum=="a":
        listminuman="Americano"
        hargaminuman=25000*jmlpesanminum
    elif pesanminum=="b":
        listminuman="Capuchino"
        hargaminuman=20000*jmlpesanminum
    elif pesanminum=="c":
        listminuman="Latte"
        hargaminuman=30000*jmlpesanminum
    elif pesanminum=="d":
        listminuman="Jus buah"
        hargaminuman=15000*jmlpesanminum
    else:
        listminuman = "-"
        hargaminuman = 0

    if jmlpesanminum >= 5:
        diskonminum = 5000
        ket_diskon_minum = "Diskon minuman kopi: DAPAT Rp 5000"
    else:
        ket_diskon_minum = "Diskon minuman kopi: TIDAK DAPAT"

    ppnminuman = int(hargaminuman * 0.1)
    totalminuman = hargaminuman + ppnminuman - diskonminum

    # Proses Makanan
    if pesanmakan=="e":
        listmakanan="French fries"
        hargamakanan=20000*jmlpesanmakan
    elif pesanmakan=="f":
        listmakanan="Pizza"
        hargamakanan=45000*jmlpesanmakan
    elif pesanmakan=="g":
        listmakanan="Chips"
        hargamakanan=25000*jmlpesanmakan
    elif pesanmakan=="h":
        listmakanan="Donat gula"
        hargamakanan=15000*jmlpesanmakan
    else:
        listmakanan = "-"
        hargamakanan = 0

    if jmlpesanmakan >= 10:
        diskonmakan = 5000
        ket_diskon_makan = "Diskon makanan ringan: DAPAT Rp 5000"
    else:
        ket_diskon_makan = "Diskon makanan ringan: TIDAK DAPAT"

    ppnmakanan = int(hargamakanan * 0.1)
    totalmakanan = hargamakanan + ppnmakanan - diskonmakan

    totalbayar = totalminuman + totalmakanan

    print("\n---------------------------------")
    print("           AZIZA CAFEE")
    print("---------------------------------")
    print("Nama pelanggan         :", namapelanggan)
    print("Alamat pelanggan       :", alamatpelanggan)
    print("Jenis kelamin pelanggan:", jeniskelamin)
    print("Menu minuman           :", listminuman)
    print("Menu makanan           :", listmakanan)
    print("Jumlah Pesan Minuman   :", jmlpesanminum)
    print("Jumlah Pesan Makanan   :", jmlpesanmakan)
    print("Harga Minuman          : Rp", hargaminuman)
    print("PPN Minuman (10%)      : Rp", ppnminuman)
    print("Diskon Minuman         : Rp", diskonminum,ket_diskon_minum)
    print(ket_diskon_minum)
    print("Harga Makanan          : Rp", hargamakanan)
    print("PPN Makanan (10%)      : Rp", ppnmakanan)
    print("Diskon Makanan         : Rp", diskonmakan,ket_diskon_makan)
    print(ket_diskon_makan)
    print("---------------------------------")
    print("TOTAL YANG HARUS DIBAYAR: Rp", totalbayar)
    
    uangdibayar = int(input("Masukkan jumlah uang yang dibayarkan: Rp "))
    kembalian = uangdibayar - totalbayar
    print("Kembalian              : Rp", kembalian)
    print("---------------------------------")

    pilihan = input("Apakah Anda Ingin Order Kembali? (y/n) = ")