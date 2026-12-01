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
    </div>
    """,
    unsafe_allow_html=True
)

# ============================================================
# 3. NAVIGASI ATAS
# ============================================================
if "menu" not in st.session_state:
    st.session_state.menu = "Dashboard"

with st.container(key="top_nav"):
    kolom_dashboard, kolom_hasil = st.columns([1, 1])

    with kolom_dashboard:
        if st.button("Dashboard", use_container_width=True):
            st.session_state.menu = "Dashboard"
            st.rerun()

    with kolom_hasil:
        if st.button("Deteksi Duplikasi", use_container_width=True):
            st.session_state.menu = "Deteksi Duplikasi"
            st.rerun()

menu = st.session_state.menu

# ============================================================
# 4. DATA PESERTA AWAL
# ============================================================

peserta_awal = [
    {"nama": "Adelia", "email": "adelia@gmail.com"},
    {"nama": "Adit", "email": "adit@gmail.com"},
    {"nama": "Aditya", "email": "aditya@gmail.com"},
    {"nama": "Agung", "email": "agung@gmail.com"},
    {"nama": "Aisyah", "email": "aisyah@gmail.com"},
    {"nama": "Aldo", "email": "aldo@gmail.com"},
    {"nama": "Alif", "email": "alif@gmail.com"},
    {"nama": "Amelia", "email": "amelia@gmail.com"},
    {"nama": "Andhini", "email": "andhini@gmail.com"},
    {"nama": "Andi", "email": "andi@gmail.com"},
    {"nama": "Angga", "email": "angga@gmail.com"},
    {"nama": "Anisa", "email": "anisa@gmail.com"},
    {"nama": "Anwar", "email": "anwar@gmail.com"},
    {"nama": "Ardi", "email": "ardi@gmail.com"},
    {"nama": "Arif", "email": "arif@gmail.com"},
    {"nama": "Aulia", "email": "aulia@gmail.com"},
    {"nama": "Bagas", "email": "bagas@gmail.com"},
    {"nama": "Bella", "email": "bella@gmail.com"},
    {"nama": "Beni", "email": "beni@gmail.com"},
    {"nama": "Bima", "email": "bima@gmail.com"},
    {"nama": "Bintang", "email": "bintang@gmail.com"},
    {"nama": "Budi", "email": "budi@gmail.com"},
    {"nama": "Cahya", "email": "cahya@gmail.com"},
    {"nama": "Candra", "email": "candra@gmail.com"},
    {"nama": "Citra", "email": "citra@gmail.com"},
    {"nama": "Daffa", "email": "daffa@gmail.com"},
    {"nama": "Dani", "email": "dani@gmail.com"},
    {"nama": "Della", "email": "della@gmail.com"},
    {"nama": "Deni", "email": "deni@gmail.com"},
    {"nama": "Dewi", "email": "dewi@gmail.com"},
    {"nama": "Dhea", "email": "dhea@gmail.com"},
    {"nama": "Dimas", "email": "dimas@gmail.com"},
    {"nama": "Dinda", "email": "dinda@gmail.com"},
    {"nama": "Doni", "email": "doni@gmail.com"},
    {"nama": "Echa", "email": "echa@gmail.com"},
    {"nama": "eel", "email": "eel@gmail.com"},
    {"nama": "Eka", "email": "eka@gmail.com"},
    {"nama": "Eko", "email": "eko@gmail.com"},
    {"nama": "Elsa", "email": "elsa@gmail.com"},
    {"nama": "Emil", "email": "emil@gmail.com"},
    {"nama": "Epi", "email": "epi@gmail.com"},
    {"nama": "Fajar", "email": "fajar@gmail.com"},
    {"nama": "Fani", "email": "fani@gmail.com"},
    {"nama": "Farah", "email": "farah@gmail.com"},
    {"nama": "Farhan", "email": "farhan@gmail.com"},
    {"nama": "Febri", "email": "febri@gmail.com"},
    {"nama": "Fikri", "email": "fikri@gmail.com"},
    {"nama": "Fitri", "email": "fitri@gmail.com"},
    {"nama": "Galih", "email": "galih@gmail.com"},
    {"nama": "Gilang", "email": "gilang@gmail.com"},
    {"nama": "Gita", "email": "gita@gmail.com"},
    {"nama": "Hana", "email": "hana@gmail.com"},
    {"nama": "Hasan", "email": "hasan@gmail.com"},
    {"nama": "Hendra", "email": "hendra@gmail.com"},
    {"nama": "Heri", "email": "heri@gmail.com"},
    {"nama": "Ilham", "email": "ilham@gmail.com"},
    {"nama": "Indah", "email": "indah@gmail.com"},
    {"nama": "Intan", "email": "intan@gmail.com"},
    {"nama": "Irfan", "email": "irfan@gmail.com"},
    {"nama": "Ivan", "email": "ivan@gmail.com"},
    {"nama": "Joko", "email": "joko@gmail.com"},
    {"nama": "Juli", "email": "juli@gmail.com"},
    {"nama": "Karin", "email": "karin@gmail.com"},
    {"nama": "Karina", "email": "karina@gmail.com"},
    {"nama": "Kevin", "email": "kevin@gmail.com"},
    {"nama": "Kiki", "email": "kiki@gmail.com"},
    {"nama": "Laila", "email": "laila@gmail.com"},
    {"nama": "Lina", "email": "lina@gmail.com"},
    {"nama": "Made", "email": "made@gmail.com"},
    {"nama": "Maya", "email": "maya@gmail.com"},
    {"nama": "Miftah", "email": "miftah@gmail.com"},
    {"nama": "Mila", "email": "mila@gmail.com"},
    {"nama": "Nadia", "email": "nadia@gmail.com"},
    {"nama": "Nanda", "email": "nanda@gmail.com"},
    {"nama": "Naufal", "email": "naufal@gmail.com"},
    {"nama": "Nina", "email": "nina@gmail.com"},
    {"nama": "Oki", "email": "oki@gmail.com"},
    {"nama": "Olivia", "email": "olivia@gmail.com"},
    {"nama": "Putra", "email": "putra@gmail.com"},
    {"nama": "Putri", "email": "putri@gmail.com"},
    {"nama": "Rafi", "email": "rafi@gmail.com"},
    {"nama": "Rani", "email": "rani@gmail.com"},
    {"nama": "Rara", "email": "rara@gmail.com"},
    {"nama": "Reno", "email": "reno@gmail.com"},
    {"nama": "Rizky", "email": "rizky@gmail.com"},
    {"nama": "Salsa", "email": "salsa@gmail.com"},
    {"nama": "Sandi", "email": "sandi@gmail.com"},
    {"nama": "Sari", "email": "sari@gmail.com"},
    {"nama": "Taufik", "email": "taufik@gmail.com"},
    {"nama": "Tiara", "email": "tiara@gmail.com"},
    {"nama": "Umar", "email": "umar@gmail.com"},
    {"nama": "Vina", "email": "vina@gmail.com"},
    {"nama": "Wahyu", "email": "wahyu@gmail.com"},
    {"nama": "Winya", "email": "winya@gmail.com"},
    {"nama": "Wulan", "email": "wulan@gmail.com"},
    {"nama": "Yogi", "email": "yogi@gmail.com"},
    {"nama": "Yudha", "email": "yudha@gmail.com"},
    {"nama": "Yuni", "email": "yuni@gmail.com"},
    {"nama": "Zahra", "email": "zahra@gmail.com"},
    {"nama": "Zaki", "email": "zaki@gmail.com"},
]

# ============================================================
# 5. SESSION STATE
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
    """Menghapus hasil deteksi lama ketika data peserta berubah."""
    st.session_state.hasil_nested = None
    st.session_state.hasil_hash = None
    st.session_state.case_nested = None


# ============================================================
# 6. DASHBOARD
# ============================================================
if menu == "Dashboard":

    st.markdown(
        f"""
        <div class="welcome-card">
            <div class="welcome-title">
                Selamat datang di Sistem Deteksi Pendaftaran
                Ganda Peserta Event.
            </div>
            <div class="welcome-stats">
                <div class="stat-card">
                    <div class="stat-title">
                        Jumlah Peserta Awal
                    </div>
                    <div class="stat-value">
                        {len(peserta_awal)}
                    </div>
                </div>
                <div class="stat-card">
                    <div class="stat-title">
                        Jumlah Peserta Baru
                    </div>
                    <div class="stat-value">
                        {len(st.session_state.peserta_baru)}
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # --------------------------------------------------------
    # DAFTAR PESERTA AWAL
    # --------------------------------------------------------
    with st.container(key="participant_card"):
        st.markdown(
            """
            <div class="participant-title">
                Daftar Peserta
            </div>
            """,
            unsafe_allow_html=True
        )

        df_peserta = pd.DataFrame(
            [
                {
                    "No": i + 1,
                    "Nama": peserta["nama"],
                    "Email": peserta["email"]
                }
                for i, peserta in enumerate(peserta_awal)
            ]
        )

        st.dataframe(
            df_peserta,
            use_container_width=True,
            hide_index=True,
            column_config={
                "No": st.column_config.NumberColumn(
                    "No",
                    width="small"
                ),
                "Nama": st.column_config.TextColumn(
                    "Nama Peserta",
                    width="medium"
                ),
                "Email": st.column_config.TextColumn(
                    "Email",
                    width="large"
                )
            }
        )

    # --------------------------------------------------------
    # DAFTAR PESERTA BARU
    # --------------------------------------------------------
    with st.container(key="new_participant_card"):
        st.markdown(
            """
            <div class="participant-title">
                Daftar Peserta Baru
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.session_state.peserta_baru:
            df_peserta_baru = pd.DataFrame(
                [
                    {
                        "No": i + 1,
                        "Nama": peserta["nama"],
                        "Email": peserta["email"]
                    }
                    for i, peserta in enumerate(
                        st.session_state.peserta_baru
                    )
                ]
            )

            st.dataframe(
                df_peserta_baru,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "No": st.column_config.NumberColumn(
                        "No",
                        width="small"
                    ),
                    "Nama": st.column_config.TextColumn(
                        "Nama Peserta",
                        width="medium"
                    ),
                    "Email": st.column_config.TextColumn(
                        "Email",
                        width="large"
                    )
                }
            )
        else:
            st.info("Belum ada peserta baru yang dimasukkan.")

        # ----------------------------------------------------
        # FORM TAMBAH PESERTA
        # ----------------------------------------------------
        st.markdown(
            """
            <div class="input-card">
                <div class="input-title">
                    Tambah Peserta Baru
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        with st.form("form_peserta_dashboard", clear_on_submit=True):
            nama = st.text_input(
                "Nama Peserta",
                placeholder="Masukkan nama peserta"
            )

            email = st.text_input(
                "Email Peserta",
                placeholder="Masukkan email peserta"
            )

            submit = st.form_submit_button(
                "➕ Tambah Peserta",
                use_container_width=True
            )

            if submit:
                if not nama or not email:
                    st.warning("Nama dan email harus diisi.")

                elif not email.lower().endswith("@gmail.com"):
                    st.error("Email harus menggunakan @gmail.com.")

                else:
                    peserta_baru = {
                        "nama": nama,
                        "email": email
                    }

                    st.session_state.peserta_baru.append(peserta_baru)

                    reset_hasil()

                    st.success(
                        f"Peserta {nama} berhasil ditambahkan."
                    )

                    st.rerun()

# ============================================================
# 7. HALAMAN HASIL DETEKSI
# ============================================================
elif menu == "Deteksi Duplikasi":

    with st.container(key="hasil_header_card"):
        st.markdown(
            """
            <div class="hasil-header">
                <div class="hasil-title">
                    Hasil Deteksi Duplikasi
                </div>
                <div class="hasil-subtitle">
                    Perbandingan algoritma Nested Loop dan Hash Set
                    dalam mendeteksi duplikasi data peserta.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    with st.container(key="detection_control_card"):

        st.markdown(
            f"""
            <div class="detection-info">
                <div class="detection-count">
                    Peserta Awal: <b>{len(peserta_awal)}</b>
                    &nbsp;&nbsp;|&nbsp;&nbsp;
                    Peserta Baru: <b>{len(st.session_state.peserta_baru)}</b>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ----------------------------------------------------
        # TOMBOL MULAI DETEKSI
        # ----------------------------------------------------
        if st.button(
            "▶ Deteksi Duplikasi",
            type="primary",
            use_container_width=True
        ):
            if not st.session_state.peserta_baru:
                st.warning("Masukkan peserta baru terlebih dahulu.")
            else:
                try:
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

                except Exception as error:
                    st.session_state.hasil_nested = None
                    st.session_state.hasil_hash = None
                    st.error(f"Terjadi kesalahan saat deteksi: {error}")

        # ----------------------------------------------------
        # AMBIL HASIL DETEKSI
        # ----------------------------------------------------
        hasil_nested = st.session_state.hasil_nested
        hasil_hash = st.session_state.hasil_hash

        # ====================================================
        # TAMPILKAN HASIL HANYA JIKA DETEKSI SUDAH DIJALANKAN
        # ====================================================
        if hasil_nested is not None and hasil_hash is not None:

            # ------------------------------------------------
            # TENTUKAN CASE NESTED LOOP
            # ------------------------------------------------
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

            # Case Hash Set yang ditampilkan merepresentasikan
            # rata-rata kompleksitas satu operasi pencarian.
            case_hash = case_hash_set()

            # =================================================
            # HASIL PERBANDINGAN
            # =================================================
            kolom_nested, kolom_hash = st.columns(2)

            # -------------------------------------------------
            # HASIL NESTED LOOP
            # -------------------------------------------------
            with kolom_nested:
                with st.container(key="nested_result_card"):

                    st.markdown(
                        """
                        <div class="result-card-header nested-result-header">
                            🔄 &nbsp; Nested Loop
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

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
                        with st.expander(
                            f"🔽 Tampilkan Detail Data Duplikat "
                            f"({len(hasil_nested['duplikat'])} data)"
                        ):
                            data_duplikat = [
                                data
                                for data in hasil_nested["hasil_per_data"]
                                if data["status"] == "Duplikat"
                            ]

                            # Bentuk tabel detail
                            df_detail_duplikat = pd.DataFrame(
                                [
                                    {
                                        "No": i + 1,
                                        "Nama": data["nama"],
                                        "Email": data["email"],
                                        "Kompleksitas Waktu": data["kompleksitas"],
                                        "Case": data["case"],
                                        "Jumlah Perbandingan": data[
                                            "jumlah_perbandingan"
                                        ]
                                    }
                                    for i, data in enumerate(data_duplikat)
                                ]
                            )

                            st.dataframe(
                                df_detail_duplikat,
                                use_container_width=True,
                                hide_index=True,
                                column_config={
                                    "No": st.column_config.NumberColumn(
                                        "No",
                                        width="small"
                                    ),
                                    "Nama": st.column_config.TextColumn(
                                        "Nama",
                                        width="medium"
                                    ),
                                    "Email": st.column_config.TextColumn(
                                        "Email",
                                        width="large"
                                    ),
                                    "Kompleksitas Waktu": st.column_config.TextColumn(
                                        "Kompleksitas Waktu",
                                        width="medium"
                                    ),
                                    "Case": st.column_config.TextColumn(
                                        "Case",
                                        width="medium"
                                    ),
                                    "Jumlah Perbandingan": st.column_config.NumberColumn(
                                        "Jumlah Perbandingan",
                                        width="medium"
                                    )
                                }
                            )
                    else:
                        st.info("Tidak ditemukan data duplikat.")

                    # ============================================================
                    # DETAIL PERHITUNGAN NESTED LOOP
                    # ============================================================
                    with st.expander("🔽 Detail Perhitungan Nested Loop"):
                        st.markdown(
                            """
                            <div class="detail-section-title">
                                Perhitungan Internal Nested Loop
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                        # --------------------------------------------------------
                        # PERHITUNGAN SETIAP DATA
                        # --------------------------------------------------------
                        for data in hasil_nested["hasil_per_data"]:
                            st.markdown(
                                f"""
                                <div class="calculation-card">
                                    <h4>Data {data["nomor"]}</h4>
                                    <p>
                                        <b>Nama</b> : {data["nama"]}
                                    </p>
                                    <p>
                                        <b>Email</b> : {data["email"]}
                                    </p>
                                    <p>
                                        <b>Jumlah data diperiksa</b> :
                                        {data["jumlah_data_diperiksa"]}
                                    </p>
                                    <p>
                                        <b>Posisi ditemukan</b> :
                                        {
                                            data["posisi_ditemukan"]
                                            if data["posisi_ditemukan"] is not None
                                            else "Tidak ditemukan"
                                        }
                                    </p>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )

                            # ----------------------------------------------------
                            # PERHITUNGAN
                            # ----------------------------------------------------
                            jumlah = data["jumlah_perbandingan"]
                            if jumlah <= 10:
                                bentuk_perhitungan = " + ".join(
                                    ["1"] * jumlah
                                )
                            else:
                                bentuk_perhitungan = (
                                    "1 + 1 + 1 + ... + 1"
                                )
                            st.markdown(
                                f"""
                                <div class="calculation-detail">
                                    <b>Perhitungan:</b>
                                    <div class="calculation-formula">
                                        {bentuk_perhitungan}
                                        <br>
                                        = {jumlah} perbandingan
                                    </div>
                                    <p>
                                        <b>Case:</b><br>
                                        {data["case"]}
                                    </p>
                                    <p>
                                        <b>Kompleksitas:</b><br>
                                        {data["kompleksitas"]}
                                    </p>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )

                            # ----------------------------------------------------
                            # ALASAN
                            # ----------------------------------------------------
                            posisi = data["posisi_ditemukan"]
                            if posisi is not None:
                                if posisi == 1:
                                    alasan = (
                                        "Email langsung ditemukan pada posisi pertama."
                                    )
                                elif data["case"] == "Average Case":
                                    alasan = (
                                        f"Email ditemukan pada posisi ke-{posisi}, "
                                        f"sehingga algoritma berhenti setelah "
                                        f"melakukan {jumlah} perbandingan."
                                    )
                                else:
                                    alasan = (
                                        f"Email ditemukan pada posisi ke-{posisi}, "
                                        f"sehingga algoritma berhenti setelah "
                                        f"melakukan {jumlah} perbandingan."
                                    )
                            else:
                                alasan = (
                                    "Email tidak ditemukan pada seluruh data, "
                                    f"sehingga algoritma melakukan "
                                    f"{jumlah} perbandingan."
                                )
                            st.markdown(
                                f"""
                                <div class="calculation-reason">
                                    <b>Alasan:</b>
                                    <p>
                                        {alasan}
                                    </p>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )
                            st.divider()
                        # --------------------------------------------------------
                        # TOTAL PERBANDINGAN
                        # --------------------------------------------------------
                        st.markdown(
                            """
                            <div class="total-calculation-title">
                                Total Perbandingan Keseluruhan
                            </div>
                            """,
                            unsafe_allow_html=True
                        )
                        semua_perbandingan = [
                            data["jumlah_perbandingan"]
                            for data in hasil_nested["hasil_per_data"]
                        ]
                        total_perbandingan = sum(semua_perbandingan)
                        if semua_perbandingan:
                            nama_perhitungan = [
                                f'{data["nama"]} = {data["jumlah_perbandingan"]}'
                                for data in hasil_nested["hasil_per_data"]
                            ]
                            st.code(
                                "\n".join(nama_perhitungan)
                                + "\n----------------"
                                + f"\nTotal = {total_perbandingan} perbandingan"
                            )

            # -------------------------------------------------
            # HASIL HASH SET
            # -------------------------------------------------
            with kolom_hash:
                with st.container(key="hash_result_card"):

                    st.markdown(
                        """
                        <div class="result-card-header hash-result-header">
                            ⬡ &nbsp; Hash Set
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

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
    
                        with st.expander(
                            f"🔽 Tampilkan Detail Data Duplikat "
                            f"({len(hasil_hash['duplikat'])} data)"
                        ):
                            data_duplikat_hash = [
                                data
                                for data in hasil_hash["hasil_per_data"]
                                if data["status"] == "Duplikat"
                            ]

                            df_detail_duplikat_hash = pd.DataFrame(
                                [
                                    {
                                        "No": i + 1,
                                        "Nama": data["nama"],
                                        "Email": data["email"],
                                        "Kompleksitas Waktu": data["kompleksitas"],
                                        "Case": data["case"],
                                        "Jumlah Pengecekan": data[
                                            "jumlah_pengecekan"
                                        ]
                                    }
                                    for i, data in enumerate(data_duplikat_hash)
                                ]
                            )

                            st.dataframe(
                                df_detail_duplikat_hash,
                                use_container_width=True,
                                hide_index=True,
                                column_config={
                                    "No": st.column_config.NumberColumn(
                                        "No",
                                        width="small"
                                    ),
                                    "Nama": st.column_config.TextColumn(
                                        "Nama",
                                        width="medium"
                                    ),
                                    "Email": st.column_config.TextColumn(
                                        "Email",
                                        width="large"
                                    ),
                                    "Kompleksitas Waktu": st.column_config.TextColumn(
                                        "Kompleksitas Waktu",
                                        width="medium"
                                    ),
                                    "Case": st.column_config.TextColumn(
                                        "Case",
                                        width="medium"
                                    ),
                                    "Jumlah Pengecekan": st.column_config.NumberColumn(
                                        "Jumlah Pengecekan",
                                        width="medium"
                                    )
                                }
                            )
                    else:
                        st.info("Tidak ditemukan data duplikat.")
            # =================================================
            # DETAIL PROSES INTERNAL ALGORITMA
            # =================================================
            st.divider()

            st.markdown(
                """
                <div class="detail-section-title">
                    Detail Proses Internal Algoritma
                </div>
                """,
                unsafe_allow_html=True
            )

            kolom_detail_nested, kolom_detail_hash = st.columns(2)


            # -------------------------------------------------
            # PROSES NESTED LOOP
            # -------------------------------------------------
            with kolom_detail_nested:
                with st.container(key="detail_nested_card"):

                    st.markdown(
                        """
                        <div class="detail-card-header nested-detail-header">
                            🔵 &nbsp; Proses Nested Loop
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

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
                                    st.warning(
                                        "Email tidak sama."
                                    )

                            if langkah["status"] == "Duplikat":
                                st.error(
                                    langkah["keterangan"]
                                )
                            else:
                                st.success(
                                    langkah["keterangan"]
                                )


            # -------------------------------------------------
            # PROSES HASH SET
            # -------------------------------------------------
            with kolom_detail_hash:
                with st.container(key="detail_hash_card"):

                    st.markdown(
                        """
                        <div class="detail-card-header hash-detail-header">
                            🟢 &nbsp; Proses Hash Set
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    st.write(
                        "Algoritma membentuk Hash Set dari email peserta "
                        "awal, kemudian memeriksa keanggotaan setiap "
                        "email peserta baru."
                    )

                    with st.expander(
                        "Tahap 1 - Membentuk Hash Set"
                    ):

                        st.write(
                            "Email yang dimasukkan ke Hash Set:"
                        )

                        for email_terdaftar in hasil_hash[
                            "isi_awal_hash_set"
                        ]:
                            st.code(email_terdaftar)

                    for langkah in hasil_hash["langkah"]:
                        with st.expander(
                            f"Langkah {langkah['nomor']} - {langkah['nama']}"
                        ):

                            st.write(
                                "Email yang diperiksa:",
                                langkah["email"]
                            )

                            if langkah["ditemukan"]:
                                st.success(
                                    "Email ditemukan di Hash Set!"
                                )

                                st.error(
                                    "Status: Duplikat"
                                )

                            else:
                                st.warning(
                                    "Email tidak ditemukan di Hash Set."
                                )

                                st.success(
                                    "Email ditambahkan ke Hash Set."
                                )

                            st.write(
                                langkah["keterangan"]
                            )

                    with st.expander(
                        "Tahap Akhir - Isi Hash Set"
                    ):

                        st.write(
                            "Email yang tersimpan setelah seluruh "
                            "peserta baru diperiksa:"
                        )

                        for email_terdaftar in hasil_hash[
                            "isi_akhir_hash_set"
                        ]:
                            st.code(email_terdaftar)
            # =================================================
            # KESIMPULAN PERBANDINGAN
            # =================================================
           # =================================================
            # KESIMPULAN PERBANDINGAN
            # =================================================
            st.divider()

            st.subheader("Kesimpulan Perbandingan")

            # Ambil data hasil
            jumlah_nested = hasil_nested["jumlah_perbandingan"]
            jumlah_hash = hasil_hash["jumlah_pengecekan"]

            waktu_nested = hasil_nested["waktu_eksekusi"]
            waktu_hash = hasil_hash["waktu_eksekusi"]

            # -------------------------------------------------
            # PERBANDINGAN JUMLAH OPERASI
            # -------------------------------------------------
            if jumlah_nested > jumlah_hash:
                operasi_lebih_efisien = "Hash Set"
            elif jumlah_hash > jumlah_nested:
                operasi_lebih_efisien = "Nested Loop"
            else:
                operasi_lebih_efisien = "Keduanya sama"

            # -------------------------------------------------
            # PERBANDINGAN WAKTU EKSEKUSI
            # -------------------------------------------------
            if waktu_nested > waktu_hash:
                waktu_lebih_cepat = "Hash Set"
            elif waktu_hash > waktu_nested:
                waktu_lebih_cepat = "Nested Loop"
            else:
                waktu_lebih_cepat = "Keduanya sama"

            # -------------------------------------------------
            # HASIL KESIMPULAN
            # -------------------------------------------------
            if (
                operasi_lebih_efisien == "Hash Set"
                and waktu_lebih_cepat == "Hash Set"
            ):
                st.success(
                    f"""
                    **Hash Set lebih efisien berdasarkan hasil pengujian.**

                    Nested Loop membutuhkan **{jumlah_nested} perbandingan**,
                    sedangkan Hash Set hanya membutuhkan **{jumlah_hash} pengecekan**.

                    Dari sisi waktu eksekusi, Nested Loop membutuhkan
                    **{waktu_nested:.8f} detik**, sedangkan Hash Set membutuhkan
                    **{waktu_hash:.8f} detik**.

                    Dengan demikian, pada data yang diuji, **Hash Set lebih efisien**
                    karena menggunakan lebih sedikit operasi dan memiliki waktu
                    eksekusi yang lebih cepat.
                    """
                )
            elif (
                operasi_lebih_efisien == "Nested Loop"
                and waktu_lebih_cepat == "Nested Loop"
            ):

                if hasil_nested["waktu_eksekusi"] < hasil_hash["waktu_eksekusi"]:
                    operasi_lebih_efisien = "Nested Loop"
                elif hasil_hash["waktu_eksekusi"] < hasil_nested["waktu_eksekusi"]:
                    operasi_lebih_efisien = "Hash Set"
                else:
                    operasi_lebih_efisien = "Waktu Keduanya Sama"
                st.success(
                    f"""
                    **Nested Loop lebih efisien berdasarkan hasil pengujian.**

                    Nested Loop membutuhkan **{jumlah_nested} perbandingan**,
                    sedangkan Hash Set membutuhkan **{jumlah_hash} pengecekan**.

                    Dari sisi waktu eksekusi, Nested Loop membutuhkan
                    **{waktu_nested:.8f} detik**, sedangkan Hash Set membutuhkan
                    **{waktu_hash:.8f} detik**.

                    Dengan demikian, pada data yang diuji, **Nested Loop lebih efisien**
                    berdasarkan jumlah operasi dan waktu eksekusi.
                    """
                )

            else:
                st.info(
                    f"""
                    **Hasil perbandingan menunjukkan hasil yang berbeda.**

                    Nested Loop membutuhkan **{jumlah_nested} perbandingan**
                    dengan waktu eksekusi **{waktu_nested:.8f} detik**.

                    Hash Set membutuhkan **{jumlah_hash} pengecekan**
                    dengan waktu eksekusi **{waktu_hash:.8f} detik**.

                    Berdasarkan jumlah operasi, **{operasi_lebih_efisien} lebih efisien**,
                    sedangkan berdasarkan waktu eksekusi, **{waktu_lebih_cepat} lebih cepat**.
                    """
                )

            # -------------------------------------------------
            # KOMPLEKSITAS
            # -------------------------------------------------
            st.caption(
                f"Hasil waktu eksekusi aktual dapat berbeda "
                f"tergantung jumlah data dan kondisi perangkat."
            )

        else:
            st.info(
                "Klik tombol Mulai Deteksi untuk melihat hasil perbandingan."
            )