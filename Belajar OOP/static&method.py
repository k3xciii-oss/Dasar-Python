class Hero:
    # private class private
    __jumlah = 0

    def __init__(self,name):
        self.name = name
        Hero.__jumlah += 1

    # method ini hanya berlaku untuk objek
    def getJumlah(self):
        return Hero.__jumlah
    # method ini tidak berlaku untuk objek tapi berlaku untuk class 

    def getJumlah1():
        return Hero.__jumlah
    
    # method static (decorator) menempel ke objek dan class

    @staticmethod
    def getJumlah2():
        return Hero.__jumlah

    @classmethod
    def getJumlah3(cls):
        return cls.__jumlah


assasin = Hero('Assasin')
print(Hero.getJumlah2())
mage = Hero('Mage')
print(assasin.getJumlah2())
marksman = Hero('Marksman')
print(Hero.getJumlah3())