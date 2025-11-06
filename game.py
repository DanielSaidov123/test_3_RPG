from core.player import Player
from core.orc import Orc
from core.goblin import Goblin
import random
class Game:
    def start(self):
        print("start")
        return self.menu_show()

    def menu_show(self):
        x=input("Fight or escape")
        return x
    def player_create(self):
        pl1=Player("name")
        return pl1
    
    def monster_random_choose(self):
        m1=Orc("ddd")
        m2=Goblin("ssss")
        return random.choice([m1,m2])
    
    def battle(self,monster  ,player:Player ):
        
        if self.start()=="Fight":
            x=1
            player1=random.randint(0,6)
            monster2=random.randint(0,6)
            if player1>=monster2:
                turn = player
            else:
                turn = monster

            while True:
                    if turn==player:
                        turn.attack(monster)
                        if monster.hp<=0:
                            print("Player win")
                            break
                        turn.speak()
                        turn=monster
                        turn.speak()
                    else:
                        monster.attack(player)
                        if player.hp<=0:
                            print("monst win")
                            break
                        turn.speak()
                        turn=player
                        turn.speak()
                    print(f"end round {x}")
                    print()
                    x+=1
                    
        else:
            print("exit")

                    
                
                



    