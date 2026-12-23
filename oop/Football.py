

class FootballTeam:
    def __init__(self,t_name: str, t_coach: str)-> None:

        self.team_name = t_name
        self.coach =  t_coach
        self.players = []

    def add_player(self,player_name: str,player_position: str,player_number: int,
    player_age: int,player_nationality: str,player_goals: int = 0)-> None:


        self.pName = player_name
        self.position = player_position
        self.number = player_number
        self.age = player_age
        self.nationality = player_nationality
        self.goals = player_goals

        player = {
            'name' : self.pName,
            'position' : self.position,
            "number": self.number,
            "age":self.age,
            "nationality" : self.nationality ,
            'goals': self.goals
        }
        self.players.append(player)

    #მოთამაშის წაშლა - მოთამაშე უნდა წაიშალოს სიიდან სათამაშო ნომრის მიხედვით
    def delete_player(self, num: int)-> None:
        for player in self.players:
            if num == player["number"]:
                self.players.remove(player)
                break


    def goal_update(self, num: int,goal_num:int) -> None:
        for player in self.players:
            if num == player["number"]:
                player["goals"] += goal_num
                break

#4. კლუბის ინფორმაციის ჩვენება - გამოიტანეთ კლუბის სახელი, მწვრთნელის სახელი და მოთამაშეების სია
    def club_information(self)-> str:
        player_list = []
        for player in self.players:
            player_list.append(player['name'])

        return f"Team: {self.team_name}\nCoach: {self.coach}\nPlayers: {player_list}"

    def player_info(self, num: int) -> dict | None:
        for player in self.players:
            if num == player["number"]:
                return player
        return None











