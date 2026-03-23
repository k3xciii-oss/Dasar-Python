class Hero:

    # class variable
    jumlah = 0
    _privateJumlah = 0

    def __init__(self,name,health):
        self.name = name
        self.health = health

        # variable insace private
        self.__private = 'private'
        # variable instacee protected
        self._protected = 'protected'

kurcup = Hero("Kurcup",100)

print(kurcup.__dict__)
print(Hero.__dict__)
print(Hero._privateJumlah)
