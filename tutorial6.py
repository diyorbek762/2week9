from dataclasses import dataclass, field

@dataclass(frozen=True, order=True)
class Transaction:
    amount: int
    sender: str
    reciever:str
    category: str

@dataclass
class Tracker:
    owner: str
    transactions: list[Transaction] = field(default_factory=list)
    balance: int = field(init=False)
    def __post_init__(self):
        self.balance = 0
        for transaction in self.transactions:
            self.update_balance(transaction)

    def update_balance(self, transaction):
            if self.owner == transaction.sender:
                self.balance -= transaction.amount
            elif self.owner == transaction.reciever:
                self.balance += transaction.amount
    def record(self, transaction: Transaction):
        self.transactions.append(transaction)
        self.update_balance(transaction)

    def filter_by(self, category: str) -> list[Transaction]:
        tr_lst = [t for t in self.transactions if t.category == category]
        return tr_lst
    
    def summary(self) -> dict[str, int]:
        category_dict = {}
        for t in self.transactions:
            if self.owner == t.sender:
                if t.category not in category_dict:
                    category_dict[t.category] = -t.amount
                else:
                    category_dict[t.category] -= t.amount
            elif self.owner == t.reciever:
                if t.category not in category_dict:
                    category_dict[t.category] = t.amount
                else:
                    category_dict[t.category] += t.amount
        return category_dict
    
    def top_partners(self, n: int) -> list[tuple[str, int]]:
        overall_tr_amount_each = {}
        for t in self.transactions:
            if self.owner != t.sender:
                if t.sender not in overall_tr_amount_each:
                    overall_tr_amount_each[t.sender] = t.amount
                else:
                    overall_tr_amount_each[t.sender] += t.amount
            if self.owner != t.reciever:
                if t.reciever not in overall_tr_amount_each:
                    overall_tr_amount_each[t.reciever] = t.amount
                else:
                    overall_tr_amount_each[t.reciever] += t.amount
        sorted_list = list(overall_tr_amount_each.items())
        sorted_list.sort( key=lambda item: -item[1])
        return sorted_list[:n]
    
t1 = Transaction(5000, "Gurney", "Duncan", "spice")
t2 = Transaction(3000, "Duncan", "Stilgar", "weapons")
t3 = Transaction(2000, "Chani", "Duncan", "spice")
t4 = Transaction(1000, "Duncan", "Gurney", "supplies")

print(sorted([t3, t1, t4, t2]))

tracker = Tracker("Duncan")
tracker.record(t1)
tracker.record(t2)
tracker.record(t3)
tracker.record(t4)
print(tracker.balance)
print(tracker.filter_by("spice"))
print(tracker.summary())
print(tracker.top_partners(2))

         

