import pandas as pd

def menu_awal():
    while True:
        print("\n" + "=" * 55)
        print("   SELAMAT DATANG DI SISTEM ANTREAN CUCI VEHICLE   ".center(55))
        print("=" * 55)
        print("1. Login Kasir")
        print("2. Login Pemilik / Owner")
        print("0. Selesaikan Program / Keluar")
        print("=" * 55)

        pilihan = input("Masukkan Pilihan (Angka): ").strip()

        if pilihan == "1":
            login_sistem("kasir")
        elif pilihan == "2":
            login_sistem("owner")
        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan layanan kami! Program selesai.")
            break
        else:
            print("\n[Error] Pilihan tidak valid, harap masukkan angka yang benar.")

def login_sistem(role_target):
    label_role = "Kasir" if role_target == "kasir" else "Pemilik / Owner"

    try:
        df_users = pd.read_csv("users.csv")
    except FileNotFoundError:
        df_users = pd.DataFrame([
            {"username": "kasir", "password": "123", "role": "kasir"},
            {"username": "owner", "password": "admin", "role": "owner"}
        ])
        df_users.to_csv("users.csv", index=False)

    df_users["username"] = df_users["username"].astype(str).str.strip().str.lower()
    df_users["password"] = df_users["password"].astype(str).str.strip().str.lower()
    df_users["role"] = df_users["role"].astype(str).str.strip().str.lower()

    role_target = role_target.strip().lower()

    print("\n" + "=" * 45)
    print(f"         LOGIN ({label_role.upper()})         ")
    print("=" * 45)

    
    while True:
        username = input("Masukkan Username : ").strip().lower()

        if username == "0":
            return
        
        password = input("Masukkan Password : ").strip().lower()

        matched = df_users[(df_users["username"] == username) &
            (df_users["password"] == password) &
            (df_users["role"] == role_target)
        ]
        if len(matched) > 0:
            if role_target == "kasir":
                print(f"\n[Login Berhasil] Selamat datang, Kasir {username}!")
                menu_kasir(username)
            elif role_target == "owner":
                print(f"\n[Login Berhasil] Selamat datang, Pemilik {username}!")
                menu_owner()

            break
        else:
            print(f"\n[Error] Username atau Password salah untuk akses {label_role}!")
            print("Silakan masukkan username dan password kembali.")

   
def menu_kasir(username_kasir):
    while True:
        print("\n==============================")
        print("         MENU KASIR           ")
        print(f"  Login sebagai: {username_kasir}".ljust(30))
        print("==============================")
        print("1. Lihat Antrean Aktif")
        print("2. Rekap Matriks Status")
        print("3. Tambah Antrean Baru")
        print("4. Update Status Antrean")
        print("5. Proses Pembayaran & Struk")
        print("6. Batalkan Antrean")
        print("7. Cari Antrean")
        print("0. Logout (Kembali ke Menu Awal)")
        print("==============================")

        pilihan = input("Pilih menu (0-7): ").strip()

        if pilihan == "1":
            tampilkan_antrean_aktif()
        elif pilihan == "2":
            tampilkan_matriks_status()
        elif pilihan == "3":
            tambah_antrean()
        elif pilihan == "4":
            update_status_antrean()
        elif pilihan == "5":
            proses_pembayaran(username_kasir)
        elif pilihan == "6":
            batal_antrean()
        elif pilihan == "7":
            cari_antrean()
        elif pilihan == "0":
            print("\n[Logout] Berhasil keluar dari akun Kasir.")
            break
        else:
            print("[Error] Pilihan tidak valid.")


def tampilkan_antrean_aktif():
    try:
        df_antrean = pd.read_csv("antrean.csv")
    except FileNotFoundError:
        df_antrean = pd.DataFrame(columns=[
            "ID_Antrean", "Plat_Nomor", "Nama",
            "Jenis_Kendaraan", "Paket", "Harga", "Status"
        ])
        df_antrean.to_csv("antrean.csv", index=False)

    print("\n" + "=" * 65)
    print("DAFTAR ANTREAN AKTIF".center(65))
    print("=" * 65)

    if len(df_antrean) == 0:
        print("Tidak ada antrean aktif saat ini.")
    else:
        df_antrean.index = range(1, len(df_antrean) + 1)
        print(df_antrean)

    print("=" * 65)


def tampilkan_matriks_status():
    
    try:
        df_antrean = pd.read_csv("antrean.csv")
    except FileNotFoundError:
        df_antrean = pd.DataFrame()

    print("\n" + "=" * 55)
    print("REKAP MATRIKS STATUS".center(55))
    print("=" * 55)

    kategori_kendaraan = ["Mobil", "Motor"]
    daftar_status = ["Menunggu", "Sedang Dicuci"]

    for jenis in kategori_kendaraan:
        print(f"\nKategori: {jenis}")
        print("-" * 35)

        for st in daftar_status:
            if len(df_antrean) > 0:
                hasil = df_antrean[df_antrean["Jenis_Kendaraan"] == jenis]
                hasil = hasil[hasil["Status"] == st]
                jumlah = len(hasil)
            else:
                jumlah = 0

            print(f"Status = {st.ljust(13)} : {jumlah} unit")

    print("=" * 55)

def tambah_antrean():
    print("\n--- TAMBAH ANTREAN BARU ---")

    try:
        df_layanan = pd.read_csv("layanan.csv", dtype={"Harga": int})
    except FileNotFoundError:
        df_layanan = pd.DataFrame([
            {"ID_Paket": "P01", "Nama_Paket": "Cuci Motor Standard", "Jenis_Kendaraan": "Motor", "Harga": 15000},
            {"ID_Paket": "P02", "Nama_Paket": "Cuci Motor Express", "Jenis_Kendaraan": "Motor", "Harga": 25000},
            {"ID_Paket": "P03", "Nama_Paket": "Cuci Mobil Regular", "Jenis_Kendaraan": "Mobil", "Harga": 40000},
            {"ID_Paket": "P04", "Nama_Paket": "Cuci Mobil Premium Wax", "Jenis_Kendaraan": "Mobil", "Harga": 65000}
        ])
        df_layanan.to_csv("layanan.csv", index=False)

    print("\nPilihan Paket Cuci:")

    for i in range(len(df_layanan)):
        jenis = df_layanan["Jenis_Kendaraan"].iloc[i]
        nama_paket = df_layanan["Nama_Paket"].iloc[i]
        harga = int(df_layanan["Harga"].iloc[i])
        print(f"{i + 1}. [{jenis}] {nama_paket} - Rp{harga:,}")

    pilihan_input = input("\nPilih paket (nomor): ").strip()

    if not pilihan_input.isdigit():
        print("[Error] Input pilihan harus berupa angka!")
        return

    pilihan = int(pilihan_input) - 1

    if pilihan < 0 or pilihan >= len(df_layanan):
        print("[Error] Pilihan paket tidak valid!")
        return

    paket_terpilih = df_layanan.iloc[pilihan]

    plat = input("Masukkan Nomor Plat    : ").strip().upper()
    nama = input("Masukkan Nama Pelanggan: ").strip()

    if plat == "" or nama == "":
        print("[Error] Nomor plat dan nama pelanggan tidak boleh kosong!")
        return

    try:
        df_antrean = pd.read_csv("antrean.csv", dtype=str)
    except FileNotFoundError:
        df_antrean = pd.DataFrame(columns=[
            "ID_Antrean", "Plat_Nomor", "Nama",
            "Jenis_Kendaraan", "Paket", "Harga", "Status"
        ])

    id_antrean = f"A{len(df_antrean) + 1:03d}"

    data_baru = pd.DataFrame([{
        "ID_Antrean": id_antrean,
        "Plat_Nomor": plat,
        "Nama": nama,
        "Jenis_Kendaraan": str(paket_terpilih["Jenis_Kendaraan"]),
        "Paket": str(paket_terpilih["Nama_Paket"]),
        "Harga": str(int(paket_terpilih["Harga"])),
        "Status": "Menunggu"
    }])

    df_antrean = pd.concat([df_antrean, data_baru], ignore_index=True)
    df_antrean.to_csv("antrean.csv", index=False)

    print(f"[Berhasil] Antrean {id_antrean} berhasil ditambahkan!")


def update_status_antrean():
    tampilkan_antrean_aktif()

    try:
        df_antrean = pd.read_csv("antrean.csv", dtype=str)
    except FileNotFoundError:
        return

    if df_antrean.empty:
        return

    pilihan_input = input("\nPilih nomor urut antrean yang ingin diubah statusnya: ").strip()

    if not pilihan_input.isdigit():
        print("[Error] Input pilihan harus berupa angka!")
        return

    idx = int(pilihan_input) - 1

    if idx < 0 or idx >= len(df_antrean):
        print("[Error] Nomor urut antrean tidak valid!")
        return

    id_target = df_antrean.iloc[idx]["ID_Antrean"]

    print(f"Status antrean {id_target} saat ini: {df_antrean.iloc[idx]['Status']}")
    print("Pilih Status Baru:")
    print("1. Sedang Dicuci")
    print("2. Selesai")

    status_opt = input("Pilihan (1/2): ").strip()

    if status_opt == "1":
        df_antrean.iloc[idx, df_antrean.columns.get_loc("Status")] = "Sedang Dicuci"
    elif status_opt == "2":
        df_antrean.iloc[idx, df_antrean.columns.get_loc("Status")] = "Selesai"
    else:
        print("[Error] Pilihan status tidak valid!")
        return

    df_antrean.to_csv("antrean.csv", index=False)

    print(f"[Berhasil] Status antrean {id_target} diperbarui menjadi '{df_antrean.iloc[idx]['Status']}'.")


def proses_pembayaran(username_kasir):
    tampilkan_antrean_aktif()

    try:
        df_antrean = pd.read_csv("antrean.csv", dtype=str)
    except FileNotFoundError:
        return

    if df_antrean.empty:
        return

    pilihan_input = input("\nPilih nomor urut antrean yang akan dibayar: ").strip()

    if not pilihan_input.isdigit():
        print("[Error] Input pilihan harus berupa angka!")
        return

    idx = int(pilihan_input) - 1

    if idx < 0 or idx >= len(df_antrean):
        print("[Error] Nomor urut antrean tidak valid!")
        return

    row_target = df_antrean.iloc[idx]

    if row_target["Status"] != "Selesai":
        print(f"[Peringatan] Antrean masih dalam status '{row_target['Status']}'. Pengerjaan harus 'Selesai' terlebih dahulu.")
        return

    harga = int(row_target["Harga"])

    print(f"\nTotal Tagihan: Rp{harga:,}")

    bayar_input = input("Nominal Uang Bayar: Rp").strip()

    if not bayar_input.isdigit():
        print("[Error] Input pembayaran harus berupa angka!")
        return

    bayar = int(bayar_input)

    if bayar < harga:
        print("[Error] Nominal uang pembayaran kurang!")
        return

    kembalian = bayar - harga

    print("\n" + "=" * 40)
    print("         STRUK PEMBAYARAN CUCI         ")
    print("=" * 40)
    print(f"NO PLAT  : {row_target['Plat_Nomor']}")
    print(f"NAMA     : {row_target['Nama']}")
    print(f"PAKET    : {row_target['Paket']}")
    print("-" * 40)
    print(f"TOTAL    : Rp{harga:,}")
    print(f"BAYAR    : Rp{bayar:,}")
    print(f"KEMBALI  : Rp{kembalian:,}")
    print("=" * 40)
    print("    Terima Kasih Atas Kunjungan Anda!   \n")

    try:
        df_transaksi = pd.read_csv("transaksi.csv", dtype=str)
    except FileNotFoundError:
        df_transaksi = pd.DataFrame(columns=[
            "ID_Transaksi", "Plat_Nomor", "Paket", "Total_Bayar", "Kasir"
        ])

    id_trx = f"TRX{len(df_transaksi) + 1:04d}"

    data_trx = pd.DataFrame([{
        "ID_Transaksi": id_trx,
        "Plat_Nomor": row_target["Plat_Nomor"],
        "Paket": row_target["Paket"],
        "Total_Bayar": str(harga),
        "Kasir": username_kasir
    }])

    df_transaksi = pd.concat([df_transaksi, data_trx], ignore_index=True)
    df_transaksi.to_csv("transaksi.csv", index=False)

    df_antrean = df_antrean.drop(df_antrean.index[idx]).reset_index(drop=True)
    df_antrean.to_csv("antrean.csv", index=False)

    print(f"[Berhasil] Transaksi {id_trx} berhasil disimpan!")

def batal_antrean():
    tampilkan_antrean_aktif()

    try:
        df_antrean = pd.read_csv("antrean.csv")
    except FileNotFoundError:
        return

    if len(df_antrean) == 0:
        return

    pilihan_input = input("\nPilih nomor urut antrean yang ingin dibatalkan: ").strip()

    if not pilihan_input.isdigit():
        print("[Error] Input pilihan harus berupa angka!")
        return

    idx = int(pilihan_input) - 1

    if idx < 0 or idx >= len(df_antrean):
        print("[Error] Nomor urut antrean tidak valid!")
        return

    id_target = df_antrean.iloc[idx]["ID_Antrean"]

    df_antrean = df_antrean.drop(df_antrean.index[idx])
    df_antrean.index = range(0,len(df_antrean))
    df_antrean.to_csv("antrean.csv", index=False)

    print(f"[Berhasil] Antrean {id_target} telah dibatalkan.")


def cari_antrean():
    try:
        df_antrean = pd.read_csv("antrean.csv")
    except FileNotFoundError:
        print("Belum ada data antrean.")
        return

    if len(df_antrean) == 0:
        print("Belum ada antrean yang dapat dicari.")
        return

    plat = input("Masukkan nomor plat yang dicari: ").strip().upper()

    if plat == "":
        print("[Error] Nomor plat tidak boleh kosong!")
        return

    hasil = df_antrean[
        df_antrean["Plat_Nomor"].str.upper() == plat
    ]

    if len(hasil) > 0:
        print("\nData antrean ditemukan:")
        print(hasil)
    else:
        print("\nAntrean dengan nomor plat tersebut tidak ditemukan.")

def menu_owner():
    while True:
        print("\n==============================")
        print("        MENU PEMILIK          ")
        print("==============================")
        print("1. Kelola Akun Kasir")
        print("2. Laporan Keuangan & Transaksi")
        print("3. Kelola Tarif & Paket Cuci")
        print("4. Analisis Paket Terlaris")
        print("0. Logout (Kembali ke Menu Awal)")
        print("==============================")

        pilihan = input("Pilih menu (0-4): ").strip()

        if pilihan == "1":
            kelola_akun_kasir()
        elif pilihan == "2":
            tampil_laporan_keuangan()
        elif pilihan == "3":
            kelola_layanan()
        elif pilihan == "4":
            analisis_paket_terlaris()
        elif pilihan == "0":
            print("\n[Logout] Berhasil keluar dari akun Pemilik.")
            break
        else:
            print("[Error] Pilihan tidak valid.")

def kelola_akun_kasir():
    while True:
        print("\n--- KELOLA AKUN KASIR ---")
        print("1. Tambah Akun Kasir")
        print("2. Hapus Akun Kasir")
        print("0. Kembali ke Menu Pemilik")

        pilihan = input("Pilih menu (0-2): ").strip()

        if pilihan == "1":
            tambah_akun_kasir()
        elif pilihan == "2":
            hapus_akun_kasir()
        elif pilihan == "0":
            break
        else:
            print("[Error] Pilihan tidak valid.")

def tambah_akun_kasir():
    print("\n--- TAMBAH AKUN KASIR BARU ---")

    try:
        df_users = pd.read_csv("users.csv")
    except FileNotFoundError:
        df_users = pd.DataFrame([
            {"username": "kasir", "password": "123", "role": "kasir"},
            {"username": "owner", "password": "admin", "role": "owner"}
        ])
        df_users.to_csv("users.csv", index=False)

    df_users["username"] = df_users["username"].astype(str).str.strip().str.lower()
    df_users["password"] = df_users["password"].astype(str).str.strip()
    df_users["role"] = df_users["role"].astype(str).str.strip().str.lower()

    print("\nDaftar Kasir Saat Ini:")
    daftar_kasir = df_users[df_users["role"] == "kasir"]
    for nama_kasir in daftar_kasir["username"]:
        print(f"- {nama_kasir}")

    username_baru = input("\nUsername Kasir Baru : ").strip().lower()
    password_baru = input("Password Kasir Baru : ").strip()

    if username_baru == "" or password_baru == "":
        print("[Error] Username dan password tidak boleh kosong!")
        return

    if " " in username_baru or "," in username_baru:
        print("[Error] Username tidak boleh mengandung spasi atau koma!")
        return

    if username_baru in df_users["username"].values:
        print("[Error] Username sudah dipakai, gunakan username lain!")
        return

    data_user_baru = pd.DataFrame([{
        "username": username_baru,
        "password": password_baru,
        "role": "kasir"
    }])

    df_users = pd.concat([df_users, data_user_baru], ignore_index=True)
    df_users.to_csv("users.csv", index=False)

    print(f"[Berhasil] Akun kasir '{username_baru}' berhasil dibuat!")

def hapus_akun_kasir():
    print("\n--- HAPUS AKUN KASIR ---")

    try:
        df_users = pd.read_csv("users.csv")
    except FileNotFoundError:
        print("Belum ada data akun.")
        return

    df_users["username"] = df_users["username"].astype(str).str.strip().str.lower()
    df_users["password"] = df_users["password"].astype(str).str.strip()
    df_users["role"] = df_users["role"].astype(str).str.strip().str.lower()

    daftar_kasir = df_users[df_users["role"] == "kasir"]

    if len(daftar_kasir) == 0:
        print("Belum ada akun kasir.")
        return

    print("\nDaftar Akun Kasir:")
    nomor = 1
    for nama_kasir in daftar_kasir["username"]:
        print(f"{nomor}. {nama_kasir}")
        nomor = nomor + 1

    pilihan_input = input("Pilih nomor akun kasir yang akan dihapus: ").strip()

    if not pilihan_input.isdigit():
        print("[Error] Input harus berupa angka!")
        return

    idx = int(pilihan_input) - 1

    if idx < 0 or idx >= len(daftar_kasir):
        print("[Error] Nomor akun tidak valid!")
        return

    username_hapus = daftar_kasir.iloc[idx]["username"]

    konfirmasi = input(f"Yakin hapus akun '{username_hapus}'? (y/n): ").strip().lower()

    if konfirmasi != "y":
        print("[Batal] Akun tidak jadi dihapus.")
        return

    df_users = df_users.drop(daftar_kasir.index[idx])
    df_users.index = range(len(df_users))
    df_users.to_csv("users.csv", index=False)

    print(f"[Berhasil] Akun kasir '{username_hapus}' berhasil dihapus.")

def tampil_laporan_keuangan():
    try:
        df_transaksi = pd.read_csv("transaksi.csv")
    except FileNotFoundError:
        df_transaksi = pd.DataFrame(columns=[
            "ID_Transaksi", "Plat_Nomor", "Paket", "Total_Bayar", "Kasir"
        ])
        df_transaksi.to_csv("transaksi.csv", index=False)

    print("\n" + "=" * 70)
    print("LAPORAN KEUANGAN & TRANSAKSI".center(70))
    print("=" * 70)

    if len(df_transaksi) == 0:
        print("Belum ada riwayat transaksi tersimpan.")
    else:
        if "Kasir" not in df_transaksi.columns:
            df_transaksi["Kasir"] = "-"

    df_transaksi.index = range(1, len(df_transaksi) + 1)

    for i in range(1, len(df_transaksi) + 1):
        if str(df_transaksi.loc[i, "Kasir"]) == "nan":
            df_transaksi.loc[i, "Kasir"] = "-"

    print(df_transaksi)

    total_pemasukan = sum(df_transaksi["Total_Bayar"].astype(int))
    persentase_margin = 0.6
    estimasi_keuntungan = int(total_pemasukan * persentase_margin)

    print("=" * 60)
    print(f"Total Transaksi      : {len(df_transaksi)} transaksi")
    print(f"Total Pendapatan     : Rp{total_pemasukan:,}")
    print(f"Estimasi Keuntungan  : Rp{estimasi_keuntungan:,}")
    print("=" * 60)

def kelola_layanan():
    while True:
        print("\n--- MANAJEMEN TARIF & PAKET CUCI ---")
        print("1. Lihat Paket Layanan")
        print("2. Tambah Paket Layanan")
        print("3. Hapus Paket Layanan")
        print("4. Ubah Paket atau Tarif")
        print("0. Kembali ke Menu Pemilik")

        pilihan = input("Pilih menu (0-4): ").strip()

        try:
            df_layanan = pd.read_csv("layanan.csv")
        except FileNotFoundError:
            df_layanan = pd.DataFrame([
                {"ID_Paket": "P01", "Nama_Paket": "Cuci Motor Standard", "Jenis_Kendaraan": "Motor", "Harga": 15000},
                {"ID_Paket": "P02", "Nama_Paket": "Cuci Motor Express", "Jenis_Kendaraan": "Motor", "Harga": 25000},
                {"ID_Paket": "P03", "Nama_Paket": "Cuci Mobil Regular", "Jenis_Kendaraan": "Mobil", "Harga": 40000},
                {"ID_Paket": "P04", "Nama_Paket": "Cuci Mobil Premium Wax", "Jenis_Kendaraan": "Mobil", "Harga": 65000}
            ])
            df_layanan.to_csv("layanan.csv", index=False)

        if pilihan == "1":
            print("\n" + "=" * 55)

            if len(df_layanan) == 0:
                print("Belum ada paket layanan.")
            else:
                df_layanan.index = range(1, len(df_layanan) + 1)
                print(df_layanan)
                df_layanan.index = range(len(df_layanan))

            print("=" * 55)

        elif pilihan == "2":
            nomor_id = 0

            for id_lama in df_layanan["ID_Paket"]:
                angka = int(id_lama[1:])

                if angka > nomor_id:
                    nomor_id = angka

            id_p = f"P{nomor_id + 1:02d}"
            
            nama_p = input("Nama Paket Baru    : ").strip()

            if nama_p == "":
                print("[Error] Nama paket tidak boleh kosong!")
                continue

            print("Pilih Jenis Kendaraan:")
            print("1. Motor")
            print("2. Mobil")

            jenis_opt = input("Pilihan (1/2): ").strip()

            if jenis_opt == "1":
                jenis_p = "Motor"
            elif jenis_opt == "2":
                jenis_p = "Mobil"
            else:
                print("[Error] Pilihan jenis kendaraan tidak valid!")
                continue

            harga_input = input("Harga Paket (Rp)   : ").strip()

            if not harga_input.isdigit():
                print("[Error] Harga harus berupa angka!")
                continue

            if int(harga_input) <= 0:
                print("[Error] Harga harus lebih dari nol!")
                continue

            harga_p = int(harga_input)

            data_baru = pd.DataFrame([{
                "ID_Paket": id_p,
                "Nama_Paket": nama_p,
                "Jenis_Kendaraan": jenis_p,
                "Harga": harga_p
            }])

            df_layanan = pd.concat([df_layanan, data_baru])
            df_layanan.index = range(len(df_layanan))
            df_layanan.to_csv("layanan.csv", index=False)

            print(f"[Berhasil] Paket '{nama_p}' ditambahkan.")

        elif pilihan == "3":
            if len(df_layanan) == 0:
                print("Belum ada paket layanan untuk dihapus.")
                continue

            print("\n" + "=" * 55)

            df_layanan.index = range(1, len(df_layanan) + 1)
            print(df_layanan)
            df_layanan.index = range(len(df_layanan))

            print("=" * 55)

            pilihan_input = input("Pilih nomor paket yang akan dihapus: ").strip()

            if not pilihan_input.isdigit():
                print("[Error] Input harus berupa angka!")
                continue

            idx = int(pilihan_input) - 1

            if idx < 0 or idx >= len(df_layanan):
                print("[Error] Nomor paket tidak valid!")
                continue

            nama_del = df_layanan.iloc[idx]["Nama_Paket"]

            df_layanan = df_layanan.drop(df_layanan.index[idx])
            df_layanan.index = range(len(df_layanan))
            df_layanan.to_csv("layanan.csv", index=False)

            print(f"[Berhasil] Paket '{nama_del}' berhasil dihapus.")

        elif pilihan == "4":
            if len(df_layanan) == 0:
                print("Belum ada paket layanan.")
                continue

            print("\nDaftar Paket Layanan:")

            df_layanan.index = range(1, len(df_layanan) + 1)
            print(df_layanan)
            df_layanan.index = range(len(df_layanan))

            pilihan_input = input("Pilih nomor paket yang ingin diubah: ").strip()

            if not pilihan_input.isdigit():
                print("[Error] Input harus berupa angka!")
                continue

            idx = int(pilihan_input) - 1

            if idx < 0 or idx >= len(df_layanan):
                print("[Error] Nomor paket tidak valid!")
                continue

            nama_baru = input("Nama paket baru (Enter jika tetap): ").strip()
            harga_baru = input("Harga baru (Enter jika tetap): ").strip()

            if harga_baru != "" and not harga_baru.isdigit():
                print("[Error] Harga harus berupa angka!")
                continue
            if harga_baru != "" and int(harga_baru) <= 0:
                print("[Error] Harga harus lebih dari nol!")
                continue

            if nama_baru != "":
                df_layanan.at[idx, "Nama_Paket"] = nama_baru

            if harga_baru != "":
                df_layanan.at[idx, "Harga"] = int(harga_baru)

            df_layanan.to_csv("layanan.csv", index=False)

            print("[Berhasil] Data paket berhasil diperbarui!")
        

        elif pilihan == "0":
            break
        else:
            print("[Error] Pilihan tidak valid.")


def analisis_paket_terlaris():
    try:
        df_transaksi = pd.read_csv("transaksi.csv")
    except FileNotFoundError:
        df_transaksi = pd.DataFrame()

    print("\n--- ANALISIS PAKET TERLARIS ---")

    if len(df_transaksi) == 0:
        print("Belum ada data transaksi untuk dianalisis.")
        return

    jumlah_paket = {}

   
    for paket in df_transaksi["Paket"]:
    
        if paket in jumlah_paket:
            jumlah_paket[paket] = jumlah_paket[paket] + 1
        else:
            jumlah_paket[paket] = 1

    
    daftar_paket = []
    for paket in jumlah_paket:
        data = [paket, jumlah_paket[paket]]
        daftar_paket.append(data)

    
    for i in range(len(daftar_paket)):
        for j in range(i + 1, len(daftar_paket)):
            if daftar_paket[j][1] > daftar_paket[i][1]:
                data_temporary = daftar_paket[i]
                daftar_paket[i] = daftar_paket[j]
                daftar_paket[j] = data_temporary

    hasil = pd.DataFrame(
        daftar_paket,
        columns=["Nama Paket", "Jumlah Transaksi"]
    )
    hasil.index = range(1, len(hasil) + 1)

    print(hasil)

menu_awal()