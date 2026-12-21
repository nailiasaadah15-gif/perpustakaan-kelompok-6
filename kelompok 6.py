# PROGRAM SISTEM PEMINJAMAN DAN PENGEMBALIAN BUKU
# KELOMPOK 6

"""
Program ini digunakan untuk mengelola peminjaman,
pengembalian buku, dan menghitung denda keterlambatan
secara otomatis.
"""

# 1. DATA BUKU MENGGUNAKAN LIST
buku_tersedia = [
    "Python Dasar",
    "Algoritma Pemrograman",
    "Basis Data",
    "Jaringan Komputer",
    "Sistem Operasi"
]

buku_dipinjam = []

# 2. VARIABEL DAN TIPE DATA
perpustakaan_aktif = True       # Boolean
total_denda_semua = 0.0         # Float
jumlah_transaksi = 0            # Integer
nama_perpustakaan = "Perpustakaan Kelompok 6"  # String

# Tarif denda
denda_normal = 2000.0
denda_berat = 5000.0

# 3. PROGRAM UTAMA
while perpustakaan_aktif:

    print("\n======================================")
    print(nama_perpustakaan)
    print("======================================")
    print("1. Lihat daftar buku")
    print("2. Pinjam buku")
    print("3. Kembalikan buku")
    print("4. Lihat buku yang dipinjam")
    print("5. Lihat laporan perpustakaan")
    print("6. Keluar")
    print("======================================", end="\n")

    pilihan = input("Pilih menu (1-6): ")

    # MENU 1: MENAMPILKAN DAFTAR BUKU
    if pilihan == "1":

        print("\nDAFTAR BUKU TERSEDIA")

        for nomor, buku in enumerate(buku_tersedia, start=1):
            print("{}. {}".format(nomor, buku))

        if len(buku_tersedia) == 0:
            print("Buku sedang tidak tersedia.")

    # MENU 2: PEMINJAMAN BUKU
    elif pilihan == "2":

        nama = input("Masukkan nama peminjam: ")

        if len(buku_tersedia) == 0:
            print("Maaf, semua buku sedang dipinjam.")

        else:
            jumlah = int(input("Jumlah buku yang ingin dipinjam: "))

            if jumlah <= 0:
                print("Jumlah buku harus lebih dari nol.")

            else:

                for i in range(jumlah):

                    if len(buku_tersedia) == 0:
                        print("Stok buku sudah habis.")
                        break

                    print("\nDaftar buku tersedia:")

                    for nomor, buku in enumerate(
                        buku_tersedia, start=1
                    ):
                        print("{}. {}".format(nomor, buku))

                    judul = input("Masukkan judul buku: ")

                    # Memeriksa ketersediaan buku
                    if judul not in buku_tersedia:
                        print("Buku tidak tersedia!")
                        continue

                    # Memindahkan buku menggunakan pop dan append
                    posisi = buku_tersedia.index(judul)
                    buku = buku_tersedia.pop(posisi)
                    buku_dipinjam.append(buku)

                    jumlah_transaksi += 1

                    print("Buku berhasil dipinjam!")

                print("\nNama peminjam:", nama)

    # MENU 3: PENGEMBALIAN BUKU
    elif pilihan == "3":

        if len(buku_dipinjam) == 0:
            print("Belum ada buku yang dipinjam.")

        else:

            print("\nDAFTAR BUKU YANG DIPINJAM")

            for nomor, buku in enumerate(buku_dipinjam, start=1):
                print("{}. {}".format(nomor, buku))

            judul = input("Masukkan judul buku: ")

            # Memeriksa buku yang akan dikembalikan
            if judul in buku_dipinjam:

                terlambat = int(
                    input("Jumlah hari keterlambatan: ")
                )

                # Menghitung denda
                if terlambat <= 0:
                    denda = 0.0

                elif terlambat <= 3:
                    denda = terlambat * denda_normal

                else:
                    denda = terlambat * denda_berat

                # Menghitung rata-rata denda per hari
                if terlambat > 0:
                    rata_rata = denda / terlambat
                else:
                    rata_rata = 0.0

                # Menghitung total denda
                total_denda_semua += denda

                # Status menggunakan ternary operator
                status = "Terlambat" if terlambat > 0 else "Tepat waktu"

                # Input pembayaran dalam bentuk float
                if denda > 0:
                    pembayaran = float(
                        input("Masukkan uang pembayaran: Rp")
                    )

                    if pembayaran >= denda:
                        kembalian = pembayaran - denda

                        status_bayar = (
                            "Lunas" if pembayaran == denda
                            else "Lunas, ada kembalian"
                        )

                    else:
                        kembalian = 0.0
                        kekurangan = denda - pembayaran
                        status_bayar = "Belum lunas"

                else:
                    pembayaran = 0.0
                    kembalian = 0.0
                    kekurangan = 0.0
                    status_bayar = "Tidak ada denda"

                # Memindahkan buku ke daftar tersedia
                posisi = buku_dipinjam.index(judul)
                buku = buku_dipinjam.pop(posisi)
                buku_tersedia.append(buku)

                # Mengurutkan daftar buku
                buku_tersedia.sort()

                # Menampilkan struk pengembalian
                print("\n======================================")
                print("          STRUK PENGEMBALIAN")
                print("======================================")
                print("Nama Buku       :", judul)
                print("Status          :", status)
                print("Terlambat       :", terlambat, "hari")
                print("Total Denda     : Rp{:,.0f}".format(denda))
                print("Rata-rata/Hari  : Rp{:,.0f}".format(rata_rata))
                print("Status Bayar    :", status_bayar)
                print("Kembalian       : Rp{:,.0f}".format(kembalian))

                if pembayaran < denda and denda > 0:
                    print(
                        "Kekurangan      : Rp{:,.0f}".format(kekurangan)
                    )

                print("======================================")
                print("Buku berhasil dikembalikan.")

            else:
                print("Buku tidak ditemukan dalam daftar pinjaman.")

    # MENU 4: MELIHAT BUKU YANG DIPINJAM
    elif pilihan == "4":

        print("\nBUKU YANG SEDANG DIPINJAM")

        if len(buku_dipinjam) == 0:
            print("Tidak ada buku yang dipinjam.")

        else:

            for nomor, buku in enumerate(buku_dipinjam, start=1):
                print("{}. {}".format(nomor, buku))

    # MENU 5: LAPORAN PERPUSTAKAAN
    elif pilihan == "5":

        print("\n======================================")
        print("       LAPORAN PERPUSTAKAAN")
        print("======================================")
        print("Buku tersedia :", len(buku_tersedia))
        print("Buku dipinjam :", len(buku_dipinjam))
        print("Total transaksi:", jumlah_transaksi)
        print(
            "Total denda   : Rp{:,.0f}".format(total_denda_semua)
        )
        print("======================================")

        if len(buku_dipinjam) >= 1 and jumlah_transaksi >= 1:
            print("Perpustakaan memiliki transaksi aktif.")
        elif len(buku_tersedia) == 0 or len(buku_dipinjam) > 0:
            print("Beberapa buku sedang tidak tersedia.")
        else:
            print("Semua buku tersedia.")

    # MENU 6: KELUAR
    elif pilihan == "6":

        print("\nTerima kasih telah menggunakan program.")
        perpustakaan_aktif = False

    else:
        print("Pilihan tidak valid, silakan coba lagi.")

print("\nProgram selesai.")