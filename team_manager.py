from agent import Agent

def create_teams():

    blue_team = [
        Agent(i, "blue")
        for i in range(15)
    ]

    red_team = [
        Agent(i + 100, "red")
        for i in range(15)
    ]

    blue_team[0].rank = "commander"
    red_team[0].rank = "commander"

    blue_team[0].health = 250
    red_team[0].health = 250

    blue_team[0].speed = 3
    red_team[0].speed = 3

    return blue_team, red_team