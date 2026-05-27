import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(layout="wide")

conn = sqlite3.connect("clinic_erp.db")

st.title("Clinic ERP Dashboard")

# STOCK
st.header("Stock (FIFO)")

stock = pd.read_sql("""
SELECT item_id, SUM(remaining_qty) AS stock
FROM fifo_batches
GROUP BY item_id
""", conn)

st.dataframe(stock)