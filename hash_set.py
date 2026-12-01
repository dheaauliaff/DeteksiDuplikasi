# #HASH SET

from time import perf_counter
import tracemalloc

def cek_duplikasi_hash_set(data_awal, data_baru):
    tracemalloc.start()
    mulai = perf_counter()

    # Penghitung collision yang teramati
    jumlah_collision = [0]

    # Class untuk mengamati collision pada Python Set
    class EmailKey:
        def __init__(self, email):
            self.email = email
            self.nilai_hash = hash(email)

        def __hash__(self):
            return self.nilai_hash

        def __eq__(self, other):
            if not isinstance(other, EmailKey):
                return NotImplemented

            # Email berbeda tetapi memiliki hash yang sama
            if (self.email != other.email and
                    self.nilai_hash == other.nilai_hash):
                jumlah_collision[0] += 1

            return self.email == other.email

    # Membuat Hash Set dari data awal
    sudah_terdaftar = {
        EmailKey(peserta["email"].strip().lower())
        for peserta in data_awal
    }

    isi_awal_hash_set = sorted(
        key.email for key in sudah_terdaftar
    )

    duplikat = []
    langkah = []
    jumlah_pengecekan = 0
    hasil_per_data = []

    for nomor, peserta in enumerate(data_baru, start=1):
        email = peserta["email"].strip().lower()
        key = EmailKey(email)

        jumlah_pengecekan += 1
        jumlah_pengecekan_data = 1

        ditemukan = key in sudah_terdaftar

        if ditemukan:
            status = "Duplikat"
            keterangan = "Email sudah ditemukan di Hash Set."
            duplikat.append(peserta)
            kompleksitas_data = "O(1)"
            case_data = "Average Case"


        else:
            status = "Bukan Duplikat"
            keterangan = "Email belum ada dan ditambahkan ke Hash Set."
            sudah_terdaftar.add(key)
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

    selesai = perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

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