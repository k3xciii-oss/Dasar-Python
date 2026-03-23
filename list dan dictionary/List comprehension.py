import os
os.system('cls')


# ini dimana kita membuat kodenya
def cek_sum(x, y, z, n):

    new_list = [[i,j,k] for i in range (x + 1) for j in range (y + 1) for k in range(z + 1) if i + j + k != n]     
    print(new_list)   

#kita mendapatkan data

if __name__ == '__main__':
    x = int(input('masukkan nilai x: '))
    y = int(input('masukkan nilai y: '))
    z = int(input('masukkan nilai z: '))
    n = int(input('masukkan nilai n: '))
    
    
    cek_sum(x,y,z,n)
