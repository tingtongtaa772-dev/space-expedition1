import random
from typing import Dict, Iterator, List
from resources import RESOURCE_CATALOG, Resource, create_resource
from ships import SpaceShip

PLANET_TEMPLATES: List[Dict[str, str | int]] = [
    {"name": "Mars Prime", "planet_type": "Desert", "danger": 10, "research_points": 15},
    {"name": "Ice World", "planet_type": "Ice", "danger": 15, "research_points": 25},
    {"name": "Volcanus", "planet_type": "Volcanic", "danger": 30, "research_points": 40},
    {"name": "Green Nova", "planet_type": "Forest", "danger": 5, "research_points": 10},
    {"name": "Crystal Moon", "planet_type": "Crystal", "danger": 20, "research_points": 35},
    {"name": "Dark Planet", "planet_type": "Unknown", "danger": 40, "research_points": 60},
]


class Planet:
    def __init__(self, name: str, planet_type: str, danger: int, research_points: int) -> None:
        self.name = name
        self.planet_type = planet_type
        self.danger = danger
        self.research_points = research_points
        self.explored: bool = False

    def explore(self, ship: SpaceShip) -> Dict[str, object]:
        if self.explored:
            print(f"Planet '{self.name}' has already been explored.")
            return {"success": False, "reason": "already_explored"}

        if not ship.is_operational():
            print(f"[{ship.name}] Ship is destroyed. Exploration is impossible.")
            return {"success": False, "reason": "ship_destroyed"}

        self.explored = True

        damage = random.randint(0, self.danger)
        ship.take_damage(damage)

        if not ship.is_operational():
            print(f"[{ship.name}] Ship was destroyed while exploring {self.name}!")
            return {
                "success": False,
                "reason": "ship_destroyed",
                "damage": damage,
                "points_earned": 0,
                "resources_collected": [],
            }

        ship.science_points += self.research_points

        res_gen = resource_generator()
        found_count = random.randint(1, 3)
        collected: List[Resource] = []

        for _ in range(found_count):
            resource = next(res_gen)
            if ship.cargo.add_resource(resource):
                collected.append(resource)

        return {
            "success": True,
            "damage": damage,
            "points_earned": self.research_points,
            "resources_collected": collected,
        }

    def __str__(self) -> str:
        status = "Explored" if self.explored else "Unexplored"
        return (
            f"Planet {self.name} [Type: {self.planet_type}] | "
            f"Danger: {self.danger} | Research points: {self.research_points} | Status: {status}"
        )

    def __repr__(self) -> str:
        return (
            f"Planet(name={self.name!r}, planet_type={self.planet_type!r}, "
            f"danger={self.danger}, research_points={self.research_points})"
        )


def planet_generator() -> Iterator[Planet]:
    while True:
        template = random.choice(PLANET_TEMPLATES)
        yield Planet(
            name=str(template["name"]),
            planet_type=str(template["planet_type"]),
            danger=int(template["danger"]),
            research_points=int(template["research_points"]),
        )


def resource_generator() -> Iterator[Resource]:
    resource_names = list(RESOURCE_CATALOG.keys())
    while True:
        chosen_name = random.choice(resource_names)
        yield create_resource(chosen_name)
