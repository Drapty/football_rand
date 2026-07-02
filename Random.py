import random
import League_board
import json
import requests

headers={"X-Auth-Token": "b81b5c192063494ba701ccd14cec9f84"}


League_names = ["Premier League", "La Liga", "Serie A", "Bundesliga", "Ligue 1"]

class random:

    name_league=random.choice(League_names)
    League = League_board.League(name_league)

    print(f"Randomly selected league: {name_league}")

    League.display_name()
    
    for league in League_names:
        print(f"{league} in leagues")
        if league==name_league:
            print(f"{league} is the selected league.")
            try:
                with open('json.json', 'r') as file:
                    data = json.load(file)
                    for i in range(len(data['leagues'])):
                       
                        if league == data['leagues'][i]['name']:
                            print(f"Found league: {league}")

                            index=0
                            """
                                for num in range(len(data['leagues'][i]['teams'])):
                                    if team != data['leagues'][i]['teams'][num]:
                            """
                            teams=[]
                            matches=[]
                            teams_list=[]

                            for team in data['leagues'][i]['teams']:
                                ###League.add_team(team)

                                teams_list.append(League_board.Team(team))

                                teams.append(team)
                            
                            League.get_teams()


                            ### Round robin algorithm for matchdays
                            if len(teams) % 2:
                                teams.append(None)

                            n=len(teams)

                            for round_num in range(n-1):
                                print(f"Matchday {round_num+1}\n")

                                for j in range(n//2):
                                    home=teams[j]
                                    away=teams[n-1-j]

                                    if home is not None and away is not None:
                                        score1=random.randint(0,7)
                                        score2=random.randint(0,7)
                                        print(f"{home} {score1}-{score2} {away}")
                                        
                                        if score1>score2:  ### home team wins
                                            for k in range(len(teams_list)):
                                                if teams_list[k].team_name==home:
                                                    print(f"Echipa castigatoare: {teams_list[k].team_name}")
                                                    teams_list[k].points+=3
                                                    teams_list[k].goals_scored+=score1
                                                    teams_list[k].wins+=1
                                                    teams_list[k].matches+=1
                                                    teams_list[k].goals_conceded+=score2

                                            for team_temp in teams_list: ### away team losses
                                                if team_temp.team_name==away:
                                                    team_temp.losses+=1
                                                    team_temp.goals_conceded+=score1
                                                    team_temp.matches+=1
                                                    team_temp.goals_scored+=score2

                                                    
                                        elif score2>score1:       #### away team wins
                                            for k in range(len(teams_list)):
                                                if teams_list[k].team_name==away:
                                                    ###print(f"Echipa castigatoare: {teams_list[k].team_name}")
                                                    teams_list[k].points+=3
                                                    teams_list[k].goals_scored+=score2
                                                    teams_list[k].wins+=1
                                                    teams_list[k].matches+=1
                                                    teams_list[k].goals_conceded+=score1

                                            for team_temp in teams_list: ### home team loses
                                                if team_temp.team_name==home:
                                                    team_temp.losses+=1
                                                    team_temp.goals_conceded+=score2
                                                    team_temp.matches+=1
                                                    team_temp.goals_scored+=score1
                                        else:
                                            #### teams make a draw
                                            for k in range(len(teams_list)):
                                                if teams_list[k].team_name== home:
                                                    teams_list[k].points+=1
                                                    teams_list[k].goals_scored+=score1
                                                    teams_list[k].draws+=1
                                                    teams_list[k].goals_conceded+=score2
                                                    teams_list[k].matches+=1

                                            for team_temp in teams_list:
                                                if team_temp.team_name==away:
                                                    team_temp.points+=1
                                                    team_temp.goals_scored+=score2
                                                    team_temp.draws+=1
                                                    team_temp.goals_conceded+=score1   
                                                    team_temp.matches+=1


                                        ###League_board.Team(home)
                                
                                print("\n")
                                teams=[teams[0]] + [teams[-1]] + teams[1:-1]
                            print("\n")

                                    

                            """ data not enough for players, so i commented it out
                                for player in data['leagues'][i]['teams']['player']:
                                    print(f"player: {player}\n")

                            """
                            
                            


                break
                                        
            except FileNotFoundError:
                print("File not found.")
            except json.JSONDecodeError:
                print("Error decoding JSON.")


    League.display_leaderboard()
    ###print(teams_list)
    teams_list.sort(key=lambda x: (x.points, x.goals_scored - x.goals_conceded), reverse=True)

    for place,team in enumerate(teams_list,start=1):
        print(f"{place}, {team.team_name} - Points: {team.points} - Games won: {team.wins} - Games drawn: {team.draws} - Games lost: {team.losses} - Goals scored: {team.goals_scored} - Goals conceded: {team.goals_conceded} - Matches played: {team.matches}")

    




    
