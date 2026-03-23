import os
os.system('cls')


def hello_world(nama):
    print(f'Selamat datang wahai {nama}!')

hello_world('Kevin')
hello_world('Andi')


def tambah(angka1, angka2):
    hasil = angka1 + angka2
    print(f'Hasil penjumlahan {angka1} + {angka2} = {hasil}')

tambah(5, 10)
tambah(12333, 98765)

def say_hi(murid):
    data_murid = murid.copy()
    for murid in data_murid:
        print(f'halo yang terhormat {murid}')

anggota = ['kevin', 'andi', 'budi', 'susi']


say_hi(anggota)