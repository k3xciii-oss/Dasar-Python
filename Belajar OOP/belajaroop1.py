class Hero:  # Template
    #class variable
    jumlah = 0

    def __init__(self, inputName, inputPower,inputHealth, inputArmor):
        # instance variable
        
        self.name = inputName
        self.health = inputHealth
        self.power = inputPower
        self.armor = inputArmor
        Hero.jumlah += 1
        print('Membuat Hero  dengan nama ',inputName)


hero1 = Hero('Sniper',200,80,4)
print(Hero.jumlah)
hero2 = Hero('Sven',230,95,4)
print(Hero.jumlah)
hero3 = Hero('Crystal Maiden',1500,50,1)
print(Hero.jumlah)
