from expedition import Expedition
from ships import SpaceShip, create_ship

def print_menu() -> None:
    print("\n===================================")
    print("          SPACE EXPEDITION")
    print("===================================")
    print("1. Travel to a new planet")
    print("2. Explore current planet")
    print("3. Show spaceship status")
    print("4. Show cargo hold")
    print("5. Use resource")
    print("6. Use special ability")
    print("7. Show expedition statistics")
    print("0. Finish expedition")

def setup_ship() -> SpaceShip:
    name = input("Enter spaceship name: ").strip()
    print("Available spaceship types:")
    print("  1. Scout (HP: 80, Fuel: 150, Cargo: 50, Fuel/travel: 10)")
    print("  2. CargoShip (HP: 150, Fuel: 100, Cargo: 200, Fuel/travel: 20)")
    print("  3. ResearchShip (HP: 100, Fuel: 120, Cargo: 100, Fuel/travel: 15)")

    while True:
        choice = input("Select spaceship: ").strip()
        try:
            ship = create_ship(choice=choice, name=name)
            print(f"{ship.__class__.__name__} {ship.name} created!")
            print(
                f"HP: {ship.hp}/{ship.max_hp} | "
                f"Fuel: {ship.fuel}/{ship.max_fuel} | "
                f"Cargo: {ship.cargo.get_total_weight()}/{ship.capacity}"
            )
            return ship
        except ValueError as err:
            print(f"Invalid selection: {err}")

def main() -> None:
    ship = setup_ship()
    expedition = Expedition(ship)

    while True:
        if not ship.is_operational():
            print("\nGame Over! Your spaceship was destroyed (HP = 0).")
            expedition.show_statistics()
            break

        print_menu()
        action = input("Select action: ").strip()

        if action not in {"0", "1", "2", "3", "4", "5", "6", "7"}:
            print("Invalid menu option. Please enter a number from 0 to 7.")
            continue

        if action == "0":
            print("\nFinishing expedition...")
            expedition.show_statistics()
            break
        elif action == "1":
            expedition.travel()
        elif action == "2":
            expedition.explore_planet()
            if not ship.is_operational():
                print("\nGame Over! Your spaceship was destroyed during exploration (HP = 0).")
                expedition.show_statistics()
                break
        elif action == "3":
            expedition.show_status()
        elif action == "4":
            expedition.show_cargo()
        elif action == "5":
            expedition.use_resource_menu()
        elif action == "6":
            expedition.use_special()
        elif action == "7":
            expedition.show_statistics()

if __name__ == "__main__":
    main()
