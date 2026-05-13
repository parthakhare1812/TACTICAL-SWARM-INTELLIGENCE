def process_combat(team1, team2):

    attacks = []

    for attacker in team1:

        for target in team2:

            dist = attacker.distance(target)

            if dist < attacker.range:

                target.health -= attacker.attack

                attacks.append({
                    "x1": attacker.x,
                    "y1": attacker.y,
                    "x2": target.x,
                    "y2": target.y,
                    "team": attacker.team
                })

                break

    return attacks