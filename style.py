import streamlit as st

def load_css():

    st.markdown(
        """
        <style>

     /* ==================================================
           BACKGROUND UTAMA
        ================================================== */

            .stApp {
                background-color: #f4f7fb;
            }

       /* ==================================================
        MAIN HEADER / NAVBAR
        ================================================== */

        .main_header {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            right: 0 !important;
            width: 100% !important;

            background: linear-gradient(
                135deg,
                #6c4ed9,
                #4f7cff
            ) !important;

            padding: 10px 20px !important;
            text-align: center;
            box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.18);
            z-index: 999999 !important;
            border-radius: 0 !important;
            box-sizing: border-box;
        }

        .st-key-top_nav {
            position: fixed !important;
            top: 20px !important;
            right: 20px !important;
            width: 300px !important;
            z-index: 1000000 !important;
            background: transparent !important;
        }

        .st-key-top_nav [data-testid="stHorizontalBlock"] {
            gap: 5px !important;
        }

        .st-key-top_nav [data-testid="stColumn"] {
            padding: 0 !important;
        }

        .st-key-top_nav .stButton > button {
            background-color: rgba(255, 255, 255, 0.15) !important;
            color: white !important;
            border: 1px solid rgba(255, 255, 255, 0.30) !important;
            border-radius: 8px !important;
            font-size: 15px !important;
            font-weight: 600 !important;
            height: 42px !important;
            padding: 6px 18px !important;

            min-width: 120px !important;
            white-space: nowrap !important;
        }

        .st-key-top_nav .stButton > button:hover {
            background-color: rgba(255, 255, 255, 0.28) !important;

            color: white !important;
        }

        .main_header h1 {
            color: white !important;
            margin: 0 !important;
            font-size: 20px !important;
            font-weight: 700 !important;
        }

        .main_header div {
            color: white !important;
            font-size: 12px;
            margin-top: 3px;
        }

        [data-testid="stAppViewContainer"] .main .block-container {
            padding-top: 120px !important;
        }
    
       
       /* ==================================================
        WELCOME CARD DASHBOARD
        ================================================== */

        .welcome-card {
            width: 80%;
            margin: 25px auto 30px auto;
            padding: 40px;
            background: linear-gradient(
                135deg,
                #6c4ed9,
                #4f7cff
            );
            border-radius: 22px;
            box-shadow:
                0px 8px 20px rgba(0, 0, 0, 0.15);
            text-align: center;
            box-sizing: border-box;
        }

        /* JUDUL */
        .welcome-title {
            color: white;
            font-size: 28px;
            font-weight: 700;
            line-height: 1.4;
            margin-bottom: 30px;
        }

        /* BAGIAN CARD STATISTIK */
        .welcome-stats {
            display: flex;
            gap: 20px;
            justify-content: center;
        }

        /* CARD KECIL DI DALAM CARD UTAMA */
        .stat-card {
            background-color: rgba(255, 255, 255, 0.95);
            width: 260px;
            padding: 20px;
            border-radius: 16px;
            box-shadow:
                0px 5px 15px rgba(0, 0, 0, 0.12);
            box-sizing: border-box;
        }

        /* JUDUL CARD KECIL */
        .stat-title {
            color: #555;
            font-size: 15px;
            font-weight: 600;
            margin-bottom: 8px;
        }

        /* ANGKA */
        .stat-value {
            color: #5b3cc4;
            font-size: 30px;
            font-weight: 700;
        }

        /* ==================================================
        HEADER HASIL DETEKSI
        ================================================== */

        .st-key-hasil_header_card {
            width: 80%;
            margin: 25px auto 30px auto;
        }

        .hasil-header {
            background: linear-gradient(
                135deg,
                #6c4ed9,
                #4f7cff
            );
            padding: 35px 40px;
            border-radius: 22px;
            box-shadow:
                0px 8px 20px rgba(0, 0, 0, 0.15);
            text-align: center;
        }

        .hasil-title {
            color: white;
            font-size: 28px;
            font-weight: 700;
            margin-bottom: 10px;
        }

        .hasil-subtitle {
            color: white;
            font-size: 15px;
            line-height: 1.5;
        }

        /* ==================================================
        CARD DAFTAR PESERTA
        ================================================== */

        .st-key-participant_card {
            width: 80%;
            margin: 0 auto 30px auto;
            padding: 30px 40px;

            background: linear-gradient(
                135deg,
                #6c4ed9,
                #4f7cff
            );

            border-radius: 22px;
            box-shadow:
                0px 8px 20px rgba(0, 0, 0, 0.15);
            box-sizing: border-box;
        }


        /* JUDUL DAFTAR PESERTA */
        .st-key-participant_card .participant-title {
            color: white;
            font-size: 22px;
            font-weight: 700;
            margin-bottom: 20px;
            text-align: center;
        }


        /* TABEL */
        .st-key-participant_card [data-testid="stDataFrame"] {
            background-color: white;
            border-radius: 14px;
            overflow: hidden;
        }

        /* ==================================================
        CARD DAFTAR PESERTA BARU
        ================================================== */
        .input-card {
            text-align: center;
        }

        .input-title {
            color: white !important;
            text-align: center;
            font-size: 22px;
            font-weight: 700;
            margin-bottom: 20px;
        }

        .st-key-new_participant_card {
            width: 80%;
            margin: 0 auto 30px auto;
            padding: 30px 40px;

            background: linear-gradient(
                135deg,
                #6c4ed9,
                #4f7cff
            );
            border-radius: 22px;
            box-shadow:
                0px 8px 20px rgba(0, 0, 0, 0.15);
            box-sizing: border-box;
        }

        /* JUDUL */
        .st-key-new_participant_card .participant-title {
            color: white;
            font-size: 22px;
            font-weight: 700;
            margin-bottom: 20px;
            text-align: center;
        }

        /* TABEL */
        .st-key-new_participant_card [data-testid="stDataFrame"] {
            background-color: white;
            border-radius: 14px;
            overflow: hidden;
        }

        /* CARD INPUT PESERTA */
        .st-key-new_participant_card [data-testid="stForm"] {
            background-color: white;
            padding: 25px;
            margin-top: 25px;
            border-radius: 16px;
            box-shadow:
                0px 5px 15px rgba(0, 0, 0, 0.12);
        }

        /* JUDUL INPUT */
        .st-key-new_participant_card [data-testid="stForm"] label {
            font-weight: 600;
        }

/* ==================================================
 HEADER CARD ALGORITMA
================================================== */

        .algorithm-header {
            padding: 12px 16px;
            border-radius: 10px;
            margin-bottom: 15px;
            font-weight: 700;
            font-size: 18px;
        }

        .nested-header {
            background-color: #eee8ff;
            color: #5b3cc4;
            border-left: 5px solid #6c4ed9;
        }

        .hash-header {
            background-color: #e5f0ff;
            color: #2563eb;
            border-left: 5px solid #3b82f6;
        }

        /* ==================================================
           BOX INFORMASI
        ================================================== */

        .info-box {
            background-color: #f8f9fc;
            border: 1px solid #e5e7eb;
            border-radius: 10px;
            padding: 12px 15px;
            margin-bottom: 8px;
        }


        /* ==================================================
           BOX CASE
        ================================================== */

        .case-box {
            background-color: #f3efff;
            border: 1px solid #ddd2ff;
            border-radius: 10px;
            padding: 12px 15px;
            margin-top: 10px;
        }

        /* ==================================================
        CARD KONTROL DETEKSI
        ================================================== */

        .st-key-detection_control_card {
            width: 80%;
            margin: 0 auto 30px auto;
            padding: 25px 40px;
            background: linear-gradient(
                135deg,
                #6c4ed9,
                #4f7cff
            );
            border-radius: 22px;
            box-shadow:
                0px 8px 20px rgba(0, 0, 0, 0.15);
            box-sizing: border-box;
            text-align: center;
        }

        .detection-info {
            margin-bottom: 18px;
        }

        .detection-count {
            color: white;
            font-size: 17px;
            font-weight: 500;
        }

        .detection-count b {
            font-weight: 700;
        }


        /* ==================================================
           TOMBOL
        ================================================== */

        .stButton > button {
            border-radius: 10px;
            font-weight: 600;
            border: none;
            transition: 0.2s;
        }

        .stButton > button:hover {
            box-shadow: 0px 4px 10px rgba(0, 0, 0, 0.12);
        }


        /* ==================================================
           DATAFRAME
        ================================================== */

        [data-testid="stDataFrame"] {
            border-radius: 10px;
            overflow: hidden;
        }


        /* ==================================================
           DIVIDER
        ================================================== */

        hr {
            border: none;
            border-top: 1px solid #dfe4ec;
        }


        /* ==================================================
           METRIC
        ================================================== */

        [data-testid="stMetric"] {
            background-color: #ffffff;
            padding: 15px;
            border-radius: 12px;
            border: 1px solid #e5e7eb;
            box-shadow: 0px 3px 10px rgba(0, 0, 0, 0.06);
        }
        /* ==================================================
        CARD HASIL NESTED LOOP & HASH SET
        ================================================== */

        .st-key-nested_result_card,
        .st-key-hash_result_card {
            background-color: #ffffff !important;
            border-radius: 16px !important;

            padding: 0 0 20px 0 !important;

            margin: 0 5px 15px 5px !important;

            border: 1px solid #e5e7eb !important;

            box-shadow:
                0px 5px 15px rgba(0, 0, 0, 0.18) !important;

            box-sizing: border-box !important;
            overflow: hidden !important;
        }
        .st-key-nested_result_card > div:first-child,
        .st-key-hash_result_card > div:first-child {
            padding-left: 0 !important;
            padding-right: 0 !important;
        }
        .st-key-nested_result_card > div,
        .st-key-hash_result_card > div {
            padding-left: 10px !important;
            padding-right: 10px !important;
        }

        /* ==================================================
        HEADER CARD HASIL
        ================================================== */

        .result-card-header {
            padding: 13px 18px !important;
            margin: 0 0 18px 0 !important;
            font-size: 18px !important;
            font-weight: 700 !important;
        }

        /* ==================================================
        HEADER NESTED LOOP
        ================================================== */
        .nested-result-header {
            background: linear-gradient(
                135deg,
                #6c4ed9,
                #8b6bea
            ) !important;
            color: white !important;
        }

        /* ==================================================
        HEADER HASH SET
        ================================================== */

        .hash-result-header {
            background: linear-gradient(
                135deg,
                #2563eb,
                #4f8cff
            ) !important;
            color: white !important;
        }


        /* ==================================================
        JUDUL HASIL PERBANDINGAN
        ================================================== */

        .hasil-perbandingan-title {
            color: white !important;
            text-align: center !important;
            font-size: 20px !important;
            font-weight: 700 !important;
            margin: 25px 0 18px 0 !important;
        }

            /* ==================================================
            DETAIL PROSES INTERNAL
            ================================================== */

            .detail-section-title {
                color: white !important;
                text-align: center !important;
                font-size: 22px !important;
                font-weight: 700 !important;
                margin: 25px 0 20px 0 !important;
            }

            /* Card utama detail */
            .st-key-detail_nested_card,
            .st-key-detail_hash_card {
                background-color: white !important;
                border-radius: 16px !important;
                padding: 0 0 20px 0 !important;
                margin: 0 5px 15px 5px !important;
                border: 1px solid #e5e7eb !important;
                box-shadow: 0px 5px 15px rgba(0,0,0,0.18) !important;
                box-sizing: border-box !important;
                overflow: hidden !important;
            }

            /* Isi card */
            .st-key-detail_nested_card > div,
            .st-key-detail_hash_card > div {
                padding-left: 15px !important;
                padding-right: 15px !important;
            }

            /* Header full width */
            .st-key-detail_nested_card > div:first-child,
            .st-key-detail_hash_card > div:first-child {
                padding-left: 0 !important;
                padding-right: 0 !important;
            }

            /* Header detail */
            .detail-card-header {
                padding: 13px 18px !important;
                margin: 0 0 18px 0 !important;
                font-size: 18px !important;
                font-weight: 700 !important;
            }

            /* Nested Loop */
            .nested-detail-header {
                background: linear-gradient(
                    135deg,
                    #6c4ed9,
                    #8b6bea
                ) !important;
                color: white !important;
            }

            /* Hash Set */
            .hash-detail-header {
                background: linear-gradient(
                    135deg,
                    #2563eb,
                    #4f8cff
                ) !important;
                color: white !important;
            }

            /* Expander di dalam card */
            .st-key-detail_nested_card [data-testid="stExpander"],
            .st-key-detail_hash_card [data-testid="stExpander"] {
                border-radius: 10px !important;
                border: 1px solid #e5e7eb !important;
                margin-bottom: 10px !important;
            }

            /* Teks penjelasan */
            .st-key-detail_nested_card p,
            .st-key-detail_hash_card p {
                line-height: 1.6 !important;
            }

            /* ============================================================
            DETAIL PERHITUNGAN NESTED LOOP
            ============================================================ */

            .calculation-card {
                background: #ffffff;
                border: 1px solid #e5e7eb;
                border-radius: 12px;
                padding: 18px 20px;
                margin-top: 12px;
                margin-bottom: 10px;
            }

            .calculation-card h4 {
                margin: 0 0 16px 0;
                color: #4f46e5;
                font-size: 18px;
                font-weight: 700;
            }

            .calculation-card p {
                margin: 7px 0;
                color: #374151;
                font-size: 14px;
                line-height: 1.6;
            }

            .calculation-detail {
                background: #f8f9ff;
                border-left: 4px solid #6c4ed9;
                border-radius: 10px;
                padding: 18px 20px;
                margin: 12px 0;
            }

            .calculation-detail b {
                color: #374151;
                font-size: 14px;
            }

            .calculation-formula {
                background: #ffffff;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                padding: 12px 15px;
                margin: 10px 0 18px 0;
                color: #4f46e5;
                font-size: 15px;
                font-weight: 600;
                font-family: monospace;
            }

            .calculation-detail p {
                margin: 12px 0 0 0;
                color: #374151;
                font-size: 14px;
                line-height: 1.6;
            }

            .calculation-reason {
                background: #f4f7fb;
                border-radius: 10px;
                padding: 15px 18px;
                margin: 10px 0 18px 0;
            }

            .calculation-reason b {
                color: #374151;
                font-size: 14px;
            }

            .calculation-reason p {
                margin: 8px 0 0 0;
                color: #4b5563;
                font-size: 14px;
                line-height: 1.7;
            }

            .total-calculation-title {
                margin-top: 20px;
                margin-bottom: 12px;
                color: #4f46e5;
                font-size: 17px;
                font-weight: 700;
            }

            /* =========================================================
            CARD PERBANDINGAN
            ========================================================= */

            .comparison-card {
                width: 80%;
                margin: 25px auto 30px auto;
                padding: 30px 40px;
                background-color: #ffffff;
                border-radius: 22px;
                box-shadow: 0px 8px 20px rgba(0, 0, 0, 0.10);
                border: 1px solid #e5e7eb;
                box-sizing: border-box;
            }

            /* JUDUL */
            .comparison-title {
                color: #333333;
                text-align: center;
                font-size: 24px;
                font-weight: 700;
                margin-bottom: 28px;
            }

            /* BAGIAN OPERASI / WAKTU / MEMORI */
            .comparison-section {
                margin-bottom: 25px;
            }

            /* JUDUL BAGIAN */
            .comparison-section-title {
                font-size: 17px;
                font-weight: 700;
                color: #374151;
                margin-bottom: 12px;
            }

            /* BARIS */
            .comparison-row {
                display: flex;
                align-items: center;
                margin-bottom: 10px;
            }

            /* NAMA ALGORITMA */
            .comparison-label {
                width: 120px;
                min-width: 120px;
                font-size: 14px;
                font-weight: 600;
                color: #555555;
            }

            /* AREA BAR */
            .comparison-bar-container {
                flex: 1;
                height: 32px;
                background-color: #f1f3f7;
                border-radius: 8px;
                overflow: hidden;
            }

            /* BAR */
            .comparison-bar {
                height: 100%;
                border-radius: 8px;
                display: flex;
                align-items: center;
                padding-left: 12px;
                padding-right: 10px;
                color: white;
                font-size: 13px;
                font-weight: 600;
                white-space: nowrap;
                box-sizing: border-box;
                min-width: 50px;
            }

            /* NESTED LOOP */
            .bar-nested {
                background: linear-gradient(
                    90deg,
                    #6c4ed9,
                    #8b6bea
                );
            }

            /* HASH SET */
            .bar-hash {
                background: linear-gradient(
                    90deg,
                    #2563eb,
                    #4f8cff
                );
            }

            /* =========================================================
            RINGKASAN
            ========================================================= */

            .comparison-summary {
                margin-top: 28px;
                padding: 18px 20px;
                background-color: #f8f9fc;
                border: 1px solid #e5e7eb;
                border-left: 5px solid #6c4ed9;
                border-radius: 12px;
            }

            /* JUDUL RINGKASAN */
            .comparison-summary-title {
                font-size: 17px;
                font-weight: 700;
                color: #333333;
                margin-bottom: 12px;
            }

            /* ISI RINGKASAN */
            .comparison-summary p {
                margin: 8px 0;
                font-size: 14px;
                color: #555555;
                line-height: 1.6;
            }
        </style>
        """,
        unsafe_allow_html=True
    )

