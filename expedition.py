from typing import Any, Dict, Iterator, List
from analytics import print_statistics
from decorators import log_action, timer
from planets import Planet, planet_generator
from ships import SpaceShip


class Expedition:
    def __init__(self, ship: SpaceShip) -> None:
        self.ship = ship
        self._planet_gen: Iterator[Planet] = planet_generator()
        self.current_planet: Planet | None = None
        self.planets_visited: int = 0
        self.planets_explored: int = 0
        self.events_log: List[Dict[str, Any]] = []

    @log_action
    def travel(self) -> bool:
        if not self.ship.is_operational():
            print("Ship is destroyed. Travel is impossible.")
            return False

        if self.ship.fuel < self.ship.fuel_cost:
            print(f"Not enough fuel! Required: {self.ship.fuel_cost}, available: {self.ship.fuel}.")
            return False

        self.ship.fuel -= self.ship.fuel_cost
        self.ship.special_available = True
        self.current_planet = next(self._planet_gen)
        self.planets_visited += 1

        print(f"Traveling to {self.current_planet.name}...")
        print(f"Fuel consumed: {self.ship.fuel_cost} | Remaining fuel: {self.ship.fuel}")
        print("Travel completed successfully.")

        self.events_log.append(
            {
                "action": "travel",
                "planet": self.current_planet.name,
                "fuel_left": self.ship.fuel,
            }
        )
        return True

    @timer
    @log_action
    def explore_planet(self) -> bool:
        if self.current_planet is None:
            print("You must travel to a planet before exploring!")
            return False

        if self.current_planet.explored:
            print(f"{self.current_planet.name} has already been explored!")
            return False

        print(f"Exploring {self.current_planet.name}...")
        hp_before = self.ship.hp
        result = self.current_planet.explore(self.ship)
        damage_taken = hp_before - self.ship.hp

        if result.get("reason") == "ship_destroyed" and not self.ship.is_operational():
            print(f"Danger level: {self.current_planet.danger} | Hull damage: {damage_taken}")
            print("CRITICAL FAILURE: Spaceship hull breached (HP = 0)!")
            self.events_log.append(
                {
                    "action": "explore_failed",
                    "planet": self.current_planet.name,
                    "damage": damage_taken,
                }
            )
            return False

        if result.get("success"):
            self.planets_explored += 1
            resources = result.get("resources_collected", [])
            res_names = ", ".join(r.name for r in resources) if resources else "None"
            points = result.get("points_earned", 0)

            print(f"Danger level: {self.current_planet.danger} | Hull damage: {damage_taken}")
            print(f"Resources found: {res_names}")
            print(f"Research points earned: {points}")

            self.events_log.append(
                {
                    "action": "explore",
                    "planet": self.current_planet.name,
                    "damage": damage_taken,
                    "points": points,
                    "resources": [r.name for r in resources],
                }
            )
            return True

        return False

    def show_status(self) -> None:
        print(
            f"HP: {self.ship.hp}/{self.ship.max_hp} | "
            f"Fuel: {self.ship.fuel}/{self.ship.max_fuel} | "
            f"Cargo: {self.ship.cargo.get_total_weight()}/{self.ship.capacity}"
        )
        planet_info = (
            f"{self.current_planet.name} ({'Explored' if self.current_planet.explored else 'Unexplored'})"
            if self.current_planet
            else "Deep Space (No planet)"
        )
        print(
            f"Location: {planet_info} | Science points: {self.ship.science_points} | "
            f"Special ready: {'Yes' if self.ship.special_available else 'No'}"
        )

    def show_cargo(self) -> None:
        self.ship.cargo.show_resources()

    def use_resource_menu(self) -> None:
        if not self.ship.cargo.items:
            print("Cargo hold is empty. Nothing to use.")
            return

        self.ship.cargo.show_resources()
        choice = input("Enter resource name to use (Fuel Cell / Repair Kit) or 'cancel': ").strip()
        if choice.lower() == "cancel" or not choice:
            return

        used = self.ship.use_resource(choice)
        if used:
            self.events_log.append({"action": "use_resource", "resource": choice})

    def use_special(self) -> None:
        message = self.ship.special()
        print(message)
        if "unavailable" not in message.lower():
            self.events_log.append({"action": "special", "ship": self.ship.name})

    def show_statistics(self) -> None:
        print_statistics(
            ship=self.ship,
            planets_visited=self.planets_visited,
            planets_explored=self.planets_explored,
            events_log=self.events_log,
        )
