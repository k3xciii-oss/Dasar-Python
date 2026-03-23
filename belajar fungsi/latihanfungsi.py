import os



#program membuat luas dan keliling persegi panjang

# os.system('cls')
# print(f'{'PROGRAM MENGHITUNG LUAS':^40}')
# print(f'{"DAN KELILING PERSEGI PANJANG":^40}')
# print(f'{'-'*40:^40}')

# LEBAR = int(input('Masukkan lebar persegi panjang: '))
# PANJANG = int(input('Masukkan panjang persegi panjang: '))

# #PROGRAM MENGHITUNG LUAS 
# LUAS = LEBAR * PANJANG
# KELILING = 2 * (LEBAR + PANJANG)

# #TAMPLKAN HASILNYA
# print(f'hasil perhitungan luas = {LUAS}')
# print(f'hasil perhitungan keliling = {KELILING}')

def header():
    os.system('cls')
    print(f'{"PROGRAM MENGHITUNG LUAS":^40}')
    print(f'{"DAN KELILING PERSEGI PANJANG":^40}')
    print(f'{"-"*40:^40}')

def input_user():
    lebar = int(input('Masukkan lebar persegi panjang: '))
    panjang = int(input('Masukkan panjang persegi panjang: '))
    return lebar, panjang

def hitung_luas(lebar, panjang):
    return lebar * panjang

def hitung_keliling(lebar, panjang):
    return 2 * (lebar + panjang)

def display(message,value):
    print(f'hasil perhitungan {message} = {value}')

while True:
    header()
    opsi = input('ingin menghitung luas / keliling (l/k)? ')
    if opsi == 'l':
        LEBAR, PANJANG = input_user()
        LUAS = hitung_luas(LEBAR, PANJANG)
        display('luas',LUAS)

    elif opsi == 'k':
        LEBAR, PANJANG = input_user()
        KELILING = hitung_keliling(LEBAR, PANJANG)
        display('keliling',KELILING)
        
    

    
    isContinue = input('apakah anda ingin melanjutkan? (y/n): ')
    if isContinue == 'n':
        break

print('PROGRAM SELESAI, TERIMA KASIH')