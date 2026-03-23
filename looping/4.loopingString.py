kalimat = 'aku mau pergi ke sekolah'
vokal = 'aeiouAEIOU'
jumlah_vokal = 0
jumlah_konsonan = 0

for huruf in kalimat:       # setiap huruf yang ada di kalimat 
    if huruf in vokal:
        jumlah_vokal += 1
        jumlah_konsonan = len(kalimat) - jumlah_vokal
    
    
print('Jumlah vokal =',jumlah_vokal)    
print('Jumlah konsonan =',jumlah_konsonan)