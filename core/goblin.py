from .player import Player
import random

class Goblin(Player):
    def __init__(self, name:str):
        super().__init__(name)
        self.hp=20
        self.type="goblin"
        self.speed=random.randint(5,10)
        self.power=random.randint(5,10)
        self.armor_armor=1
        self.weapon=random.choice(["knife","sword","ax"])


    def speak(self):
        self.power=random.randint(5,10)
        print(f"name: {self.name} hp: {self.hp},type: {self.type}, speed: {self.speed},power: {self.power}, armor_armor: {self.armor_armor} : weapon: {self.weapon} ")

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
        
        