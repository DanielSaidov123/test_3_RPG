import random
class Player:
    def __init__(self,name:str):
        self.name=name
        self.profession=random.choice(["cure","fighter"])
        if self.profession=="cure":
            self.hp=60
        elif self.profession=="fighter":
            self.hp=50
        self.speed=random.randint(5,10)
        if self.profession=="fighter":
            self.power=random.randint(5,10) +2
        else:
            self.power=random.randint(5,10)
        self.rating_armor=random.randint(5,15)
        self.profession=random.choice(["cure","fighter"])

    def speak(self):
        print(f"name: {self.name} hp: {self.hp},speed: {self.speed}, rating_armor: {self.rating_armor},profession: {self.profession }, power: {self.power}, ")

    def attack(self,monster:Player):
        x=random.randint(1,20)
        x+=self.speed
        if x>=monster.rating_armor:
            x=random.randint(1,6)
            x+=self.power
            monster.hp-=x
        
        
