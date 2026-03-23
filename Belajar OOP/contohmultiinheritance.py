class Team:
    def setTeam(self,team):
        self.team = team

    def showTeam(self):
        print(self.team)

class Tipe_hero:
    def setTipe(self,tipe):
        self.tipe = tipe

    def showTipe(self):
        print(self.tipe)



class Hero(Team,Tipe_hero):
    def __init__(self,name,health):
        self.name = name
        self.health = health


ucup = Hero('ucup',100)
ucup.setTeam('merah')
ucup.setTipe('culik')
ucup.showTeam()
ucup.showTipe()