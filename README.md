# Space Expedition Simulator

Консольний симулятор дослідження далекої галактики на Python 3.10+.
**Автор:** Ваше Ім'я (https://github.com)

## Опис програми та основні можливості
Гравець обирає космічний корабель, подорожує між випадково згенерованими планетами, досліджує їх, добуває ресурси, використовує витратні матеріали для ремонту й заправки та переглядає статистику експедиції.

## Типи кораблів
- **Scout:** HP 80 | Паливо 150 | Відсік 50 | Витрати 10 | Здібність: +15 палива.
- **CargoShip:** HP 150 | Паливо 100 | Відсік 200 | Витрати 20 | Здібність: +10 до місткості відсіку.
- **ResearchShip:** HP 100 | Паливо 120 | Відсік 100 | Витрати 15 | Здібність: +20 наукових балів.

## Технології
- Python 3.10+ (ООП, інкапсуляція, наслідування, композиція, генератори `yield`, декоратори, функціональне програмування: `map`, `filter`, `sorted`, `lambda`, comprehensions).
- Git та GitHub (гілки, Pull Request, Releases).

## Інструкція із запуску
1. Клонуйте репозиторій: `git clone https://github.com`
2. Перейдіть у папку: `cd space-expedition`
3. Запустіть програму: `python main.py`

## Приклад роботи
Enter spaceship name: Enterprise
Select spaceship: 3
ResearchShip Enterprise created!
HP: 100/100 | Fuel: 120/120 | Cargo: 0/100
Select action: 1
[LOG] Starting travel
Traveling to Crystal Moon...
Fuel consumed: 15 | Remaining fuel: 105
Travel completed successfully.
[LOG] Finished travel
