import datetime
import os
import sys
import string
import random

#template

mahasiswa_template = {
    'nama':'nama',
    'nim':'0000000',
    'sks_lulus':'0',
    'lahir':datetime.datetime(1111,1,11)
}
data_mahasiswa = {}

while True:
    os.system('cls')
    print(f'{'SELAMAT DATANG':^20}')
    print(f'{'DATA MAHASISWA':^20}')

    mahasiswa = dict.fromkeys(mahasiswa_template.keys())
    mahasiswa['nama'] = input('Nama siswa: ')
    mahasiswa['nim'] = input('NIM siswa: ')
    mahasiswa['sks_lulus'] = int(input('SKS lulus: '))
    TAHUN_LAHIR = int(input('Tahun lahir (YYYY): '))
    BULAN_LAHIR = int(input('Bulan lahir (1-12): '))
    if BULAN_LAHIR > 12:
        print('bulan lahir melebihi batas')
        sys.exit()
    TANGGAL_LAHIR = int(input('tanggal lahir (1-31): '))
    if TANGGAL_LAHIR > 31:
        print('Tanggal lahir melebihi batas')
        sys.exit()

    mahasiswa['lahir'] = datetime.datetime(TAHUN_LAHIR,BULAN_LAHIR,TANGGAL_LAHIR)
    

    KEY = ''.join((random.choice(string.ascii_letters)for i in range (6)))

    data_mahasiswa.update({KEY:mahasiswa})

    print(f'{'KEY':<17} {'Nama':<17} {'SKS':<10} {'Lahir':<10}')
    print('='*65)

    for mahasiswa in data_mahasiswa:
        KEY = mahasiswa
        NAMA = data_mahasiswa[KEY]['nama']
        NIM = data_mahasiswa[KEY]['nim']
        SKS = data_mahasiswa[KEY]['sks_lulus']
        #BEASISWA = data_mahasiswa[KEY]['beasiswa']
        LAHIR = data_mahasiswa[KEY]['lahir'].strftime("%x")

    
        print(f'{KEY:<17} {NAMA:<17} {SKS:<10}  {LAHIR:<10}')
    
    print('\n')
    is_done = input('Mau lanjut (y/n)? ')
    if is_done=='n':
       break

print('akhir dari program')