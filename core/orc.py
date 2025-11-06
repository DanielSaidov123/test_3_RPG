from .player import Player
import random

class Orc(Player):
    def __init__(self, name:str):
        super().__init__(name)
        self.hp=50
        self.type="orc"
        self.speed=random.randint(0,5)
        self.power=random.randint(10,15)
        self.rating_armor=random.randint(2,8)
        self.weapon=random.choice(["knife","sword","ax"])


    def speak(self):
        print(f"name: {self.name} hp: {self.hp},speed: {self.speed} weapon: {self.weapon}, type: {self.type},rating_armor: {self.rating_armor}, power: {self.power} ")

    def attack(self,player:Player):
        x=random.randint(1,20)
        x+=self.speed
        if x>player.rating_armor:
            x=random.randint(1,6)
            x+=self.power
            if self.weapon=="knife":
                player.hp-=0.5*x
            if self.weapon=="sword":
                player.hp-=x
            if self.weapon=="ax":
                player.hp-=1.5*x





 