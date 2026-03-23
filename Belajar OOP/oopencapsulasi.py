class Hero:
    def __init__(self,name,health,attackPower):
        self.__name = name
        self.__health = health
        self.attPower = attackPower
    # gather
    def getName(self):
        return self.__name
    def getHealth(self):
        return self.__health
    # scatter
    
    def diserang(self,serangPower):
        self.__health -= serangPower

    def setAttPower(self,nilaiBaru):
        self.__attPower = nilaiBaru

# awal dari game
pharsa = Hero('Pharsa',100,20)

# game berjalan

print(pharsa.getName())
print(pharsa.getHealth())
pharsa.diserang(10)
print(pharsa.getHealth())