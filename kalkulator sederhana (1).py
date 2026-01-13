print("SELAMAT DATANG DI KALKULATOR SEDERHANA")
nama = input("MASUKAN NAMA ANDA: ")
nim = input("MASUKAN NIM ANDA: ")
print(f"Halo {nama} dengan NIM {nim}, selamat menggunakan kalkulator sederhana ini!")

def perhitungan(): #untuk menampung fungsi lambda dalam perhitungan kalkulator
    tambah_lambda = lambda x, y: x + y
    kurang_lambda = lambda x, y: x - y
    kali_lambda = lambda x, y: x * y
    bagi_lambda = lambda x, y: x / y
    perpangkatan_lambda = lambda x, y: x ** y
    akar_kuadrat_lambda = lambda x: x ** 0.5

    return tambah_lambda, kurang_lambda, kali_lambda, bagi_lambda, perpangkatan_lambda, akar_kuadrat_lambda

def menu(): # menu untuk menjalankan proses kalkulator
    print("Pilih operasi:")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Perpangkatan")
    print("6. Akar Kuadrat")
    print("7. Exit")
    pilihan = input("Masukkan pilihan (1/2/3/4/5/6/7): ")

    tambah, kurang, kali, bagi, perpangkatan, akar_kuadrat = perhitungan() #memanggil def perhitungan yang dibuat diawal

    if pilihan in ['1', '2', '3', '4', '5']: #memilih operasi yang diinginkan
        a = float(input("Masukkan angka pertama: "))
        b = float(input("Masukkan angka kedua: "))
        if pilihan == '1':
            print(f"Hasil: {tambah(a, b)}")
        elif pilihan == '2':
            print(f"Hasil: {kurang(a, b)}")
        elif pilihan == '3':
            print(f"Hasil: {kali(a, b)}")
        elif pilihan == '4':
            print(f"Hasil: {bagi(a, b)}")
        elif pilihan == '5':
            print(f"Hasil: {perpangkatan(a, b)}")
    elif pilihan == '6':
        num = float(input("Masukkan angka: "))
        print(f"Hasil: {akar_kuadrat(num)}")
    elif pilihan == '7':
        print("Terima kasih telah menggunakan kalkulator sederhana.")
        exit()
    else:
        print("Pilihan tidak valid")
        return menu()
# Kalkulator Sederhana
while True:
    menu()
    Lagi = input("ingin melakukan perhitungan lagi?(y/n):").lower()
    if Lagi == "y":
        continue
    elif Lagi == "n":
        print("terima kasih telah menggunakan kalkulator sederhana")
        break