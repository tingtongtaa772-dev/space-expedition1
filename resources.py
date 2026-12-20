from typing import Dict, List


class Resource:
    def __init__(self, name: str, weight: int, value: int, rarity: str) -> None:
        self.name = name
        self.weight = weight
        self.value = value
        self.rarity = rarity

    def __str__(self) -> str:
        return f"{self.name} [{self.rarity}] (Weight: {self.weight}, Value: {self.value})"

    def __repr__(self) -> str:
        return (
            f"Resource(name={self.name!r}, weight={self.weight}, "
            f"value={self.value}, rarity={self.rarity!r})"
        )


RESOURCE_CATALOG: Dict[str, Dict[str, int | str]] = {
    "Iron": {"weight": 10, "value": 20, "rarity": "Common"},
    "Titanium": {"weight": 15, "value": 50, "rarity": "Uncommon"},
    "Crystal": {"weight": 5, "value": 100, "rarity": "Rare"},
    "Fuel Cell": {"weight": 8, "value": 40, "rarity": "Common"},
    "Repair Kit": {"weight": 10, "value": 60, "rarity": "Uncommon"},
    "Alien Artifact": {"weight": 3, "value": 300, "rarity": "Legendary"},
}


def create_resource(name: str) -> Resource:
    data = RESOURCE_CATALOG.get(name)
    if not data:
        raise ValueError(f"Unknown resource: '{name}'")
    return Resource(
        name=name,
        weight=int(data["weight"]),
        value=int(data["value"]),
        rarity=str(data["rarity"]),
    )


class CargoHold:
    def __init__(self, max_capacity: int) -> None:
        self.max_capacity = max_capacity
        self.items: List[Resource] = []

    def get_total_weight(self) -> int:
        return sum(item.weight for item in self.items)

    def get_total_value(self) -> int:
        return sum(item.value for item in self.items)

    def add_resource(self, resource: Resource) -> bool:
        if self.get_total_weight() + resource.weight > self.max_capacity:
            print(
                f"Not enough cargo space for '{resource.name}' "
                f"({self.get_total_weight() + resource.weight}/{self.max_capacity})."
            )
            return False
        self.items.append(resource)
        print(f"Resource '{resource.name}' added to cargo hold.")
        return True

    def remove_resource(self, resource: Resource) -> bool:
        if resource in self.items:
            self.items.remove(resource)
            return True
        return False

    def find_resource_by_name(self, name: str) -> Resource | None:
        target = name.strip().lower()
        for item in self.items:
            if item.name.lower() == target:
                return item
        return None

    def show_resources(self) -> None:
        if not self.items:
            print(f"Cargo hold is empty (0/{self.max_capacity}).")
            return
        print(f"Cargo hold ({self.get_total_weight()}/{self.max_capacity}):")
        for idx, item in enumerate(self.items, start=1):
            print(f"  {idx}. {item}")
