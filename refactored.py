ADULT_AGE = 18
MIN_DISCOUNT = 0
PERCENT = 100
DELIVERY_MOSCOW_SPB = 300
DELIVERY_OTHER = 500
MOSCOW = "Москва"
SAINT_PETERSBURG = "Санкт-Петербург"


def apply_discount(total: float, age: int, student: bool, discount: float) -> float:
    """Применяет скидку, если выполнены исходные условия."""
    if age >= ADULT_AGE and student == True and discount > MIN_DISCOUNT:
        return total - total * discount / PERCENT
    return total


def get_delivery_fee(city: str) -> int:
    """Возвращает стоимость доставки по городу."""
    if city in (MOSCOW, SAINT_PETERSBURG):
        return DELIVERY_MOSCOW_SPB
    return DELIVERY_OTHER


def calculate_order(name, age, student, price, quantity, discount, city):
    """Рассчитывает заказ и печатает его параметры."""
    total = price * quantity
    total = apply_discount(total, age, student, discount)
    total += get_delivery_fee(city)

    print("Заказ покупателя:", name)
    print("Возраст:", age)
    print("Город:", city)
    print("Итоговая стоимость:", total)

    return total


def check_order(name, age, student, price, quantity, discount, city):
    """Совместимая обёртка: считает скидку без доставки, как в исходнике."""
    total = price * quantity
    return apply_discount(total, age, student, discount)


def main():
    price = 1000
    quantity = 3
    discount = 10
    city = "Москва"

    calculate_order(
        "Иван",
        20,
        True,
        price,
        quantity,
        discount,
        city
    )

    print("Заказ обработан")


if __name__ == "__main__":
    main()