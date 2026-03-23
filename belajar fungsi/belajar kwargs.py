import os
os.system('cls')

def fungsi(nama,umur,tinggi):
    print(f'Nama: {nama}, Umur: {umur}, Tinggi: {tinggi}')

fungsi('udin',25,40)

def fungsi(**kwargs):
    nama = kwargs['nama']
    umur = kwargs['umur']
    tinggi = kwargs['tinggi']
    print(f'Nama: {nama}, Umur: {umur}, Tinggi: {tinggi}')

fungsi(nama = 'udin', umur = 25, tinggi = 40)


def math(*args,**kwargs):
    output = 0
    if kwargs['option'] == 'tambah':
        for angka in args:
            output +=angka
    elif kwargs['option'] == 'kali':
        output = 1
        for angka in args:
            output*=angka
    else:
        print('tidak ada operasi')

    return output

hasil = math(1,2,3,4,option='tambah')
hasil = math(1,2,3,4,option='kali')
print(f'hasil tambah: {hasil}')
print(f'hasil kali: {hasil}')