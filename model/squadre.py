from dataclasses import dataclass
@dataclass
class Squadre:
    id: int
    year: int
    team_code: str
    name:str
    salary: int

    def __str__(self):
        return f"{self.id} {self.year} {self.team_code} {self.name}"

    def __hash__(self):
         return hash(self.id)