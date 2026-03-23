import os
os.system('cls')

def data_mahasiswa(*args):
    nama = args [0]
    nim = args [1]
    jurusan = args [2]
    print(f'Mahasiswa bernama {nama} dengan NIM {nim} mengambil jurusan {jurusan}.')

data_mahasiswa('kevin maulana','1234545454','Teknik Informatika')

def tambah_1(*args):
    hasil = []
    for angka in args:
        hasil.append(angka + 1)
        
    return hasil
    
print(tambah_1(1,2,3,4,5,6,7,8,9))