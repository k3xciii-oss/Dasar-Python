class Hero:

    def __init__(self,name,health):
        self.name = name
        self.health = health

    def showInfo(self):
        print('ini showinfo di class hero')
        print('{} health: {}'.format(self.name,self.health))

class Hero_inteligent(Hero):
    def __init__(self,name):
        super().__init__(name,100)

    # override
    def showInfo(self):
        print('ini showinfo di class hero_inteligent')
        print('{} \n\tTipe: inteligent, \n\thealth: {}'.format(self.name,self.health))

class Hero_strength(Hero):
    def __init__(self,name):
        super().__init__(name,200)

lina = Hero_inteligent('lina')
axe = Hero_strength('axe')

axe.showInfo()
