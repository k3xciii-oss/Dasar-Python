nama = input("Masukkan nama: ")
umur = input("Masukkan umur: ")
alamat = input('Masukkan alamat: ')

with open("biodata.txt", "a") as file:
    file.write(f"Nama: {nama}, Umur: {umur}, Alamat {alamat}\n")

print("Data tersimpan!")

with open("biodata.txt", "r") as file:
    print("\nIsi File:")
    print(file.read())

