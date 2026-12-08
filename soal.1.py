# Nama  : Muh afin anugerah
# NIM   : 22615082
# Soal 1 - Kartu Peserta Praktikum

nama = input("Masukkan nama: ")
nim = input("Masukkan NIM: ")
kelas = input("Masukkan kelas: ")

nama = nama.strip().title()
kelas = kelas.strip().upper()

kode = kelas + "-" + nim[-3:]

print("\n===== KARTU PESERTA PRAKTIKUM =====")
print(f"{'Nama':<12}: {nama}")
print(f"{'NIM':<12}: {nim}")
print(f"{'Kelas':<12}: {kelas}")
print(f"{'Kode Peserta':<12}: {kode}")