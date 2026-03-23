# 1. Mode write, dia akan membuat file baru jika tidak ada,
# lalu akan menimpa atau overwrite

with open('data_1.txt','w',encoding='utf-8') as file:
    file.write('Dimas asat')

with open('data_1.txt','w',encoding='utf-8') as file:
    file.write('Kevin maul')

# 2. mode appeand
with open('data_2.txt','w',encoding='utf-8') as file:
    file.write('arfah\n')

with open('data_2.txt','a',encoding='utf-8') as file:
    file.write('najwa\n')

with open('data_2.txt','a',encoding='utf-8') as file:
    file.write('Ucok\n')

with open('data_2.txt','a',encoding='utf-8') as file:
    file.write('Tambah lagi dengan appeand\n')


# 3. Mode r+

with open('data_3.txt','w',encoding='utf-8') as file:
    file.write('data ke 3 \n')

with open('data_3.txt','r+',encoding='utf-8')as file:
    file.write('Baris-1\n')
    file.write('Baris-2\n')
    file.write('Baris-3\n')

with open('data_3.txt','r+',encoding='utf-8')as file:
    data = file.read()
    print(data)

with open('data_3.txt','r+',encoding='utf-8')as file:
    file.write('Otong') # menimpa isi text sesuai degan panjang data
