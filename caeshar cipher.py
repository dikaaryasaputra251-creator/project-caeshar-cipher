import string

abjad = string.ascii_lowercase * 2

input_enkripsi = ["encode", "encrypt", "enkripsi"]
input_dekripsi = ["decode", "decrypt", "dekripsi"]

input_valid = input_enkripsi + input_dekripsi

def caesar(arah_cipher, teks_awal, jumlah_shift):
    hasil_teks = ""
    proses = "enkripsi"

    if arah_cipher in input_dekripsi:
        proses = "dekripsi"
        jumlah_shift *= -1

    for karakter in teks_awal:

        if karakter in abjad:

            index = abjad.index(karakter)

            index_baru = index + jumlah_shift

            hasil_teks += abjad[index_baru]

        else:
            hasil_teks += karakter

    print(f"\nTeks setelah proses {proses}: {hasil_teks}\n")

lanjut = True

while lanjut:

    arah = input(
        "Ketik ENKRIPSI untuk mengenkripsi atau DEKRIPSI untuk mendekripsi: "
    ).casefold()

    if arah not in input_valid:
        print(f"\nInput '{arah}' tidak valid.\n")
        continue

    teks = input(f"\nMasukkan teks yang ingin di-{arah}: ").casefold()
    shift = int(input("Masukkan jumlah pergeseran huruf: ")) % 26
    caesar(arah, teks, shift)
    ulang = input("Apakah ingin mencoba lagi? (y/n): ").casefold()

    if ulang != "y":
        lanjut = False
        print("\nProgram selesai. Terima kasih.")