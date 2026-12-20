from typing import Dict, Type
from resources import CargoHold


class SpaceShip:
    ships_created: int = 0

    def __init__(self, name: str, max_hp: int, max_fuel: int, capacity: int, fuel_cost: int) -> None:
        self.name = name
        self.max_hp = max_hp
        self._hp = max_hp
        self.max_fuel = max_fuel
        self._fuel = max_fuel
        self._capacity = capacity
        self.cargo = CargoHold(max_capacity=capacity)
        self.fuel_cost = fuel_cost
        self.special_available: bool = False
        self.science_points: int = 0
        SpaceShip.ships_created += 1

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, value: int) -> None:
        self._hp = max(0, min(value, self.max_hp))

    @property
    def fuel(self) -> int:
        return self._fuel

    @fuel.setter
    def fuel(self, value: int) -> None:
        self._fuel = max(0, min(value, self.max_fuel))

    @property
    def capacity(self) -> int:
        return self._capacity

    @capacity.setter
    def capacity(self, value: int) -> None:
        self._capacity = max(0, value)
        self.cargo.max_capacity = self._capacity

    def travel(self) -> bool:
        if not self.is_operational():
            print(f"[{self.name}] Ship is destroyed. Travel is impossible.")
            return False
        if self.fuel < self.fuel_cost:
            print(f"[{self.name}] Not enough fuel! Required: {self.fuel_cost}, available: {self.fuel}.")
            return False

        self.fuel -= self.fuel_cost
        self.special_available = True
        print(f"[{self.name}] Travel successful! Consumed {self.fuel_cost} fuel. Remaining: {self.fuel}/{self.max_fuel}.")
        return True

    def take_damage(self, amount: int) -> None:
        if amount < 0:
            return
        self.hp -= amount
        print(f"[{self.name}] Took {amount} damage. HP: {self.hp}/{self.max_hp}.")

    def repair(self, amount: int) -> None:
        if amount < 0:
            return
        old_hp = self.hp
        self.hp += amount
        restored = self.hp - old_hp
        print(f"[{self.name}] Repaired {restored} HP. HP: {self.hp}/{self.max_hp}.")

    def refuel(self, amount: int) -> None:
        if amount < 0:
            return
        old_fuel = self.fuel
        self.fuel += amount
        added = self.fuel - old_fuel
        print(f"[{self.name}] Refueled {added} units. Fuel: {self.fuel}/{self.max_fuel}.")

    def is_operational(self) -> bool:
        return self.hp > 0

    def use_resource(self, resource_name: str) -> bool:
        resource = self.cargo.find_resource_by_name(resource_name)
        if not resource:
            print(f"[{self.name}] Resource '{resource_name}' not found in cargo hold.")
            return False

        if resource.name == "Fuel Cell":
            self.refuel(25)
            self.cargo.remove_resource(resource)
            print(f"[{self.name}] Used Fuel Cell.")
            return True
        if resource.name == "Repair Kit":
            self.repair(30)
            self.cargo.remove_resource(resource)
            print(f"[{self.name}] Used Repair Kit.")
            return True

        print(f"[{self.name}] Resource '{resource.name}' cannot be used for repair or refueling.")
        return False

    def special(self) -> str:
        if not self.special_available:
            return f"[{self.name}] Special ability is unavailable. Complete a travel first."
        self.special_available = False
        return ""

    def __str__(self) -> str:
        status = "Operational" if self.is_operational() else "Destroyed"
        return (
            f"{self.__class__.__name__} '{self.name}' [{status}] | "
            f"HP: {self.hp}/{self.max_hp} | Fuel: {self.fuel}/{self.max_fuel} | "
            f"Cargo: {self.cargo.get_total_weight()}/{self.capacity}"
        )

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}(name={self.name!r}, hp={self.hp}/{self.max_hp}, "
            f"fuel={self.fuel}/{self.max_fuel}, capacity={self.capacity})"
        )


class Scout(SpaceShip):
    def __init__(self, name: str) -> None:
        super().__init__(name=name, max_hp=80, max_fuel=150, capacity=50, fuel_cost=10)

    def special(self) -> str:
        base_msg = super().special()
        if base_msg:
            return base_msg
        self.refuel(15)
        return f"[{self.name}] Scout ability: restored 15 fuel!"


class CargoShip(SpaceShip):
    def __init__(self, name: str) -> None:
        super().__init__(name=name, max_hp=150, max_fuel=100, capacity=200, fuel_cost=20)

    def special(self) -> str:
        base_msg = super().special()
        if base_msg:
            return base_msg
        self.capacity += 10
        return f"[{self.name}] CargoShip ability: cargo capacity increased by 10 (now {self.capacity})!"


class ResearchShip(SpaceShip):
    def __init__(self, name: str) -> None:
        super().__init__(name=name, max_hp=100, max_fuel=120, capacity=100, fuel_cost=15)

    def special(self) -> str:
        base_msg = super().special()
        if base_msg:
            return base_msg
        self.science_points += 20
        return f"[{self.name}] ResearchShip ability: gained +20 research points (total: {self.science_points})!"


SHIP_TYPES: Dict[str, Type[SpaceShip]] = {
    "1": Scout,
    "scout": Scout,
    "2": CargoShip,
    "cargoship": CargoShip,
    "cargo": CargoShip,
    "3": ResearchShip,
    "researchship": ResearchShip,
    "research": ResearchShip,
}


def create_ship(choice: str, name: str) -> SpaceShip:
    ship_class = SHIP_TYPES.get(choice.strip().lower())
    if not ship_class:
        raise ValueError(f"Unknown spaceship type: '{choice}'. Available: Scout, CargoShip, ResearchShip.")
    ship_name = name.strip() or f"{ship_class.__name__}-{SpaceShip.ships_created + 1}"
    return ship_class(ship_name)
