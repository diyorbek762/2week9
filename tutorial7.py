from abc import ABC, abstractmethod
from dataclasses import dataclass, field

class Fighter(ABC):
    name: str
    base_attack: int
    base_defense: int
    power: int = field(init=False)

    @abstractmethod
    def special_bonus(self) -> int:
        pass

    def __post_init__(self):
        self.power = self.base_attack + self.base_defense + self.special_bonus()
@dataclass
class Warrior(Fighter):
    armor: int = 10
    # def __init__(self, name, base_attack, base_defense, armor: int=10):
    #     super().__init__(name, base_attack, base_defense)
    #     self.armor = armor
    def special_bonus(self):
        return self.armor * 2
@dataclass 
class Assassin(Fighter):
    stealth: int = 15
    def special_bonus(self):
        return self.stealth * 3
    
@dataclass
class Arena:
    name: str
    roster: list[Fighter] = field(default_factory = list)
    def register(self, fighter_to_reg: Fighter) -> bool:
        for fighter in self.roster:
            if fighter.name == fighter_to_reg:
                return False
            self.roster.append(fighter_to_reg)
        return True
    def match(self, name1: str, name2: str) -> str:
        fighter1 = None
        fighter2 = None
        for fighter in self.roster:
            if fighter.name == name1:
                fighter1 = fighter
        for fighter in self.roster:
            if fighter.name == name2:
                fighter2 = fighter
        winner = fighter1.name if fighter1.power > fighter2.power else fighter2.name
        return f"{fighter1.name} ({fighter1.power}) vs {fighter2.name} ({fighter2.power}) -> {winner} wins! "
            
        
w1 = Warrior("Duncan", 85, 70, 20)
w2 = Warrior("Stilgar", 78, 65)
a1 = Assassin("Feyd", 90, 50, 25)
a2 = Assassin("Thufir", 60, 80)

arena = Arena("Arrakeen Pit")
print(arena.register(w1))
print(arena.register(a1))
print(arena.register(w2))
print(arena.register(a2))
print(arena.register(Warrior("Duncan", 50, 50)))

print(arena.match("Duncan", "Feyd"))
print(arena.match("Stilgar", "Thufir"))

for line in arena.leaderboard():
    print(line)
