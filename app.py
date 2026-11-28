# ============================================================
# LIBRARY
# ============================================================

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
# ============================================================
# 1. KONFIGURASI HALAMAN
# ============================================================

st.set_page_config(
    page_title="Perbandingan Algoritma",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)
load_css()


# ============================================================
# 2. JUDUL WEBSITE
# ============================================================
st.markdown(
    """
        <div class="main_header">
            <h1>
                Perbandingan Algoritma Nested Loop dan Hash Set
            </h1>
                <div>
                    untuk Deteksi Duplikasi Data Peserta Event
                </div>
        </div>""",
        unsafe_allow_html=True
)
# ============================================================
# NAVIGASI ATAS
# ============================================================

if "menu" not in st.session_state:
    st.session_state.menu = "Dashboard"

with st.container(key="top_nav"):

    kolom_dashboard, kolom_hasil = st.columns(
        [1, 1]
    )

    with kolom_dashboard:
        if st.button("Dashboard"):
            st.session_state.menu = "Dashboard"
            st.rerun()

    with kolom_hasil:
        if st.button("Hasil Deteksi"):
            st.session_state.menu = "Hasil Deteksi"
            st.rerun()

menu = st.session_state.menu

# ============================================================
# 2. DATA PESERTA AWAL
# ============================================================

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
# ============================================================
# 3. SESSION STATE
# ============================================================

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

# ============================================================
# 5. DASHBOARD
# ============================================================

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

# ============================================================
# 6. INPUT PESERTA
# ============================================================

elif menu == "Input Peserta":

    st.header("Input Peserta Baru")

    st.write(
        "Masukkan data peserta yang ingin diperiksa "
        "apakah terdapat duplikasi email."
    )

    with st.form("form_peserta"):

        nama = st.text_input("Nama Peserta")

        email = st.text_input("Email Peserta")

        submit = st.form_submit_button(
            "Tambah Peserta"
        )

        if submit:

            if not nama or not email:

                st.warning(
                    "Nama dan email harus diisi."
                )

            else:

                peserta_baru = {
                    "nama": nama,
                    "email": email
                }

                st.session_state.peserta_baru.append(
                    peserta_baru
                )

                reset_hasil()

                st.success(
                    f"Peserta {nama} berhasil ditambahkan."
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

        st.info(
            "Belum ada peserta baru yang dimasukkan."
        )

# ============================================================
# 7. HASIL DETEKSI
# ============================================================

elif menu == "Hasil Deteksi":

    st.header("Hasil Deteksi Duplikasi")

    st.write(
        "Jalankan algoritma Nested Loop untuk melihat "
        "hasil deteksi duplikasi dan proses perbandingannya."
    )

    st.divider()

    st.write(
        f"Peserta awal: {len(peserta_awal)} | "
        f"Peserta baru: "
        f"{len(st.session_state.peserta_baru)}"
    )

    # ========================================================
    # TOMBOL MULAI DETEKSI
    # ========================================================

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

            with st.spinner(
                "Sedang menjalankan Nested Loop..."
            ):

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

    # ========================================================
    # AMBIL HASIL
    # ========================================================

    hasil_nested = st.session_state.hasil_nested

    # ========================================================
    # TENTUKAN CASE NESTED LOOP
    # ========================================================

    case_nested = None

    if hasil_nested is not None:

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

    # ========================================================
    # TAMPILKAN HASIL
    # ========================================================

    if hasil_nested is not None:

        st.divider()

    # ========================================================
    # BUAT 2 KOLOM PERBANDINGAN
    # ========================================================

    kolom_nested, kolom_hash = st.columns(2)

    # ========================================================
    # HASIL NESTED LOOP
    # ========================================================

    with kolom_nested:
        with st.container(border=True):

            st.subheader("Nested Loop")

            st.write(
                f"**Data Duplikat** : "
                f"{len(hasil_nested['duplikat'])}"
            )

            st.write(
                f"**Kompleksitas Waktu** : "
                f"{case_nested['kompleksitas']}"
            )

            st.write(
                f"**Case** : "
                f"{case_nested['case']}"
            )

            st.write(
                f"**Jumlah Pengecekan** : "
                f"{hasil_nested['jumlah_perbandingan']}"
            )

            st.write(
                f"**Waktu Eksekusi** : "
                f"{hasil_nested['waktu_eksekusi']:.8f} detik"
            )

            st.write(
                f"**Penggunaan Memori** : "
                f"{format_memori(hasil_nested['memori'])}"
            )

            st.write("Daftar Data Duplikat:")

            if hasil_nested["duplikat"]:

                st.dataframe(
                    pd.DataFrame(
                        hasil_nested["duplikat"]
                    ),
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info(
                    "Tidak ditemukan data duplikat."
                )

    # ========================================================
    # HASIL HASH SET
    # ========================================================

    hasil_hash = st.session_state.hasil_hash

    if hasil_hash is not None:

        with kolom_hash:
            with st.container(border=True):

                st.subheader("Hash Set")

                case_hash = case_hash_set()

                st.write(
                    f"**Data Duplikat** : "
                    f"{len(hasil_hash['duplikat'])}"
                )

                st.write(
                    f"**Kompleksitas Waktu** : "
                    f"{case_hash['kompleksitas']}"
                )

                st.write(
                    f"**Case** : "
                    f"{case_hash['case']}"
                )

                st.write(
                    f"**Jumlah Pengecekan** : "
                    f"{hasil_hash['jumlah_pengecekan']}"
                )

                st.write(
                    f"**Waktu Eksekusi** : "
                    f"{hasil_hash['waktu_eksekusi']:.8f} detik"
                )

                st.write(
                    f"**Penggunaan Memori** : "
                    f"{format_memori(hasil_hash['memori'])}"
                )

                st.write("Daftar Data Duplikat:")

                if hasil_hash["duplikat"]:

                    st.dataframe(
                        pd.DataFrame(
                            hasil_hash["duplikat"]
                        ),
                        use_container_width=True,
                        hide_index=True
                    )

                else:

                    st.info(
                        "Tidak ditemukan data duplikat."
                    )