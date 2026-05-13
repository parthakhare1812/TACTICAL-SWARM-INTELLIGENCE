import random

def determine_strategy(
    team,
    enemy_team,
    owned_zones,
    enemy_zones
):

    if len(team) < len(enemy_team) * 0.5:

        return "RETREAT"

    if owned_zones < enemy_zones:

        return "AGGRESSIVE"

    if owned_zones > enemy_zones:

        return "DEFENSIVE"

    strategies = [

        "FLANK",

        "CONTROL",

        "RECON"
    ]

    return random.choice(
        strategies
    )