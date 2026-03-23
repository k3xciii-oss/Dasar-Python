import os
os.system('cls')

def fungsi (nama,tinggi,berat):
    print(f'Nama saya {nama}, tinggi saya {tinggi} cm dan berat saya {berat} kg.')

fungsi('Kevin',180,75)

def fungsi(data_list):
    data =  data_list.copy()
    nama  = data[0]
    tinggi = data[1]
    berat = data[2]
    print(f'Nama saya {nama}, tinggi saya {tinggi} cm dan berat saya {berat} kg.')

fungsi(['Andi',170,65])

def fungsi(*data):
    nama = data[0]
    tinggi = data[1]
    berat = data[2]
    print(f'Nama saya {nama}, tinggi saya {tinggi} cm dan berat saya {berat} kg.')

fungsi('Budi',175,70)

#studi kasus
def tambah(*args):
    #data tuple
    output = 0
    for angka in args:
        output += angka
    return output


hasil = tambah(5,10,15,20,25)
print(f'hasil {hasil}')
