
class League:
    def __init__(self, name):
        self.name = name
        self.teams = []
        
    def display_name(self):
        print(f"League Name: {self.name}")


    def display_leaderboard(self):
        print(f"Leaderboard for {self.name}:")

        for team in self.teams:
            print(f"{team} - Points:")

    def get_league(self):
        return self.name

    def get_teams(self):
        for team in self.teams:
            print(f"echipa: {team}")

    def add_team(self,team):
        self.teams.append(team)

class Team:
    def __init__(self, team_name):
        self.team_name = team_name
        self.players = []
        self.goals_scored = 0
        self.wins=0
        self.draws=0
        self.losses=0
        self.goals_conceded=0
        self.points=0
        self.goals_for=0
        self.goals_against=[]

        self.matches=0

        self.teams=[]


    def display_team(self):
        print(f"Team: {self.team_name}")
    
    def get_team(self):
        return self.team_name

    def set_team(self,name):
        self.team_name=name

    def add_team(self,team):
        self.teams.append(team)
        
    
    def sort_teams(self):
        self.teams.sort(key=lambda x: (x.points, x.goals_scored - x.goals_conceded), reverse=True)

        for place, team in enumerate(self.teams,start=1):
            print(f"{place}, {team.team_name} - Points: {team.points}")

    class Player:
        def __init__(self, name, position ,number):
            self.name = name
            self.position = position
            self.number = number
            self.goals_scored = 0
            self.assists = 0

        def display_player(self):
            print(f"Player: {self.name}, Position: {self.position}, Number: {self.number}")

        def get_goals(self):
            print(f" {self.name} has scored {self.goals} so far")

        def get_assists(self):
            print(f"{self.name} has assisted {self.assists} times so far")

class Match:
    def __init__(self, team1, team2, goals_team1=0, goals_team2=0):
        self.team1 = team1
        self.team2 = team2
        self.goals_team1 = goals_team1
        self.goals_team2 = goals_team2       