from abc import ABC, abstractmethod
from enum import Enum


class OrderStatus(Enum):
    Created = 1
    Paid = 2
    Shipped = 3
    Delivered = 4



class Product(ABC):
    def __init__(self, id: int, name: str, price: float):
        self.Id = id
        self.Name = name
        self.Price = price 

    @property
    def Price(self):
        return self._price

    @Price.setter
    def Price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative.")
        self._price = value

    @abstractmethod
    def GetInfo(self) -> str:
        pass

    def CalculateDiscount(self) -> float:
        return 0.0


class IShippable(ABC):
    @abstractmethod
    def GetShippingCost(self) -> float:
        pass


class Book(Product):
    def __init__(self, id, name, price, author, pagesNumber):
        super().__init__(id, name, price)
        self.Author = author
        self.PagesNumber = pagesNumber

    def GetInfo(self):
        return (f"Book -> ID: {self.Id}, Name: {self.Name}, Price: {self.Price}, "
                f"Author: {self.Author}, Pages: {self.PagesNumber}")

    def CalculateDiscount(self):
        return self.Price * 0.10  # 10%

class Electronics(Product, IShippable):
    def __init__(self, id, name, price, brand, warranty_months):
        super().__init__(id, name, price)
        self.Brand = brand
        self.WarrantyMonths = warranty_months

    def GetInfo(self):
        return (f"Electronics -> ID: {self.Id}, Name: {self.Name}, Price: {self.Price}, "
                f"Brand: {self.Brand}, Warranty: {self.WarrantyMonths} months")

    def CalculateDiscount(self):
        return self.Price * 0.05  

    def GetShippingCost(self):
        return 500.0


class Order:
    _order_counter = 0  # statički brojač

    def __init__(self):
        Order._order_counter += 1
        self.OrderNumber = Order._order_counter
        self.Status = OrderStatus.Created
        self._products = [] 

    @property
    def Products(self):
        return self._products

    def AddProduct(self, product: Product):
        if product is None:
            raise ValueError("Product is null, add some value!")
        self._products.append(product)

    def GetTotalPrice(self) -> float:
        if len(self._products) == 0:
            raise ValueError("Order has no products.")

        total = 0.0
        for p in self._products:
            discount = p.CalculateDiscount()
            total += (p.Price - discount)

            if isinstance(p, IShippable):
                total += p.GetShippingCost()

        return total


def main():
    book1 = Book(1, "Python Book", 100, "Petar Petrovic", 230)
    book2 = Book(2, "OOP Guide", 200, "Niko Nikolic", 330)
    electronics = Electronics(3, "Fen", 3000, "Philips", 24)

    order = Order()

    order.AddProduct(book1)
    order.AddProduct(book2)
    order.AddProduct(electronics)

    print(f"OrderNumber: {order.OrderNumber}")
    print(f"Status: {order.Status.name}")
    print("----- ITEMS -----")

    for el in order.Products:
        print(el.GetInfo())
        print(f"Discount: {el.CalculateDiscount()}")
        if isinstance(el, IShippable):
            print(f"Shipping: {el.GetShippingCost()}")
        print("-" * 30)

    print(f"TOTAL PRICE: {order.GetTotalPrice()}")


if __name__ == "__main__":
    main()
