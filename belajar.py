import requests


# AMBIL DATA DAFTAR SURAT
url_surat = "https://equran.id/api/v2/surat"
response = requests.get(url_surat)
data = response.json()

daftar_surat = data["data"]

print("=" * 50)
print("DAFTAR SURAT AL-QUR'AN")
print("=" * 50)

for surat in daftar_surat:
    print(f"{surat['nomor']:>3}. {surat['namaLatin']:<15} | "
        f"{surat['jumlahAyat']:>3} ayat | {surat['arti']}")

# FITUR TAMBAHAN: INPUT USER
pilihan = int(input("\nMasukkan nomor surat yang ingin dilihat ayatnya: "))


# AMBIL DETAIL SURAT
detail_url = f"https://equran.id/api/v2/surat/{pilihan}"
detail_response = requests.get(detail_url)
detail_data = detail_response.json()

surat = detail_data["data"]

print("\n" + "=" * 50)
print(f"SURAT {surat['namaLatin'].upper()}")
print("=" * 50)
print(f"Nama Arab   : {surat['nama']}")
print(f"Arti        : {surat['arti']}")
print(f"Jumlah Ayat : {surat['jumlahAyat']}")
print(f"Turun di    : {surat['tempatTurun']}")

print("\nBeberapa Ayat:\n")

# Tampilkan 5 ayat pertama
for ayat in surat["ayat"][:5]:
    print(f"Ayat {ayat['nomorAyat']}")
    print(ayat["teksArab"])
    print(ayat["teksIndonesia"])
    print("-" * 40)
