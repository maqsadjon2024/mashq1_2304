class Light:
    def __init__(self, state):
        self.state = state

    def status(self):
        if self.state:
            return "Chiroq yoniq"
        else:
            return "Chiroq o‘chiq"


l1 = Light(True)
print(l1.status())

l2 = Light(False)
print(l2.status())

class Door:
    def __int__(self, is_open):
        self.is_open = is_open

    def check(self):
        if self.is_open:
            return "Eshik ochiq"
        else:
            return "Eshik yopiq"

m1 = Door()
print(m1.check())

m2 = Door()
print(m2.check())

class GamePlayer:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def result(self):
        if self.score > 50:
            print(f"{self.name} yutdi")
        else:
            print(f"{self.name} yutqazdi")


player1 = GamePlayer("Ali", 60)
player1.result()

player2 = GamePlayer("Ali", 40)
player2.result()

class Temperature:
    def __init__(self, degree):
        self.degree = degree

    def check_weather(self):
        if self.degree == 25:
            return "Issiq"
        else:
            return "Sovuq"


t = Temperature(25)
print(t.check_weather())

class Password:
    def __init__(self, password):
        self.password = password

    def check(self):
        if len(self.password) < 6:
            return "Zaif parol"
        else:
            return "Kuchli parol"



p = Password("12345")
print(p.check()) 

p2 = Password("1234567")
print(p2.check()) 
