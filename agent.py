import random
import math

class Agent:

    def __init__(self, id, team):

        self.id = id

        self.team = team

        if team == "blue":
            self.x = random.randint(50, 250)
        else:
            self.x = random.randint(550, 750)

        self.y = random.randint(50, 550)

        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)

        self.health = 100

        self.attack = 5

        self.range = 80

        self.speed = 2.5

        self.role = random.choice([
            "scout",
            "attacker",
            "defender"
        ])

        self.rank = "soldier"

        self.squad = random.randint(1, 3)

        self.influence = 0

    def distance(self, other):

        return math.sqrt(
            (self.x - other.x) ** 2 +
            (self.y - other.y) ** 2
        )

    def avoid_obstacles(self, obstacles):

        for obstacle in obstacles:

            nearest_x = max(
                obstacle["x"],
                min(
                    self.x,
                    obstacle["x"] +
                    obstacle["width"]
                )
            )

            nearest_y = max(
                obstacle["y"],
                min(
                    self.y,
                    obstacle["y"] +
                    obstacle["height"]
                )
            )

            dx = self.x - nearest_x
            dy = self.y - nearest_y

            dist = math.sqrt(
                dx*dx + dy*dy
            )

            if dist < 60:

                if dist > 0:

                    dx /= dist
                    dy /= dist

                self.vx += dx * 0.8
                self.vy += dy * 0.8

    def move(self):

        self.x += self.vx
        self.y += self.vy

        self.x = max(
            0,
            min(800, self.x)
        )

        self.y = max(
            0,
            min(600, self.y)
        )