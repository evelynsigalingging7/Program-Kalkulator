def nama_pengguna():  
    print("SELAMAT DATANG DI KALKULATOR SEDERHANA")
    nama = input("MASUKAN NAMA ANDA: ")
    nim = input("MASUKAN NIM ANDA: ")
    print(f"Halo {nama} dengan NIM {nim}, selamat menggunakan kalkulator sederhana ini!")

def penjumlahan(a, b):
    return a + b
def pengurangan(a, b):
    return a - b
def perkalian(a, b):
    return a * b
def pembagian(a, b):
    return a / b
def perpangkatan(a, b):
    return a ** b
def akar_kuadrat(a):
    return a ** 0.5

def menu():
    print("Pilih operasi matematika:")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Perpangkatan")
    print("6. Akar Kuadrat")
    print("7. Exit")
    choice = input("Masukkan pilihan (1-7): ")
    if choice in ['1', '2', '3', '4', '5']:
        a = float(input("Masukkan angka pertama: "))
        b = float(input("Masukkan angka kedua: "))
        if choice == '1':
            print(f"Hasil: {penjumlahan(a, b)}")
        elif choice == '2':
            print(f"Hasil: {pengurangan(a, b)}")
        elif choice == '3':
            print(f"Hasil: {perkalian(a, b)}")
        elif choice == '4':
            print(f"Hasil: {pembagian(a, b)}")
        elif choice == '5':
            print(f"Hasil: {perpangkatan(a, b)}")
    elif choice == '6':
        x = float(input("Masukkan angka: "))
        print(f"Hasil: {akar_kuadrat(x)}")
    elif choice == '7':
        print("TERIMA KASIH TELAH MENGGUNAKAN PROGRAM INI")
        exit()
    else:
        print("Pilihan tidak valid")
        return menu()
while True:
    nama_pengguna()
    menu()
    hitung_ulang = input("Apakah Anda ingin menghitung lagi? (y/n): ").lower()
    if hitung_ulang == 'y':
        continue
    else:
        print("Terima kasih telah menggunakan kalkulator sederhana.")
        break