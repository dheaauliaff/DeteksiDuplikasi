# LIBRARY
import streamlit as st
import pandas as pd

from style import load_css
from nested_loop import cek_duplikasi_nested_loop
from hash_set import cek_duplikasi_hash_set
from utils import (
    tentukan_case,
    format_memori,
    case_hash_set
)

# 1. KONFIGURASI HALAMAN
st.set_page_config(
    page_title="Perbandingan Algoritma",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_css()

# 2. JUDUL WEBSITE
st.markdown(
    """
    <div class="main_header">
        <h1>
            Perbandingan Algoritma Nested Loop dan Hash Set
        </h1>
        <div>
            untuk Deteksi Duplikasi Data Peserta Event
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# 3. NAVIGASI ATAS
if "menu" not in st.session_state:
    st.session_state.menu = "Dashboard"
with st.container(key="top_nav"):
    kolom_dashboard, kolom_input, kolom_hasil = st.columns(3)
    with kolom_dashboard:
        if st.button("Dashboard"):
            st.session_state.menu = "Dashboard"
            st.rerun()
    with kolom_input:
        if st.button("Input Peserta"):
            st.session_state.menu = "Input Peserta"
            st.rerun()
    with kolom_hasil:
        if st.button("Hasil Deteksi"):
            st.session_state.menu = "Hasil Deteksi"
            st.rerun()
menu = st.session_state.menu

# 4. DATA PESERTA AWAL
peserta_awal = [
    {"nama": "Dhea", "email": "dhea@gmail.com"},
    {"nama": "Andhini", "email": "andhini@gmail.com"},
    {"nama": "Winya", "email": "winya@gmail.com"},
    {"nama": "Andi", "email": "andi@gmail.com"},
    {"nama": "Budi", "email": "budi@gmail.com"},
    {"nama": "Citra", "email": "citra@gmail.com"},
    {"nama": "Deni", "email": "deni@gmail.com"},
    {"nama": "Eka", "email": "eka@gmail.com"},
    {"nama": "Joko", "email": "joko@gmail.com"},
    {"nama": "Kiki", "email": "kiki@gmail.com"},
    {"nama": "Lina", "email": "lina@gmail.com"},
    {"nama": "Maya", "email": "maya@gmail.com"},
]

# 5. SESSION STATE
state_awal = {
    "peserta_baru": [],
    "hasil_nested": None,
    "hasil_hash": None,
    "case_nested": None,
}
for key, value in state_awal.items():
    if key not in st.session_state:
        st.session_state[key] = value

def reset_hasil():
    st.session_state.hasil_nested = None
    st.session_state.hasil_hash = None
    st.session_state.case_nested = None

# 6. DASHBOARD
if menu == "Dashboard":
    st.header("Dashboard")
    st.write(
        "Selamat datang di Sistem Deteksi Pendaftaran "
        "Ganda Peserta Event."
    )
    kolom1, kolom2 = st.columns(2)
    kolom1.metric(
        "Jumlah Peserta Awal",
        len(peserta_awal)
    )
    kolom2.metric(
        "Jumlah Peserta Baru",
        len(st.session_state.peserta_baru)
    )
    st.subheader("Data Peserta Awal")
    st.dataframe(
        pd.DataFrame(peserta_awal),
        use_container_width=True,
        hide_index=True
    )

# 7. INPUT PESERTA
elif menu == "Input Peserta":
    st.header("Input Peserta Baru")
    st.write(
        "Masukkan data peserta yang ingin diperiksa "
        "apakah terdapat duplikasi email."
    )
    with st.form("form_peserta"):
        nama = st.text_input("Nama Peserta")
        email = st.text_input("Email Peserta")
        submit = st.form_submit_button("Tambah Peserta")
        if submit:
            if not nama.strip() or not email.strip():
                st.warning("Nama dan email harus diisi.")
            else:
                peserta_baru = {
                    "nama": nama.strip(),
                    "email": email.strip()
                }
                st.session_state.peserta_baru.append(
                    peserta_baru
                )
                reset_hasil()
                st.success(
                    f"Peserta {nama.strip()} berhasil ditambahkan."
                )
    st.divider()
    st.subheader("Daftar Peserta Baru")
    if st.session_state.peserta_baru:
        df_baru = pd.DataFrame(
            st.session_state.peserta_baru
        )
        st.dataframe(
            df_baru,
            use_container_width=True,
            hide_index=True
        )
        if st.button("Hapus Semua Peserta"):
            st.session_state.peserta_baru = []
            reset_hasil()
            st.rerun()
    else:
        st.info("Belum ada peserta baru yang dimasukkan.")

# 8. HASIL DETEKSI
elif menu == "Hasil Deteksi":
    st.header("Hasil Deteksi Duplikasi")
    st.write(
        "Jalankan algoritma Nested Loop dan Hash Set "
        "untuk melihat hasil deteksi serta proses perbandingannya."
    )
    st.divider()
    st.write(
        f"Peserta awal: {len(peserta_awal)} | "
        f"Peserta baru: {len(st.session_state.peserta_baru)}"
    )

    # TOMBOL MULAI DETEKSI
    if st.button(
        "▶ Mulai Deteksi",
        type="primary",
        use_container_width=True
    ):
        if not st.session_state.peserta_baru:
            st.warning(
                "Masukkan peserta baru terlebih dahulu."
            )
        else:
            with st.spinner("Sedang menjalankan algoritma..."):
                st.session_state.hasil_nested = (
                    cek_duplikasi_nested_loop(
                        peserta_awal,
                        st.session_state.peserta_baru
                    )
                )
                st.session_state.hasil_hash = (
                    cek_duplikasi_hash_set(
                        peserta_awal,
                        st.session_state.peserta_baru
                    )
                )
            st.success(
                "Deteksi Nested Loop dan Hash Set berhasil dijalankan!"
            )

    # AMBIL HASIL
    hasil_nested = st.session_state.hasil_nested
    hasil_hash = st.session_state.hasil_hash

    # TAMPILKAN HASIL JIKA SUDAH DIJALANKAN
    if hasil_nested is not None and hasil_hash is not None:
        # TENTUKAN CASE NESTED LOOP
        case_nested = None
        if hasil_nested["peserta_ditemukan"] is not None:
            case_nested = tentukan_case(
                hasil_nested["posisi_ditemukan"],
                len(peserta_awal),
                True
            )
        else:
            case_nested = tentukan_case(
                None,
                len(peserta_awal),
                False
            )
        st.divider()

        # HASIL PERBANDINGAN
        kolom_nested, kolom_hash = st.columns(2)
        # ----------------------------------------------------
        # HASIL NESTED LOOP
        # ----------------------------------------------------
        with kolom_nested:
            with st.container(border=True):
                st.subheader("Nested Loop")
                st.write(
                    f"**Data Duplikat:** "
                    f"{len(hasil_nested['duplikat'])}"
                )
                st.write(
                    f"**Kompleksitas Waktu:** "
                    f"{case_nested['kompleksitas']}"
                )
                st.write(
                    f"**Case:** {case_nested['case']}"
                )
                st.write(
                    f"**Jumlah Perbandingan:** "
                    f"{hasil_nested['jumlah_perbandingan']}"
                )
                st.write(
                    f"**Waktu Eksekusi:** "
                    f"{hasil_nested['waktu_eksekusi']:.8f} detik"
                )
                st.write(
                    f"**Penggunaan Memori:** "
                    f"{format_memori(hasil_nested['memori'])}"
                )
                st.write("Daftar Data Duplikat:")
                if hasil_nested["duplikat"]:
                    st.dataframe(
                        pd.DataFrame(hasil_nested["duplikat"]),
                        use_container_width=True,
                        hide_index=True
                    )
                else:
                    st.info("Tidak ditemukan data duplikat.")

        # ----------------------------------------------------
        # HASIL HASH SET
        # ----------------------------------------------------
        with kolom_hash:
            with st.container(border=True):
                st.subheader("Hash Set")
                case_hash = case_hash_set()
                st.write(
                    f"**Data Duplikat:** "
                    f"{len(hasil_hash['duplikat'])}"
                )
                st.write(
                    f"**Kompleksitas Waktu:** "
                    f"{case_hash['kompleksitas']}"
                )
                st.write(
                    f"**Case:** {case_hash['case']}"
                )
                st.write(
                    f"**Jumlah Pengecekan:** "
                    f"{hasil_hash['jumlah_pengecekan']}"
                )
                st.write(
                    f"**Waktu Eksekusi:** "
                    f"{hasil_hash['waktu_eksekusi']:.8f} detik"
                )
                st.write(
                    f"**Penggunaan Memori:** "
                    f"{format_memori(hasil_hash['memori'])}"
                )
                st.write("Daftar Data Duplikat:")
                if hasil_hash["duplikat"]:
                    st.dataframe(
                        pd.DataFrame(hasil_hash["duplikat"]),
                        use_container_width=True,
                        hide_index=True
                    )
                else:
                    st.info("Tidak ditemukan data duplikat.")

        # DETAIL PROSES INTERNAL ALGORITMA
        st.divider()
        st.subheader("Detail Proses Internal Algoritma")
        kolom_detail_nested, kolom_detail_hash = st.columns(2)

        # ----------------------------------------------------
        # PROSES NESTED LOOP
        # ----------------------------------------------------
        with kolom_detail_nested:
            with st.container(border=True):
                st.markdown("### 🔵 Proses Nested Loop")
                st.write(
                    "Algoritma membandingkan email peserta baru "
                    "dengan email yang sudah terdaftar satu per satu."
                )
                for langkah in hasil_nested["langkah"]:
                    with st.expander(
                        f"Langkah {langkah['nomor']} - {langkah['nama']}"
                    ):
                        st.write(
                            "Email peserta:",
                            langkah["email"]
                        )
                        for urutan, detail in enumerate(
                            langkah["detail"],
                            start=1
                        ):
                            st.write(
                                f"{urutan}. "
                                f"{detail['email_diperiksa']} "
                                f"vs {detail['email_pembanding']}"
                            )
                            if detail["hasil"] == "Sama":
                                st.success(
                                    f"Email sama! Duplikat ditemukan "
                                    f"pada posisi {detail['posisi']}."
                                )
                            else:
                                st.warning("Email tidak sama.")
                        if langkah["status"] == "Duplikat":
                            st.error(langkah["keterangan"])
                        else:
                            st.success(langkah["keterangan"])

        # ----------------------------------------------------
        # PROSES HASH SET
        # ----------------------------------------------------
        with kolom_detail_hash:
            with st.container(border=True):
                st.markdown("### 🟢 Proses Hash Set")
                st.write(
                    "Algoritma membentuk Hash Set dari email peserta "
                    "awal, kemudian memeriksa keanggotaan setiap "
                    "email peserta baru."
                )
                with st.expander("Tahap 1 - Membentuk Hash Set"):
                    st.write("Email yang dimasukkan ke Hash Set:")
                    for email in hasil_hash["isi_awal_hash_set"]:
                        st.code(email)
                for langkah in hasil_hash["langkah"]:
                    with st.expander(
                        f"Langkah {langkah['nomor']} - {langkah['nama']}"
                    ):
                        st.write(
                            "Email yang diperiksa:",
                            langkah["email"]
                        )
                        if langkah["ditemukan"]:
                            st.success("Email ditemukan di Hash Set!")
                            st.error("Status: Duplikat")
                        else:
                            st.warning(
                                "Email tidak ditemukan di Hash Set."
                            )
                            st.success(
                                "Email ditambahkan ke Hash Set."
                            )
                        st.write(langkah["keterangan"])
                with st.expander("Tahap Akhir - Isi Hash Set"):
                    st.write(
                        "Email yang tersimpan setelah seluruh "
                        "peserta baru diperiksa:"
                    )
                    for email in hasil_hash["isi_akhir_hash_set"]:
                        st.code(email)
        # KESIMPULAN PERBANDINGAN
        st.divider()
        st.subheader("Kesimpulan Perbandingan")
        if (
            len(hasil_nested["duplikat"])
            == len(hasil_hash["duplikat"])
        ):
            st.success(
                "Kedua algoritma menghasilkan jumlah data "
                "duplikat yang sama."
            )
        else:
            st.warning(
                "Hasil kedua algoritma berbeda. Periksa kembali "
                "implementasi dan data yang digunakan."
            )
        st.caption(
            "Catatan: jumlah perbandingan Nested Loop dan jumlah "
            "pengecekan Hash Set merupakan jenis operasi yang berbeda. "
            "Waktu eksekusi dapat berubah sesuai perangkat dan "
            "kondisi sistem."
        )
    else:
        st.info(
            "Klik tombol Mulai Deteksi untuk melihat hasil perbandingan."
        )