import datetime

data_waktu = datetime.datetime.now()
print('Waktu sekarang',data_waktu)
print('Tahun sekarang :',data_waktu.year)
print('Hari ini :',data_waktu.strftime('%A'))

from collections import Counter

data = ['a','b','c','c','e','a','b']
data_count = Counter(data)

print('Ini adalah count ',data_count)
print('jumlah huruf a = ',data_count['a'])

import io

file = io.open('file_text.txt','r')
print(file.read())