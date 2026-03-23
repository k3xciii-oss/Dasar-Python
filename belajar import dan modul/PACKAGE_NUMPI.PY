import numpy as np

vector_a = np.array([2,3,4,5,7])

print('Vector A =',vector_a)
print('Vector pangkat 2',vector_a**2)
print('Vector kali 5',vector_a*5)

matrix_b = np.array([(1,2),(3,4)])
print('Matrix b =\n',matrix_b)
print('Matrix^2 b =\n',matrix_b**2)

zeros_c = np.zeros([2,2])
print('Zeros C = \n',zeros_c)

ones_d = np.ones([2,2])
print('Zeros D = \n',ones_d)

jumlah = matrix_b + matrix_b**2 + ones_d
print('Jumlah =\n',jumlah)