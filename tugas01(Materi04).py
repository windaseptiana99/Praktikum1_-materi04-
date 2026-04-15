belanja = {
    "senin": [
        ("beras", 5, 12000),
        ("gula", 2, 14000),
        ("minyak", 3, 15000),
    ],
    "selasa": [
        ("beras", 2, 12000),
        ("telur", 10, 2000),
        ("mie", 5, 3000)
    ],
    "rabu":[
        ("gula", 1, 14000),
        ("mie", 3,  3000),
        ("kopi", 2, 10000)
    ]
}

def hitung_total_per_hari(data_hari):
    total =0
    for nama, jumlah, harga in data_hari:
        total += jumlah * harga
    return total

def rekap_semua_barang(data):
    rekap = {}
    for hari in data:
        for nama, jumlah, harga in data [hari]:
            if nama not in rekap:
                rekap[nama]= {
                    "jumlah":0,
                    "total_harga":0
                }
            rekap [nama]["jumlah"] += jumlah
            rekap[nama]["total_harga"] += jumlah * harga
    return rekap

def urutkan_barang_terbanyak(rekap):
    return sorted(rekap.items(), key=lambda x: x[1]["jumlah"], reverse=True)

def cari_barang(belanja, keyword):
    hasil = []
    for hari, daftar in belanja.items():
        for nama, jumlah, harga in daftar:
            if keyword.lower() in nama.lower():
                hasil.append((hari, nama, jumlah, harga))
    return hasil

print("\n===Total Per Hari ===")
for hari in belanja:
    total =hitung_total_per_hari(belanja[hari])
    print(f"{hari}: Rp {total}")

total_semua = sum(hitung_total_per_hari(belanja[h])for h in belanja)
print(f"\nTOTAL SEMUA BELANJA: Rp{total_semua}")

rekap = rekap_semua_barang(belanja)

print("\n=====REKAP SEMUA BARANG=====")
for nama, info in rekap.items():
    print(f"{nama} -> jumlah: {info['jumlah']}, total: Rp{info['total_harga']}")

terbanyak = urutkan_barang_terbanyak(rekap)

print("\n===== BARANG TERBANYAK=====")
for nama, info in terbanyak:
    print(f"{nama} ({info['jumlah']}pcs)")

keyword = input("\nmasukkan nama barang yang ingin dicari: ")
hasil = cari_barang(belanja, keyword)

print("\n===== HASIL PENCARIAN =====")
if hasil:
    for hari, nama, jumlah, harga in hasil:
        print(f"{hari} -> {nama} | jumlah: {jumlah} | harga: {harga}")
else:
    print("Barang Tidak Ditemukan")

if total_semua > 100000:
    diskon = total_semua * 0.1
    total_akhir = total_semua - diskon
    print(f"\nAnda mendapat diskon 10%: Rp {diskon}")
    print(f"Total setelah Diskon: Rp {total_akhir}")
else:
    print("\nTidak ada diskon")