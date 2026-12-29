import random

from load import load


def showroom():
    return load("Showroom", "showroom")


def car(module, number, price, active=True):
    return module.Car(number, f"name{number}", "brand", price, active)


def listed(module):
    cars, previous, node = [], None, module.getDatabaseHead()
    while node is not None:
        assert node.prevNode is previous
        cars.append(node.data)
        previous, node = node, node.nextNode
    return cars


def test_sorted_by_price_then_by_arrival():
    for _ in range(300):
        m = showroom()
        prices = [random.randint(1, 8) for _ in range(random.randint(0, 20))]
        m.init([car(m, i, p) for i, p in enumerate(prices)])
        assert [c.identification for c in listed(m)] == sorted(range(len(prices)), key=lambda i: prices[i])


def test_identification_is_unique():
    m = showroom()
    m.init([car(m, 1, 10), car(m, 2, 20)])
    m.add(car(m, 1, 99))
    assert [c.price for c in listed(m)] == [10, 20]


def test_changes_and_total_price():
    m = showroom()
    m.init([car(m, 1, 10), car(m, 2, 20, False)])
    assert m.calculateCarPrice() == 10
    m.activateCar(2)
    m.deactivateCar(1)
    m.updateName(2, "new name")
    m.updateBrand(2, "new brand")
    m.updateName(7, "nobody")
    assert m.calculateCarPrice() == 20
    assert (listed(m)[1].name, listed(m)[1].brand) == ("new name", "new brand")
    m.init([car(m, 3, 5)])
    assert [c.identification for c in listed(m)] == [3]
    m.clean()
    assert m.getDatabaseHead() is None and m.getDatabase().head is None
