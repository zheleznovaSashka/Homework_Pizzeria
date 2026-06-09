"""
Пиццерия - приложение для заказа пицц.
Паттерны: Builder, Factory Method, Singleton, Observer
Принципы SOLID
"""

from abc import ABC, abstractmethod
from typing import List, Dict
import json
from datetime import datetime


# ============ 1. SINGLETON - Статистика ============

class Statistics:
    """Единый объект для хранения статистики (Singleton)."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.total_pizzas = 0
            cls._instance.total_revenue = 0
            cls._instance.total_cost = 0
            cls._instance.orders = []
        return cls._instance

    def add_order(self, pizza_name: str, price: float, cost: float):
        self.total_pizzas += 1
        self.total_revenue += price
        self.total_cost += cost
        self.orders.append({
            "pizza": pizza_name,
            "price": price,
            "cost": cost,
            "profit": price - cost,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    def get_profit(self) -> float:
        return self.total_revenue - self.total_cost

    def show(self):
        print("\n" + "=" * 50)
        print("📊 СТАТИСТИКА")
        print("=" * 50)
        print(f"Продано пицц: {self.total_pizzas}")
        print(f"Выручка: {self.total_revenue:.2f} руб.")
        print(f"Прибыль: {self.get_profit():.2f} руб.")
        print("=" * 50)


# ============ 2. OBSERVER - Наблюдатель ============

class Observer(ABC):
    @abstractmethod
    def update(self, pizza_name: str, price: float):
        pass


class StatisticsObserver(Observer):
    def update(self, pizza_name: str, price: float):
        stats = Statistics()
        stats.add_order(pizza_name, price, price * 0.4)  # 40% себестоимость


class FileLogger(Observer):
    def update(self, pizza_name: str, price: float):
        with open("orders.txt", "a", encoding="utf-8") as f:
            f.write(f"{datetime.now()}: {pizza_name} - {price} руб.\n")


# ============ 3. ПРОДУКТ - Пицца ============

class Pizza(ABC):
    def __init__(self):
        self.name = ""
        self.base_price = 0
        self.cost = 0
        self.toppings = []

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_price(self) -> float:
        pass

    def add_topping(self, topping: str, price: float):
        self.toppings.append({"name": topping, "price": price})

    def get_full_price(self) -> float:
        toppings_price = sum(t["price"] for t in self.toppings)
        return self.get_price() + toppings_price

    def __str__(self):
        toppings_str = ", ".join([t["name"] for t in self.toppings]) if self.toppings else "без топпингов"
        return f"{self.get_name()} | Цена: {self.get_full_price()} руб. | Топпинги: {toppings_str}"


# ============ 4. КОНКРЕТНЫЕ ПИЦЦЫ ============

class Margherita(Pizza):
    def get_name(self) -> str:
        return "Маргарита"

    def get_price(self) -> float:
        return 350


class Pepperoni(Pizza):
    def get_name(self) -> str:
        return "Пепперони"

    def get_price(self) -> float:
        return 450


class FourCheese(Pizza):
    def get_name(self) -> str:
        return "Четыре сыра"

    def get_price(self) -> float:
        return 500


class Hawaiian(Pizza):
    def get_name(self) -> str:
        return "Гавайская"

    def get_price(self) -> float:
        return 480


class Vegetarian(Pizza):
    def get_name(self) -> str:
        return "Вегетарианская"

    def get_price(self) -> float:
        return 420


# ============ 5. FACTORY METHOD - Фабрика пицц ============

class PizzaFactory(ABC):
    @abstractmethod
    def create_pizza(self) -> Pizza:
        pass


class MargheritaFactory(PizzaFactory):
    def create_pizza(self) -> Pizza:
        return Margherita()


class PepperoniFactory(PizzaFactory):
    def create_pizza(self) -> Pizza:
        return Pepperoni()


class FourCheeseFactory(PizzaFactory):
    def create_pizza(self) -> Pizza:
        return FourCheese()


class HawaiianFactory(PizzaFactory):
    def create_pizza(self) -> Pizza:
        return Hawaiian()


class VegetarianFactory(PizzaFactory):
    def create_pizza(self) -> Pizza:
        return Vegetarian()


# ============ 6. BUILDER - Строитель для своих пицц ============

class PizzaBuilder:
    """Строитель для создания своей пиццы."""

    def __init__(self):
        self.pizza = None
        self.reset()

    def reset(self):
        self.pizza = CustomPizza()

    def set_name(self, name: str):
        self.pizza.custom_name = name
        return self

    def set_dough(self, dough: str):
        self.pizza.dough = dough
        return self

    def set_sauce(self, sauce: str):
        self.pizza.sauce = sauce
        return self

    def add_ingredient(self, ingredient: str, price: float):
        self.pizza.ingredients.append({"name": ingredient, "price": price})
        return self

    def build(self):
        pizza = self.pizza
        self.reset()
        return pizza


class CustomPizza(Pizza):
    """Пользовательская пицца."""

    def __init__(self):
        super().__init__()
        self.custom_name = "Моя пицца"
        self.dough = "обычное"
        self.sauce = "томатный"
        self.ingredients = []

    def get_name(self) -> str:
        return self.custom_name

    def get_price(self) -> float:
        base = 300
        ingredients_price = sum(i["price"] for i in self.ingredients)
        return base + ingredients_price

    def __str__(self):
        ingredients_str = ", ".join([i["name"] for i in self.ingredients])
        return f"{self.get_name()} (тесто: {self.dough}, соус: {self.sauce}) | Ингредиенты: {ingredients_str} | Цена: {self.get_price()} руб."


# ============ 7. ДОПОЛНИТЕЛЬНО - Топпинги ============

AVAILABLE_TOPPINGS = {
    "1": {"name": "Бекон", "price": 50},
    "2": {"name": "Грибы", "price": 40},
    "3": {"name": "Оливки", "price": 30},
    "4": {"name": "Перец халапеньо", "price": 35},
    "5": {"name": "Пармезан", "price": 45},
}


# ============ 8. МЕНЮ И УПРАВЛЕНИЕ ============

class MenuManager:
    """Управление меню (для админа)."""

    def __init__(self):
        self.menu = {
            "1": {"name": "Маргарита", "price": 350, "factory": MargheritaFactory()},
            "2": {"name": "Пепперони", "price": 450, "factory": PepperoniFactory()},
            "3": {"name": "Четыре сыра", "price": 500, "factory": FourCheeseFactory()},
            "4": {"name": "Гавайская", "price": 480, "factory": HawaiianFactory()},
            "5": {"name": "Вегетарианская", "price": 420, "factory": VegetarianFactory()},
        }

    def get_menu(self):
        return self.menu

    def add_pizza(self, key: str, name: str, price: float, factory):
        self.menu[key] = {"name": name, "price": price, "factory": factory}
        print(f"✅ Пицца '{name}' добавлена в меню")

    def remove_pizza(self, key: str):
        if key in self.menu:
            removed = self.menu.pop(key)
            print(f"❌ Пицца '{removed['name']}' удалена из меню")
        else:
            print("Пицца не найдена")

    def update_price(self, key: str, new_price: float):
        if key in self.menu:
            self.menu[key]["price"] = new_price
            print(f"💰 Цена обновлена: {self.menu[key]['name']} - {new_price} руб.")
        else:
            print("Пицца не найдена")


# ============ 9. ОСНОВНОЕ ПРИЛОЖЕНИЕ ============

class PizzeriaApp:
    """Главное приложение пиццерии."""

    def __init__(self):
        self.stats = Statistics()
        self.menu_manager = MenuManager()
        self.observers = [StatisticsObserver(), FileLogger()]

    def notify_observers(self, pizza_name: str, price: float):
        for observer in self.observers:
            observer.update(pizza_name, price)

    def order_pizza(self, pizza: Pizza):
        print(f"\n✅ Заказана: {pizza}")
        self.notify_observers(pizza.get_name(), pizza.get_full_price())

        # Сохраняем в файл
        with open("orders.txt", "a", encoding="utf-8") as f:
            f.write(f"ЗАКАЗ: {pizza} - {datetime.now()}\n")
        print("📝 Информация сохранена в файл orders.txt")

    def show_menu(self):
        print("\n" + "=" * 50)
        print("🍕 МЕНЮ ПИЦЦЕРИИ")
        print("=" * 50)
        for key, pizza in self.menu_manager.get_menu().items():
            print(f"  {key}. {pizza['name']} - {pizza['price']} руб.")
        print("=" * 50)

    def show_custom_builder(self):
        print("\n" + "=" * 50)
        print("👨‍🍳 СОЗДАНИЕ СВОЕЙ ПИЦЦЫ")
        print("=" * 50)

        builder = PizzaBuilder()

        name = input("Введите название пиццы: ")
        builder.set_name(name)

        print("\nВыберите тесто:")
        print("1. Тонкое")
        print("2. Пышное")
        dough_choice = input("Ваш выбор (1/2): ")
        dough = "тонкое" if dough_choice == "1" else "пышное"
        builder.set_dough(dough)

        print("\nВыберите соус:")
        print("1. Томатный")
        print("2. Сливочный")
        print("3. Песто")
        sauce_choice = input("Ваш выбор (1-3): ")
        sauces = {"1": "томатный", "2": "сливочный", "3": "песто"}
        builder.set_sauce(sauces.get(sauce_choice, "томатный"))

        print("\nДобавьте ингредиенты (0 - закончить):")
        while True:
            print("\nДоступные ингредиенты:")
            print("1. Ветчина (+60 руб.)")
            print("2. Курица (+50 руб.)")
            print("3. Бекон (+55 руб.)")
            print("4. Грибы (+40 руб.)")
            print("5. Помидоры (+30 руб.)")
            print("0. Закончить")

            ing_choice = input("Ваш выбор: ")
            if ing_choice == "0":
                break
            elif ing_choice == "1":
                builder.add_ingredient("Ветчина", 60)
            elif ing_choice == "2":
                builder.add_ingredient("Курица", 50)
            elif ing_choice == "3":
                builder.add_ingredient("Бекон", 55)
            elif ing_choice == "4":
                builder.add_ingredient("Грибы", 40)
            elif ing_choice == "5":
                builder.add_ingredient("Помидоры", 30)

        return builder.build()

    def add_toppings(self, pizza: Pizza) -> Pizza:
        if not AVAILABLE_TOPPINGS:
            return pizza

        print("\n" + "=" * 30)
        print("ДОБАВИТЬ ТОППИНГИ?")
        print("=" * 30)
        for key, topping in AVAILABLE_TOPPINGS.items():
            print(f"  {key}. {topping['name']} +{topping['price']} руб.")
        print("  0. Без топпингов")

        while True:
            choice = input("Выберите топпинг (0 - закончить): ")
            if choice == "0":
                break
            elif choice in AVAILABLE_TOPPINGS:
                topping = AVAILABLE_TOPPINGS[choice]
                pizza.add_topping(topping["name"], topping["price"])
                print(f"✅ Добавлен {topping['name']}")
            else:
                print("❌ Неверный выбор")
        return pizza

    def admin_mode(self):
        print("\n" + "=" * 50)
        print("👑 РЕЖИМ АДМИНИСТРАТОРА")
        print("=" * 50)
        password = input("Введите пароль: ")
        if password != "admin123":
            print("❌ Неверный пароль!")
            return

        while True:
            print("\n1. Добавить пиццу в меню")
            print("2. Удалить пиццу из меню")
            print("3. Изменить цену")
            print("4. Показать статистику")
            print("5. Показать все заказы")
            print("0. Выйти из админки")

            choice = input("Ваш выбор: ")

            if choice == "0":
                break
            elif choice == "1":
                key = input("Ключ (1-9): ")
                name = input("Название: ")
                price = float(input("Цена: "))

                # Создаём простую фабрику на лету
                class TempFactory(PizzaFactory):
                    def create_pizza(self):
                        class TempPizza(Pizza):
                            def get_name(self): return name

                            def get_price(self): return price

                        return TempPizza()

                self.menu_manager.add_pizza(key, name, price, TempFactory())
            elif choice == "2":
                key = input("Введите ключ пиццы: ")
                self.menu_manager.remove_pizza(key)
            elif choice == "3":
                key = input("Введите ключ пиццы: ")
                new_price = float(input("Новая цена: "))
                self.menu_manager.update_price(key, new_price)
            elif choice == "4":
                self.stats.show()
            elif choice == "5":
                with open("orders.txt", "r", encoding="utf-8") as f:
                    print("\n" + f.read())

    def run(self):
        while True:
            print("\n" + "=" * 50)
            print("🍕 ДОБРО ПОЖАЛОВАТЬ В ПИЦЦЕРИЮ! 🍕")
            print("=" * 50)
            print("1. Посмотреть меню")
            print("2. Заказать стандартную пиццу")
            print("3. Создать свою пиццу")
            print("4. Режим администратора")
            print("5. Показать статистику")
            print("0. Выход")
            print("=" * 50)

            choice = input("Выберите действие: ")

            if choice == "0":
                print("\n👋 Спасибо за посещение! Приходите ещё!")
                break
            elif choice == "1":
                self.show_menu()
            elif choice == "2":
                self.show_menu()
                pizza_choice = input("Выберите пиццу (1-5): ")
                if pizza_choice in self.menu_manager.get_menu():
                    factory = self.menu_manager.get_menu()[pizza_choice]["factory"]
                    pizza = factory.create_pizza()
                    pizza = self.add_toppings(pizza)
                    self.order_pizza(pizza)
                else:
                    print("❌ Неверный выбор!")
            elif choice == "3":
                pizza = self.show_custom_builder()
                pizza = self.add_toppings(pizza)
                self.order_pizza(pizza)
            elif choice == "4":
                self.admin_mode()
            elif choice == "5":
                self.stats.show()
            else:
                print("❌ Неверный выбор!")


# ============ ЗАПУСК ============

if __name__ == "__main__":
    app = PizzeriaApp()
    app.run()