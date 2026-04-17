from dataclasses import dataclass, field

@dataclass
class Member:
    name: str
    member_id: str
    sessions_attended: int = 0
    calories_burned: list[int] = field(default_factory=list)

    def log_session(self, calories: int):
        self.sessions_attended += 1
        self.calories_burned.append(calories)

    def avg_calories(self) -> float:
        if len(self.calories_burned) == 0:
            return 0.0
        return round(sum(self.calories_burned)/ len(self.calories_burned), 1)
    
@dataclass
class FitnessClass:
    class_name: str
    instructor: str
    capacity: int
    members: list[Member] = field(default_factory=list)
    enrolled: int = field(init=False)

    def __post_init__(self):
        self.update_enrolled()

    def update_enrolled(self):
        self.enrolled = len(self.members)
    
    def enroll(self, member: Member) -> bool:
        if len(self.members) < self.capacity:
            self.members.append(member)
            self.update_enrolled()
            return True
        return False
    
    def best_performer(self) -> str:
        member_with_highest = None
        highest_so_far = 0
        for member in  self.members:
            avg_cal = member.avg_calories()
            if avg_cal > highest_so_far:
                highest_so_far = avg_cal
                member_with_highest = member
        if member_with_highest:
            return member_with_highest.name
        return "No data"
    
    def class_stats(self) -> str:
        output = [f"{self.class_name} ({self.instructor}):"]
        for member in self.members:
            output.append(f"  {member.name} - {member.sessions_attended} sessions, avg {member.avg_calories()} cal")
        output.append(f"Enrolled: {len(self.members)}/{self.capacity}")
        return "\n".join(output)


m1 = Member("Alice", "M001")
m2 = Member("Bob", "M002")
m3 = Member("Charlie", "M003")

m1.log_session(350)
m1.log_session(420)
m1.log_session(380)
m2.log_session(500)
m2.log_session(450)
m3.log_session(300)

fc = FitnessClass("HIIT", "Coach Dana", 3)
print(fc.enroll(m1))
print(fc.enroll(m2))
print(fc.enroll(m3))
print(fc.enroll(Member("Dave", "M004")))
print(fc.enrolled)
print(fc.best_performer())
print(fc.class_stats())
   