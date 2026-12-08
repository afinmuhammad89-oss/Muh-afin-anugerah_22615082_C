# Nama  : Muh afin anugerah
# NIM   : 22615082
# Soal 4 - Antrean Konsultasi Mahasiswa

antrean = ["Andi", "Budi", "Citra"]

nama_baru = "Dinda"
nama_prioritas = "Eko"

antrean.append(nama_baru)

antrean.insert(0, nama_prioritas)

dilayani = antrean.pop(0)

print("\n===== ANTREAN KONSULTASI =====")
print("Nama yang dilayani :", dilayani)
print("Sisa antrean       :", antrean)
print("Jumlah orang       :", len(antrean))
print("Dua nama terdepan  :", antrean[:2])