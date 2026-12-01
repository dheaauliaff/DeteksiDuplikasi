# HASH SET #
#--------------------------------------------------------------------------------
    #import library
#--------------------------------------------------------------------------------
from time import perf_counter
# perf_counter buat ngitung waktu eksekusi program.
# Jadi, kita bisa tau berapa lama proses Hash Set berjalan.

import tracemalloc
# tracemalloc untuk ngukur penggunaan memori selama program dijalankan.

#--------------------------------------------------------------------------------
    # fugsi utama hash set
#--------------------------------------------------------------------------------
def cek_duplikasi_hash_set(data_awal, data_baru):
    tracemalloc.start() #mulai mencatat penggunaan memori
    mulai = perf_counter() #nyatet waktu saat proses haset dimulai

    #menghitung COLLIOSIN
    jumlah_collision = [0]
    # Variabel ini digunakan untuk menghitung collision yang teramati
    # ketika Python membandingkan dua email berbeda yang memiliki nilai hash sama.
    
    # Kenapa menggunakan [0]?
    # Karena penghitung ini akan diubah dari dalam class EmailKey.
    # Dengan menggunakan list, nilai di dalamnya bisa ditambah
    # tanpa harus membuat ulang variabelnya.
#-----------------------------------------------------------------------------------
    # Class EMAILKEY
    class EmailKey:
        def __init__(self, email):
            self.email = email # nyimpan email yang akan diproses
            self.nilai_hash = hash(email) #ngubah email jadi nilai hash pake fungsi hash bawaan Python.

        def __hash__(self):
            # ngasih nilai hash ke Python Set.
            # Nilai ini digunakan Python untuk membantu menentukan lokasi penyimpanan data.
            return self.nilai_hash

        def __eq__(self, other):
            #mastiin objek yang dibandingkan merupakan objek EmailKey juga.
            if not isinstance(other, EmailKey):
                return NotImplemented

            # ngecek apakah ada dua email yang berbeda
            # tetapi punya nilai hash yang sama.
            
            # Kalau iya, penghitung collision ditambah 1.
            if (self.email != other.email and
                    self.nilai_hash == other.nilai_hash):
                jumlah_collision[0] += 1

            # Membandingkan isi email yang sebenarnya.
            # True berarti email sama, False berarti berbeda.
            return self.email == other.email

#-----------------------------------------------------------------------------------
    # Membuat Hash Set dari data awal
#-----------------------------------------------------------------------------------
    sudah_terdaftar = {
        EmailKey(peserta["email"].strip().lower())
        for peserta in data_awal
    }
    # ngambil semua email yang sudah masuk ke Hash Set,
    # kemudian mengurutkannya supaya mudah dibaca saat ditampilkan.
    isi_awal_hash_set = sorted(
        key.email for key in sudah_terdaftar
    )

#-----------------------------------------------------------------------------------
    #menyiapkan variabel untuk menyimpan hasil
#-----------------------------------------------------------------------------------
    duplikat = []  # nyimpan data peserta baru yang ternyata sudah terdaftar.
    langkah = []   # nyimpan proses pemeriksaan setiap peserta baru, termasuk status dan keterangannya.
    jumlah_pengecekan = 0 # ngitung berapa kali operasi pencarian dilakukan.
                        # Setiap satu email baru dihitung sebagai satu kali pencarian.
    hasil_per_data = []# nyimpan hasil pemeriksaan setiap peserta secara terpisah,
                        # seperti nama, email, status, case, dan jumlah pengecekan.

#-----------------------------------------------------------------------------------
    #proses pencarian duplikasi menggunakan Hash Set
#-----------------------------------------------------------------------------------
    # enumerate untuk memberikan nomor urut pada setiap peserta baru, dimulai dari angka 1.
    for nomor, peserta in enumerate(data_baru, start=1):
        # ngambil email peserta, hapus spasi di awal/akhir dan ngubah huruf menjadi huruf kecil.
        email = peserta["email"].strip().lower()

        # ngubah email menjadi objek EmailKey. Objek ini memiliki nilai hash dan fungsi pembanding.
        key = EmailKey(email)

        # Menambah jumlah operasi pencarian sebanyak 1
        jumlah_pengecekan += 1

        # Setiap satu email baru melakukan satu operasi pencarian.
        # Ini bukan jumlah perbandingan internal Python.
        jumlah_pengecekan_data = 1

        # ngecek apakah email peserta baru sudah ada di Hash Set.
        ditemukan = key in sudah_terdaftar

#-----------------------------------------------------------------------------------
#kondisi jika email peserta sudah terdaftar
#-----------------------------------------------------------------------------------
        if ditemukan:
            status = "Duplikat"
            keterangan = "Email sudah ditemukan di Hash Set."
            duplikat.append(peserta) # Memasukkan peserta ke daftar duplikat
            kompleksitas_data = "O(1)"
            case_data = "Average Case"

#-----------------------------------------------------------------------------------
#kondisi jika email peserta belum terdaftar
#-----------------------------------------------------------------------------------
        else:
            status = "Bukan Duplikat"
            keterangan = "Email belum ada dan ditambahkan ke Hash Set."
            sudah_terdaftar.add(key) # Menambahkan peserta baru ke Hash Set supaya email tersebut bisa diperiksa
            kompleksitas_data = "O(1)"
            case_data = "Average Case"

        # ----------------------------------------------------
        # Simpan hasil per data
        # ----------------------------------------------------

        hasil_per_data.append({
            "nomor": nomor,
            "nama": peserta["nama"],
            "email": peserta["email"],
            "status": status,
            "kompleksitas": kompleksitas_data,
            "case": case_data,
            "jumlah_pengecekan": jumlah_pengecekan_data
        })

        langkah.append({
            "nomor": nomor,
            "nama": peserta["nama"],
            "email": peserta["email"],
            "status": status,
            "keterangan": keterangan,
            "ditemukan": ditemukan
        })

#-----------------------------------------------------------------------------------
#menghitung waktu eksekusi dan penggunaan memori
#-----------------------------------------------------------------------------------
    selesai = perf_counter() # Mencatat waktu ketika seluruh proses Hash Set selesai

    # ngambil informasi penggunaan memori.
    # current = memori yang sedang digunakan saat pengukuran.
    # peak = penggunaan memori tertinggi selama pengukuran.
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop() # Menghentikan pencatatan penggunaan memori

#-----------------------------------------------------------------------------------
    # Mengembalikan hasil pemeriksaan duplikasi dalam bentuk dictionary.
#-----------------------------------------------------------------------------------
    return {
        "duplikat": duplikat,
        "langkah": langkah,
        "hasil_per_data": hasil_per_data,
        "isi_awal_hash_set": isi_awal_hash_set,
        "isi_akhir_hash_set": sorted(
            key.email for key in sudah_terdaftar
        ),
        "jumlah_pengecekan": jumlah_pengecekan,
        "jumlah_collision": jumlah_collision[0],
        "waktu_eksekusi": selesai - mulai,
        "memori": peak
    }















#__hash__() menggunakan fungsi hash bawaan Python untuk menghasilkan nilai hash email.
#__eq__() dipanggil Python ketika perlu membandingkan objek yang memiliki hash sama.
# from time import perf_counter #waktu eksekusi
# import tracemalloc #penggunaan memori

# #Fungsi untuk menentukan case dan kompleksitas waktu
# def cek_duplikasi_hash_set(data_awal, data_baru):
#     # Mulai pencatatan waktu dan memori
#     tracemalloc.start()
#     mulai = perf_counter()

#     # 1. MEMBUAT HASH SET DARI DATA PESERTA AWAL
#     sudah_terdaftar = {
#         peserta["email"].strip().lower()
#         for peserta in data_awal
#     }

#     # Simpan isi awal untuk ditampilkan nanti
#     isi_awal_hash_set = sorted(sudah_terdaftar)

#     # 2. VARIABEL HASIL
#     duplikat = []
#     langkah = []
#     jumlah_pengecekan = 0

#     # Menyimpan hasil setiap data
#     hasil_per_data = []

#     # 3. PROSES HASH SET
#     for nomor, peserta in enumerate(data_baru, start=1):
#         email = peserta["email"].strip().lower()

#         # Satu email = satu kali pengecekan
#         jumlah_pengecekan += 1

#         # Karena Hash Set menggunakan lookup,
#         # setiap data membutuhkan 1 kali pengecekan
#         jumlah_pengecekan_data = 1

#         # Pengecekan menggunakan Hash Set
#         ditemukan = email in sudah_terdaftar
#         if ditemukan:
#             status = "Duplikat"
#             keterangan = (
#                 "Email sudah ditemukan di Hash Set."
#             )
#             duplikat.append(peserta)

#             kompleksitas_data = "O(1)"
#             case_data = "Average Case"
#         else:
#             status = "Bukan Duplikat"
#             keterangan = (
#                 "Email belum ada dan ditambahkan "
#                 "ke Hash Set."
#             )
#             sudah_terdaftar.add(email)

#             kompleksitas_data = "O(1)"
#             case_data = "Average Case"
#         # ----------------------------------------------------
#         # Simpan hasil per data
#         # ----------------------------------------------------
#         hasil_per_data.append({
#             "nomor": nomor,
#             "nama": peserta["nama"],
#             "email": peserta["email"],
#             "status": status,
#             "kompleksitas": kompleksitas_data,
#             "case": case_data,
#             "jumlah_pengecekan": jumlah_pengecekan_data
#         })

#         # Simpan proses untuk ditampilkan
#         langkah.append({
#             "nomor": nomor,
#             "nama": peserta["nama"],
#             "email": peserta["email"],
#             "status": status,
#             "keterangan": keterangan,
#             "ditemukan": ditemukan
#         })

#     # 4. SELESAI
#     selesai = perf_counter()
#     current, peak = tracemalloc.get_traced_memory()
#     tracemalloc.stop()

#     # 5. KEMBALIKAN HASIL
#     return {
#         "duplikat": duplikat,
#         "langkah": langkah,
#         "hasil_per_data": hasil_per_data,
#         "isi_awal_hash_set": isi_awal_hash_set,
#         "isi_akhir_hash_set": sorted(sudah_terdaftar),
#         "jumlah_pengecekan": jumlah_pengecekan,
#         "waktu_eksekusi": selesai - mulai,
#         "memori": peak
#     }