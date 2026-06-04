import streamlit as st
import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_info(
    dict(st.secrets["gcp_service_account"]),
    scopes=SCOPES
)

client = gspread.authorize(creds)

SHEET_ID = "1fiNUhlK9K0skT4qn3x5615FCLyDOcF-ojuXNNiab3i0"

sheet = client.open_by_key(SHEET_ID).sheet1

def save_lead(name, phone):
    sheet.append_row([
        name,
        phone
    ])