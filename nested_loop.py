from time import perf_counter #mencatat wkatu
import tracemalloc #penggunaan memori


def cek_duplikasi_nested_loop(data_awal, data_baru):
    tracemalloc.start()
    mulai = perf_counter()
    email_terdaftar = [
        peserta["email"].strip().lower()
        for peserta in data_awal
    ]
    duplikat = []
    langkah = []
    jumlah_perbandingan = 0
    
    hasil_per_data = []

    posisi_ditemukan = None
    peserta_ditemukan = None

    for nomor, peserta in enumerate(data_baru, start=1):
        email_baru = peserta["email"].strip().lower()
        ditemukan = False
        detail_perbandingan = []
        jumlah_perbandingan_data = 0
        posisi_ditemukan_data = None
        jumlah_data_diperiksa = len(email_terdaftar)
        for posisi, email_lama in enumerate(
            email_terdaftar
        ):
            jumlah_perbandingan += 1
            jumlah_perbandingan_data += 1
            sama = email_baru == email_lama
            detail_perbandingan.append({
                "email_diperiksa": email_baru,
                "email_pembanding": email_lama,
                "posisi": posisi + 1,
                "hasil": (
                    "Sama"
                    if sama
                    else "Tidak sama"
                )
            })
            if sama:
                ditemukan = True
                posisi_ditemukan = posisi
                peserta_ditemukan = peserta
                posisi_ditemukan_data = posisi
                break
        if ditemukan:
            status = "Duplikat"
            keterangan = (
                "Email sudah ditemukan. "
                "Perbandingan dihentikan."
            )
            duplikat.append(peserta)
        else:
            status = "Bukan Duplikat"
            keterangan = (
                "Email belum ditemukan dan "
                "ditambahkan ke daftar."
            )
            email_terdaftar.append(email_baru)

        if posisi_ditemukan_data is None:
            case_data = "Worst Case"
            kompleksitas_data = "O(n)"
        elif posisi_ditemukan_data == 0:
            case_data = "Best Case"
            kompleksitas_data = "O(1)"
        elif posisi_ditemukan_data == jumlah_data_diperiksa - 1:
            case_data = "Worst Case"
            kompleksitas_data = "O(n)"
        else:
            case_data = "Average Case"
            kompleksitas_data = "O(n)"

        hasil_per_data.append({
            "nomor": nomor,
            "nama": peserta["nama"],
            "email": peserta["email"],
            "status": status,
            "jumlah_data_diperiksa": jumlah_data_diperiksa,
            "posisi_ditemukan": (
                posisi_ditemukan_data + 1
                if posisi_ditemukan_data is not None
                else None
            ),
            "kompleksitas": kompleksitas_data,
            "case": case_data,
            "jumlah_perbandingan": jumlah_perbandingan_data
        })

        langkah.append({
            "nomor": nomor,
            "nama": peserta["nama"],
            "email": peserta["email"],
            "status": status,
            "keterangan": keterangan,
            "detail": detail_perbandingan
        })

    selesai = perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return {
        "duplikat": duplikat,
        "langkah": langkah,
        "hasil_per_data": hasil_per_data,
        "jumlah_perbandingan": jumlah_perbandingan,
        "waktu_eksekusi": selesai - mulai,
        "memori": peak,
        "posisi_ditemukan": posisi_ditemukan,
        "peserta_ditemukan": peserta_ditemukan
    }