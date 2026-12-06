import streamlit as st
import pandas as pd

st.set_page_config(page_title="Dashboard Penjualan Kantin", layout="wide")

st.title("📊 Dashboard Monitoring Penjualan Kantin")
st.markdown("Analisis performa penjualan harian berdasarkan kategori menu.")

df = pd.read_csv("data_kantin.csv")
df["Total_Pendapatan"] = df["Harga_Satuan"] * df["Terjual"]

st.sidebar.header("Filter Data")
kategori_terpilih = st.sidebar.multiselect(
    "Pilih Kategori Menu:",
    options=df["Kategori"].unique(),
    default=df["Kategori"].unique()
)

df_filtered = df[df["Kategori"].isin(kategori_terpilih)]

col1, col2 = st.columns(2)
total_omzet = df_filtered["Total_Pendapatan"].sum()
total_porsi = df_filtered["Terjual"].sum()

col1.metric("Total Pendapatan", f"Rp {total_omzet:,.0f}")
col2.metric("Total Item Terjual", f"{total_porsi} Porsi/Cup")

st.divider()

st.subheader("Grafik Pendapatan per Menu")
grafik_data = df_filtered.groupby("Menu")["Total_Pendapatan"].sum()
st.bar_chart(grafik_data)

with st.expander("Lihat Detail Data Mentah"):
    st.dataframe(df_filtered, use_container_width=True)
