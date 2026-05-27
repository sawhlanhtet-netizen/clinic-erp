import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(layout="wide")
conn = sqlite3.connect("clinic_erp.db")

st.title("Clinic ERP Dashboard")

# --- Stock (FIFO) ---
st.header("Stock (FIFO)")
stock = pd.read_sql("SELECT item_id, SUM(remaining_qty) AS stock FROM fifo_batches GROUP BY item_id", conn)
st.dataframe(stock, use_container_width=True)

# --- Main Store ---
st.header("Main Store Stock")
main_store = pd.read_sql("SELECT * FROM main_store", conn)
st.dataframe(main_store, use_container_width=True)

# --- OT Usage ---
st.header("OT Usage")
ot_usage = pd.read_sql("SELECT * FROM inventory_ledger WHERE destination_location='OT_ROOM'", conn)
st.dataframe(ot_usage, use_container_width=True)

conn.close()
