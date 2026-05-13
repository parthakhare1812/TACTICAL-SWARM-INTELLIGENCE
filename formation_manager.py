def apply_formations(team, formation):

    if formation == "line":

        for i, agent in enumerate(team):

            target_y = 100 + i * 25

            if agent.team == "blue":
                target_x = 200
            else:
                target_x = 600

            agent.vx += (
                target_x - agent.x
            ) * 0.002

            agent.vy += (
                target_y - agent.y
            ) * 0.002

    elif formation == "circle":

        import math

        cx = 200 if team[0].team == "blue" else 600
        cy = 300

        radius = 120

        for i, agent in enumerate(team):

            angle = (
                2 * math.pi / len(team)
            ) * i

            tx = cx + radius * math.cos(angle)
            ty = cy + radius * math.sin(angle)

            agent.vx += (
                tx - agent.x
            ) * 0.002

            agent.vy += (
                ty - agent.y
            ) * 0.002