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