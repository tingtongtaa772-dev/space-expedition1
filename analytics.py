from typing import Any, Dict, List
from resources import Resource
from ships import SpaceShip


def sort_resources_by_value(resources: List[Resource]) -> List[Resource]:
    return sorted(resources, key=lambda r: r.value, reverse=True)


def filter_valuable_resources(resources: List[Resource], min_value: int = 100) -> List[Resource]:
    return list(filter(lambda r: r.value >= min_value, resources))


def get_resource_names(resources: List[Resource]) -> List[str]:
    return list(map(lambda r: r.name, resources))


def get_lightweight_resources(resources: List[Resource], max_weight: int = 10) -> List[Resource]:
    return [r for r in resources if r.weight <= max_weight]


def count_resources_by_type(resources: List[Resource]) -> Dict[str, int]:
    names = get_resource_names(resources)
    return {name: names.count(name) for name in set(names)}


def calculate_total_value(resources: List[Resource]) -> int:
    return sum(r.value for r in resources)


def get_top_resources(resources: List[Resource], top_n: int = 3) -> List[Resource]:
    return sort_resources_by_value(resources)[:top_n]


def calculate_expedition_score(ship: SpaceShip) -> int:
    return calculate_total_value(ship.cargo.items) + ship.science_points


def generate_report(
    ship: SpaceShip,
    planets_visited: int,
    planets_explored: int,
    events_log: List[Dict[str, Any]],
) -> Dict[str, Any]:
    cargo_items = ship.cargo.items
    total_resource_value = calculate_total_value(cargo_items)
    expedition_score = calculate_expedition_score(ship)

    return {
        "ship_name": ship.name,
        "ship_type": ship.__class__.__name__,
        "planets_visited": planets_visited,
        "planets_explored": planets_explored,
        "resources_collected": len(cargo_items),
        "total_resource_value": total_resource_value,
        "research_points": ship.science_points,
        "hp": ship.hp,
        "max_hp": ship.max_hp,
        "fuel": ship.fuel,
        "max_fuel": ship.max_fuel,
        "cargo_weight": ship.cargo.get_total_weight(),
        "cargo_capacity": ship.capacity,
        "top_3_resources": get_top_resources(cargo_items, 3),
        "valuable_resources": filter_valuable_resources(cargo_items, 100),
        "lightweight_resources": get_lightweight_resources(cargo_items, 10),
        "resource_counts": count_resources_by_type(cargo_items),
        "expedition_score": expedition_score,
        "actions_count": len(events_log),
    }


def print_statistics(
    ship: SpaceShip,
    planets_visited: int,
    planets_explored: int,
    events_log: List[Dict[str, Any]],
) -> None:
    report = generate_report(ship, planets_visited, planets_explored, events_log)

    print("\n========== EXPEDITION REPORT ==========")
    print(f"Ship: {report['ship_name']}")
    print(f"Ship type: {report['ship_type']}")
    print(f"Planets visited: {report['planets_visited']}")
    print(f"Planets explored: {report['planets_explored']}")
    print(f"Resources collected: {report['resources_collected']}")
    print(f"Total resource value: {report['total_resource_value']}")
    print(f"Research points: {report['research_points']}")
    print(f"Remaining HP: {report['hp']}/{report['max_hp']}")
    print(f"Remaining fuel: {report['fuel']}/{report['max_fuel']}")
    print(f"Cargo weight: {report['cargo_weight']}/{report['cargo_capacity']}")
    print("TOP 3 RESOURCES:")

    top_resources: List[Resource] = report["top_3_resources"]
    if not top_resources:
        print("  None")
    else:
        for idx, res in enumerate(top_resources, start=1):
            print(f"{idx}. {res.name} - {res.value}")

    print(f"Expedition score: {report['expedition_score']}")
    print("=======================================")
