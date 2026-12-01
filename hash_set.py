#HASH SET

from time import perf_counter #waktu eksekusi
import tracemalloc #penggunaan memori

#Fungsi untuk menentukan case dan kompleksitas waktu
def cek_duplikasi_hash_set(data_awal, data_baru):
    # Mulai pencatatan waktu dan memori
    tracemalloc.start()
    mulai = perf_counter()

    # 1. MEMBUAT HASH SET DARI DATA PESERTA AWAL
    sudah_terdaftar = {
        peserta["email"].strip().lower()
        for peserta in data_awal
    }

    # Simpan isi awal untuk ditampilkan nanti
    isi_awal_hash_set = sorted(sudah_terdaftar)

    # 2. VARIABEL HASIL
    duplikat = []
    langkah = []
    jumlah_pengecekan = 0

    # Menyimpan hasil setiap data
    hasil_per_data = []

    # 3. PROSES HASH SET
    for nomor, peserta in enumerate(data_baru, start=1):
        email = peserta["email"].strip().lower()

        # Satu email = satu kali pengecekan
        jumlah_pengecekan += 1

        # Karena Hash Set menggunakan lookup,
        # setiap data membutuhkan 1 kali pengecekan
        jumlah_pengecekan_data = 1

        # Pengecekan menggunakan Hash Set
        ditemukan = email in sudah_terdaftar
        if ditemukan:
            status = "Duplikat"
            keterangan = (
                "Email sudah ditemukan di Hash Set."
            )
            duplikat.append(peserta)

            kompleksitas_data = "O(1)"
            case_data = "Average Case"
        else:
            status = "Bukan Duplikat"
            keterangan = (
                "Email belum ada dan ditambahkan "
                "ke Hash Set."
            )
            sudah_terdaftar.add(email)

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

        # Simpan proses untuk ditampilkan
        langkah.append({
            "nomor": nomor,
            "nama": peserta["nama"],
            "email": peserta["email"],
            "status": status,
            "keterangan": keterangan,
            "ditemukan": ditemukan
        })

    # 4. SELESAI
    selesai = perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    # 5. KEMBALIKAN HASIL
    return {
        "duplikat": duplikat,
        "langkah": langkah,
        "hasil_per_data": hasil_per_data,
        "isi_awal_hash_set": isi_awal_hash_set,
        "isi_akhir_hash_set": sorted(sudah_terdaftar),
        "jumlah_pengecekan": jumlah_pengecekan,
        "waktu_eksekusi": selesai - mulai,
        "memori": peak
    }