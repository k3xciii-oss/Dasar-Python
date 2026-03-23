## MEMBACA FILE EKSTERNAL

print(3*'=','Membaca file txt ', 3*'=')
file = open('data.txt',mode='r')

print(f'status read :{file.readable()}')
print(f'status read :{file.writable()}')


## Baca seluruh file
print(file.read())

## baca perbaris
#print(file.readline(),end='')
#print(file.readline(),end='')

## BACA SEMUA BARIS SEBAGAI LIST
#print(file.readlines())

print(f'Apakah file sudah di close : {file.closed}')

file.close()
print(f'Apakah file sudah di close : {file.closed}')
## Teknik membuka file di python
print(3*'=','Membaca file txt dengan with ', 3*'=')

with open('data.txt',mode='r') as file:
    content = file.readline()
    print(content,end='')
    print(f'Apakah file sudah di close : {file.closed}')

print(f'Apakah file sudah di close : {file.closed}')