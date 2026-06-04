import streamlit as st
import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

SHEET_ID = "1fiNUhlK9K0skT4qn3x5615FCLyDOcF-ojuXNNiab3i0"


# -----------------------------
# SAFE CLIENT INITIALIZATION
# -----------------------------
@st.cache_resource
def get_sheet():
    creds = Credentials.from_service_account_info(
        st.secrets["gcp_service_account"],
        scopes=SCOPES
    )

    client = gspread.authorize(creds)
    sheet = client.open_by_key(SHEET_ID).sheet1

    return sheet


# -----------------------------
# SAVE LEAD FUNCTION
# -----------------------------
def save_lead(name, phone):
    try:
        sheet = get_sheet()
        sheet.append_row([name, phone])

    except Exception as e:
        st.error(f"Google Sheets error: {e}")
        raise