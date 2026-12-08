# Nama  : Muh afin anugerah
# NIM   : 22615082
# Soal 5 - Arsip Peserta Praktikum

peserta_awal = ["Ayu", "Budi", "Citra"]
peserta_baru = "Dinda"

# Menulis data awal
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(peserta_awal) + "\n")

# Menambahkan peserta baru
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca isi file
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi = file.read()

print("\n===== ARSIP PESERTA PRAKTIKUM =====")
print(isi)