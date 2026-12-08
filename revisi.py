import streamlit as st
from datetime import date

IURAN_WAJIB = 50000  # iuran per bulan per anggota

st.set_page_config(page_title="KAS DIGITAL", layout="wide")

st.markdown("""
<style>
/* BACKGROUND UTAMA JADI PINK PASTEL */
.stApp { background-color: #FFD1DC; }
h1, h2, h3 { color: #8B0054; }
p, label { color: #4A0033; }

/* SIDEBAR DOANG YANG KUNING */
section[data-testid="stSidebar"] { background-color: #FFF9C4; }
section[data-testid="stSidebar"] h1 { color: #E75480; }
section[data-testid="stSidebar"] p { color: #5C5C00; }

/* TOMBOL KUNING BIAR POP */
.stButton > button {
    background-color: #FFD966;
    color: black;
    border-radius: 12px;
    border: none;
    font-weight: bold;
}
.stButton > button:hover {
    background-color: #FFC93C;
    color: black;
}

/* CARD PUTIH + BORDER PINK */
.card {
    background: white;
    padding: 15px;
    border-radius: 15px;
    border: 3px solid #FF8FAB;
    text-align: center;
}
.card p { color: #E75480; font-weight: bold; }
.card h2 { color: #2D2D2D; }

/* TABEL */
table {
    width: 100%;
    border-collapse: collapse;
    background: white;
    border-radius: 10px;
    overflow: hidden;
}
th { background-color: #FF8FAB; color: white; padding: 10px; text-align: left; }
td { padding: 10px; border-bottom: 1px solid #FFD1DC; }
</style>
""", unsafe_allow_html=True)


def hitung_status(jumlah):
    """Status ditentukan dari jumlah yang sudah dibayar vs iuran wajib."""
    return "Lunas" if jumlah >= IURAN_WAJIB else "Belum Lunas"


def tampil_tabel(data):
    if len(data) == 0:
        st.info("Belum ada data.")
        return
    html = "<table><tr><th>Nama</th><th>Bulan</th><th>Jumlah Dibayar</th><th>Kurang</th><th>Metode</th><th>Status</th><th>Tanggal</th></tr>"
    for d in data:
        warna = "#D4F5D4" if d["Status"] == "Lunas" else "#FFF9C4"
        kurang = max(IURAN_WAJIB - d["Jumlah"], 0)
        html += (
            f"<tr><td>{d['Nama']}</td><td>{d['Bulan']}</td>"
            f"<td>Rp {d['Jumlah']:,}</td><td>Rp {kurang:,}</td>"
            f"<td>{d['Metode']}</td>"
            f"<td style='background:{warna}'>{d['Status']}</td>"
            f"<td>{d['Tanggal']}</td></tr>"
        )
    html += "</table>"
    st.markdown(html, unsafe_allow_html=True)


if "data" not in st.session_state:
    st.session_state.data = [
        {"Nama": "iren", "Bulan": "Desember", "Jumlah": 75000, "Metode": "Cash", "Status": "Lunas", "Tanggal": "2026-12-01"},
        {"Nama": "uyung", "Bulan": "Desember", "Jumlah": 80000, "Metode": "Transfer", "Status": "Lunas", "Tanggal": "2026-12-01"},
        {"Nama": "kirana", "Bulan": "Desember", "Jumlah": 0, "Metode": "-", "Status": "Belum Lunas", "Tanggal": "-"},
        {"Nama": "napis", "Bulan": "Desember", "Jumlah": 0, "Metode": "-", "Status": "Belum Lunas", "Tanggal": "-"},
    ]

data = st.session_state.data
lunas = [d for d in data if d["Status"] == "Lunas"]
belum = [d for d in data if d["Status"] == "Belum Lunas"]
sudah_bayar = [d for d in data if d["Jumlah"] > 0]

# Saldo = semua uang yang benar-benar sudah masuk (termasuk pembayaran sebagian)
total_saldo = sum(d["Jumlah"] for d in data)

with st.sidebar:
    st.title("KAS DIGITAL")
    st.write("Sistem Pencatatan Keuangan")
    st.divider()
    st.write("**MENU UTAMA**")
    menu = st.radio("", ["Beranda", "Input Pembayaran", "Status Pembayaran", "Total KAS"], label_visibility="collapsed")
    st.divider()
    st.info(f"Iuran Wajib: Rp {IURAN_WAJIB:,} / bulan")

if menu == "Beranda":
    st.title("Beranda Aplikasi KAS")
    st.write("Selamat datang di pusat kendali pencatatan uang kas. Gunakan menu di samping kiri untuk mengelola transaksi, jangan lupa bayar yah!!")
    c1, c2, c3 = st.columns(3)
    c1.markdown(f"<div class='card'><p>Total Saldo KAS</p><h2>Rp {total_saldo:,}</h2></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='card'><p>Transaksi Lunas</p><h2>{len(lunas)} Orang</h2></div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='card'><p>Belum Lunas</p><h2>{len(belum)} Orang</h2></div>", unsafe_allow_html=True)

    st.subheader("Fitur Utama Aplikasi")
    f1, f2, f3 = st.columns(3)
    f1.write("**1. Input Pembayaran**\n\nCatat setoran kas anggota lengkap dengan pilihan bulan dan metode pembayaran. Status Lunas/Belum Lunas dihitung otomatis.")
    f2.write("**2. Status Pembayaran**\n\nPantau daftar anggota yang sudah lunas maupun yang masih memiliki tunggakan iuran.")
    f3.write("**3. Total KAS**\n\nLihat laporan akumulasi dana terkumpul, sisa kekurangan, serta grafik perbandingan kas.")
    st.subheader("Riwayat Transaksi Terbaru")
    tampil_tabel(sudah_bayar)

elif menu == "Input Pembayaran":
    st.title("Input Pembayaran")
    st.caption(f"Jika jumlah kurang dari Rp {IURAN_WAJIB:,}, status otomatis Belum Lunas. "
               "Kalau nama dan bulan yang sama bayar lagi, jumlahnya akan ditambahkan (cicilan).")
    with st.form("form_bayar"):
        nama = st.text_input("Nama Anggota")
        bulan = st.selectbox("Bulan", ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"])
        jumlah = st.number_input("Jumlah (Rp)", min_value=0, step=1000, value=IURAN_WAJIB)
        metode = st.selectbox("Metode Pembayaran", ["Cash", "Transfer", "QRIS"])
        submit = st.form_submit_button("Simpan Pembayaran")

        if submit:
            nama_bersih = nama.strip()
            if nama_bersih == "":
                st.warning("Isi nama dulu ya!")
            elif jumlah <= 0:
                st.warning("Jumlah harus lebih dari 0!")
            else:
                # Cek apakah nama + bulan sudah ada (cicilan / update data awal)
                existing = next(
                    (d for d in st.session_state.data
                     if d["Nama"].lower() == nama_bersih.lower() and d["Bulan"] == bulan),
                    None,
                )
                if existing:
                    existing["Jumlah"] += jumlah
                    existing["Metode"] = metode
                    existing["Tanggal"] = str(date.today())
                    existing["Status"] = hitung_status(existing["Jumlah"])
                    total_bayar = existing["Jumlah"]
                    status = existing["Status"]
                else:
                    status = hitung_status(jumlah)
                    total_bayar = jumlah
                    st.session_state.data.append({
                        "Nama": nama_bersih,
                        "Bulan": bulan,
                        "Jumlah": jumlah,
                        "Metode": metode,
                        "Status": status,
                        "Tanggal": str(date.today()),
                    })

                if status == "Lunas":
                    st.success(f"{nama_bersih} berhasil dicatat Lunas! (total dibayar Rp {total_bayar:,})")
                else:
                    kurang = IURAN_WAJIB - total_bayar
                    st.warning(f"{nama_bersih} tercatat Belum Lunas, kurang Rp {kurang:,}")

elif menu == "Status Pembayaran":
    st.title("Status Pembayaran")
    filter_status = st.selectbox("Filter", ["Semua", "Lunas", "Belum Lunas"])
    if filter_status == "Semua":
        tampil = data
    else:
        tampil = [d for d in data if d["Status"] == filter_status]
    tampil_tabel(tampil)
    st.write(f"Total: {len(tampil)} orang")

elif menu == "Total KAS":
    st.title("Total KAS")
    total_target = len(data) * IURAN_WAJIB
    # Kelebihan bayar tidak boleh membuat sisa kekurangan negatif
    sisa_kekurangan = sum(max(IURAN_WAJIB - d["Jumlah"], 0) for d in data)

    c1, c2 = st.columns(2)
    c1.markdown(f"<div class='card'><p>Total Terkumpul</p><h2>Rp {total_saldo:,}</h2></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='card'><p>Sisa Kekurangan</p><h2>Rp {sisa_kekurangan:,}</h2></div>", unsafe_allow_html=True)

    st.subheader("Perbandingan")
    st.write(f"Lunas: {len(lunas)} orang")
    st.progress(len(lunas) / len(data) if len(data) > 0 else 0)
    st.write(f"Belum Lunas: {len(belum)} orang")
    st.progress(len(belum) / len(data) if len(data) > 0 else 0)
    tampil_tabel(data)

    if st.button("Hapus Semua Data"):
        st.session_state.data = []
        st.rerun()