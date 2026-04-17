from dataclasses import dataclass, field
@dataclass
class Bounty:
    reward: int
    target: str
    danger: int

@dataclass
class Hunter:
    name: str
    completed: list[Bounty] = field(default_factory = list)
    total_earnings: int = field(init=False)

    def __post_init__(self):
        self.helper()
    def helper(self):
        self.total_earnings = sum(bounty.reward for bounty in self.completed)
    def take_bounty(self, bounty: Bounty):
        self.completed.append(bounty)
        self.helper() 
    def best_catch(self) -> Bounty:
        # highest_valued = None
        # highest_value = 0
        # for bounty in self.comppleted:
        #     if bounty.reward > highest_value:
        #         highest_valued = bounty
        # return highest_valued
        return sorted(self.completed)[-1]
    def resume(self) -> str:
        
