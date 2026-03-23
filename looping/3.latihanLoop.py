# Bikin segitiga pakai for

sisi = 10

for i in range(sisi):
    print('+' * i)
    
# Bikin segitiga pakai while

i = 1

while i < sisi:
    print('+' * i)
    i += 1
    
# versi segitiga sama kaki

count =1
spasi = int(sisi/2)

while True:
    if (count%2):       # jika count bilangan ganjil
        print(' ' * spasi, '+' * count)
        spasi -= 1
        count += 1
    else:
        count += 1
    
    if count > sisi:
        break