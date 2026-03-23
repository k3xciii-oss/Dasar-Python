import datetime

mahasiswa = {

    'nama':'kevin maulana',
    'nim':'23457457',
    'sks_lulus':123,
    'beasiswa':False,
    'lahir':datetime.datetime(2010,4,14)

}

print(mahasiswa)

mahasiswa1 = {

    'nama':'dimas satria',
    'nim':'32446448',
    'sks_lulus':145,
    'beasiswa':False,
    'lahir':datetime.datetime(2006,4,10)

}

print(mahasiswa1)

mahasiswa2 = {

    'nama':'najwa arafah',
    'nim':'245657766',
    'sks_lulus':123,
    'beasiswa':False,
    'lahir':datetime.datetime(2017,4,14)

}

print(mahasiswa2)

data_siswa = {

    'MAH001':mahasiswa,
    'MAH002':mahasiswa1,
    'MAH003':mahasiswa2,
}
print(f'{'KEY':<17} {'Nama':<17} {'SKS':<10} {'Beasiswa':<10} {'Lahir':<10}')
print('='*65)

for mahasiswa in data_siswa:
    KEY = mahasiswa
    NAMA = data_siswa[KEY]['nama']
    NIM = data_siswa[KEY]['nim']
    SKS = data_siswa[KEY]['sks_lulus']
    BEASISWA = data_siswa[KEY]['beasiswa']
    LAHIR = data_siswa[KEY]['lahir'].strftime('%x')
    
    print(f'{KEY:<17} {NAMA:<17} {SKS:<10} {BEASISWA:<10} {LAHIR:<10}')