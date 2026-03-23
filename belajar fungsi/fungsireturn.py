import os
os.system('cls')

def kuadrat(angka):
    hasil = angka ** 2
    return hasil

y = kuadrat(int(input('Masukkan angka yang ingin dikuadratkan: ')))
print(f'Hasil kuadrat dari 5 adalah {y}')

z = 10 + kuadrat(4)
print(z)

def fungsi_tambah(angka1, angka2):
    return angka1 + angka2

a = fungsi_tambah(5, 10)
print(a)

def operasi_matematika(angka_1,angka_2):
    tambah = angka_1 + angka_2
    kurang = angka_1 - angka_2
    kali = angka_1 * angka_2
    bagi = angka_1 / angka_2
    return tambah, kurang, kali, bagi

k,l,m,n = operasi_matematika(20, 5)

print(f'Hasil tambah: {k}')
print(f'Hasil kurang: {l}')
print(f'Hasil kali: {m}')
print(f'Hasil bagi: {n}')