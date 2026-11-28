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
            z-index: 900 !important;
            border-radius: 0 !important;
            box-sizing: border-box;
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
           SIDEBAR
        ================================================== */

        [data-testid="stSidebar"] {
            background: linear-gradient(
                135deg,
                #6c4ed9,
                #4f7cff
            ) !important;
            border-right: none;
            padding-top: 60px !important;
            z-index: 1000 !important;
        }

        /* ==================================================
        TOMBOL BUKA / TUTUP SIDEBAR
        ================================================== */

        /* ==================================================
        TULISAN SIDEBAR
        ================================================== */

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: white !important;
            font-size: 25px !important;
            font-weight: 700 !important;
            margin-bottom: 10px !important;
            text-align: center !important;
            letter-spacing: 0.5px;
        }

        [data-testid="stSidebar"] p {
            color: white !important;
            font-size: 18px !important;
            font-weight: 500 !important;
        }


        /* ==================================================
        MENU RADIO
        ================================================== */

        [data-testid="stSidebar"] label {
            color: white !important;
            font-size: 18px !important;
            font-weight: 500 !important;
            padding-top: 8px !important;
            padding-bottom: 8px !important;
            text-align: center !important;
        }

        [data-testid="stSidebar"] [data-testid="stRadio"] > div {
            align-items: center !important;
        }

        /* ==================================================
           CARD
        ================================================== */

        .custom-card{
            background-color: #ffffff;
            padding: 20px;
            border-radius: 14px;
            border: 1px solid #dfe4ec;
            box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.08);
            margin-bottom: 15px;
        }

        /* Card Streamlit */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #ffffff;
            border-radius: 16px !important;
            border: 1px solid #e1e5ec !important;
            box-shadow: 0px 6px 18px rgba(0, 0, 0, 0.10) !important;
            padding: 8px;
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

        </style>
        """,
        unsafe_allow_html=True
    )