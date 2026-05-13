from team_manager import create_teams
from tactical_ai import update_ai
from combat_system import process_combat
from formation_manager import apply_formations

from battlefield import (
    zones,
    obstacles
)

from strategy_engine import (
    determine_strategy
)

import math


class SwarmEngine:

    def __init__(self):

        self.blue_team, self.red_team = create_teams()

        self.blue_formation = "circle"
        self.red_formation = "line"

        self.attacks = []

        self.zones = zones

        self.obstacles = obstacles

        self.blue_score = 0

        self.red_score = 0

        self.blue_strategy = "CONTROL"

        self.red_strategy = "CONTROL"

    def update_zone_control(self):

        for zone in self.zones:

            blue_count = 0
            red_count = 0

            for agent in self.blue_team:

                dist = math.sqrt(
                    (agent.x - zone["x"])**2 +
                    (agent.y - zone["y"])**2
                )

                if dist < zone["radius"]:

                    blue_count += 1

            for agent in self.red_team:

                dist = math.sqrt(
                    (agent.x - zone["x"])**2 +
                    (agent.y - zone["y"])**2
                )

                if dist < zone["radius"]:

                    red_count += 1

            if blue_count > red_count:

                zone["progress"] += 1

            elif red_count > blue_count:

                zone["progress"] -= 1

            zone["progress"] = max(
                -100,
                min(100, zone["progress"])
            )

            if zone["progress"] >= 100:

                zone["owner"] = "blue"

            elif zone["progress"] <= -100:

                zone["owner"] = "red"

            elif abs(zone["progress"]) < 20:

                zone["owner"] = "neutral"

    def update_scores(self):

        self.blue_score = 0
        self.red_score = 0

        for zone in self.zones:

            if zone["owner"] == "blue":

                self.blue_score += 1

            elif zone["owner"] == "red":

                self.red_score += 1

    def update_strategies(self):

        self.blue_strategy = determine_strategy(
            self.blue_team,
            self.red_team,
            self.blue_score,
            self.red_score
        )

        self.red_strategy = determine_strategy(
            self.red_team,
            self.blue_team,
            self.red_score,
            self.blue_score
        )

    def remove_dead_agents(self):

        self.blue_team = [

            a for a in self.blue_team

            if a.health > 0
        ]

        self.red_team = [

            a for a in self.red_team

            if a.health > 0
        ]

    def ensure_commanders_exist(self):

        blue_commanders = [

            a for a in self.blue_team

            if a.rank == "commander"
        ]

        red_commanders = [

            a for a in self.red_team

            if a.rank == "commander"
        ]

        if len(blue_commanders) == 0 and len(self.blue_team) > 0:

            new_commander = self.blue_team[0]

            new_commander.rank = "commander"

            new_commander.health = 250

            new_commander.speed = 3.5

        if len(red_commanders) == 0 and len(self.red_team) > 0:

            new_commander = self.red_team[0]

            new_commander.rank = "commander"

            new_commander.health = 250

            new_commander.speed = 3.5

    def update(self):

        apply_formations(
            self.blue_team,
            self.blue_formation
        )

        apply_formations(
            self.red_team,
            self.red_formation
        )

        self.update_scores()

        self.update_strategies()

        for agent in self.blue_team:

            update_ai(
                agent,
                self.blue_team,
                self.red_team,
                self.zones,
                self.obstacles,
                self.blue_strategy
            )

            agent.move()

        for agent in self.red_team:

            update_ai(
                agent,
                self.red_team,
                self.blue_team,
                self.zones,
                self.obstacles,
                self.red_strategy
            )

            agent.move()

        self.attacks = []

        self.attacks.extend(

            process_combat(
                self.blue_team,
                self.red_team
            )
        )

        self.attacks.extend(

            process_combat(
                self.red_team,
                self.blue_team
            )
        )

        self.remove_dead_agents()

        self.ensure_commanders_exist()

        self.update_zone_control()

    def get_state(self):

        agents = []

        for a in self.blue_team + self.red_team:

            agents.append({

                "id": a.id,

                "x": a.x,

                "y": a.y,

                "team": a.team,

                "health": a.health,

                "role": a.role,

                "rank": a.rank,

                "squad": a.squad,

                "influence": a.influence
            })

        return {

            "agents": agents,

            "attacks": self.attacks,

            "zones": self.zones,

            "obstacles": self.obstacles,

            "blue_count": len(
                self.blue_team
            ),

            "red_count": len(
                self.red_team
            ),

            "blue_score": self.blue_score,

            "red_score": self.red_score,

            "blue_strategy": self.blue_strategy,

            "red_strategy": self.red_strategy
        }