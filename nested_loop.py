from time import perf_counter #mencatat wkatu eksekusi algoritma
import tracemalloc #penggunaan penggunaan memori selama algoritma berjalan


# Fungsi utama untuk mendeteksi duplikasi menggunakan algoritma Nested Loop
# data_awal(n) = data peserta yang sudah terdaftar
# data_baru(m) = data peserta yang ingin diperiksa
def cek_duplikasi_nested_loop(data_awal, data_baru):
    tracemalloc.start()  # Memulai proses pelacakan penggunaan memori
    mulai = perf_counter() # Mencatat waktu ketika proses algoritma mulai dijalankan
    email_terdaftar = [ # Mengambil email dari setiap peserta pada data awal
        peserta["email"].strip().lower()
        for peserta in data_awal
    ]
    duplikat = [] # Menyimpan peserta yang terdeteksi sebagai duplikat
    langkah = [] # Menyimpan proses/langkah pemeriksaan setiap peserta
    jumlah_perbandingan = 0 # Menghitung total seluruh perbandingan yang dilakukan Nested Loop
    hasil_per_data = [] # Menyimpan hasil pemeriksaan masing-masing data baru

    # Menyimpan posisi data yang ditemukan
    # Digunakan untuk mengetahui posisi duplikat
    posisi_ditemukan = None
    peserta_ditemukan = None

    # ============================================================
    # LOOP LUAR / OUTER LOOP
    # ============================================================
    # Membandingkan setiap data baru satu per satu
    #membandingkan data baru (M)
    for nomor, peserta in enumerate(data_baru, start=1):
        email_baru = peserta["email"].strip().lower()         # Mengambil email peserta yang sedang diperiksa
        ditemukan = False #Menandai bahwa data belum ditemukan sebagai duplikat
        detail_perbandingan = []
        jumlah_perbandingan_data = 0 #Menghitung jumlah perbandingan khusus untuk peserta ini
        posisi_ditemukan_data = None # Menyimpan posisi data yang ditemukan
        
        # Menghitung jumlah data yang akan diperiksa
        # N = jumlah data yang sudah terdaftar
        jumlah_data_diperiksa = len(email_terdaftar)


        # ========================================================
        # LOOP DALAM / INNER LOOP
        # ========================================================
        # Membandingkan email peserta baru dengan setiap
        # email yang sudah terdaftar

        # BAGIAN UTAMA DARI NESTED LOOP

        # Outer Loop : data_baru (M)
        # Inner Loop : email_terdaftar (N)

        # Kompleksitas secara umum: O(M × N)
        #membandingkan dengan data yg ada (N)
        for posisi, email_lama in enumerate(
            email_terdaftar
        ):
            jumlah_perbandingan += 1 # Menambah total jumlah perbandingan
            jumlah_perbandingan_data += 1 # Menambah jumlah perbandingan untuk peserta yang sedang diperiksa
            sama = email_baru == email_lama # Membandingkan email baru dengan email lama
            # Menyimpan detail hasil perbandingan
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

            if sama: # Menandai bahwa data ditemukan
                ditemukan = True
                posisi_ditemukan = posisi
                peserta_ditemukan = peserta
                posisi_ditemukan_data = posisi
                break # Menghentikan INNER LOOP karena data sudah ditemukan

        # ========================================================
        # MENENTUKAN HASIL PEMERIKSAAN
        # ========================================================    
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
            # Menambahkan email baru ke daftar email terdaftar
            email_terdaftar.append(email_baru)
        
        # ========================================================
        # MENENTUKAN BEST / AVERAGE / WORST CASE
        # ========================================================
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

        # ========================================================
        # MENYIMPAN HASIL SETIAP DATA
        # ========================================================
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

        # ========================================================
        # MENYIMPAN DETAIL PROSES PEMBANDINGAN
        # ========================================================
        # Menyimpan seluruh langkah pemeriksaan peserta
        langkah.append({
            "nomor": nomor,
            "nama": peserta["nama"],
            "email": peserta["email"],
            "status": status,
            "keterangan": keterangan,
            "detail": detail_perbandingan
        })

    selesai = perf_counter()
    current, peak = tracemalloc.get_traced_memory() # current = penggunaan memori saat ini
    tracemalloc.stop()

    # ============================================================
    # MENGEMBALIKAN SEMUA HASIL
    # ============================================================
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